"""Structural decoder for our own read-only transport; not a product verifier or authority."""
import csv
import hashlib
import io
import json
import re
import sys
from pathlib import Path


def blocks(md):
    found = re.findall(r'^<!-- AMBP-TRANSPORT ([a-z_]+) -->\n```([a-z]+)\n([\s\S]*?)\n```\n<!-- /AMBP-TRANSPORT -->$', md, re.M)
    expected = {'workflow': 'json', 'script': 'python', 'config': 'json', 'machine_summary': 'json', 'change_plan': 'tsv', 'required_checks': 'tsv'}
    assert len(found) == len(expected) and {name: kind for name, kind, _ in found} == expected, 'missing/duplicate or malformed transport block'
    return {name: content for name, _, content in found}


def validate(md):
    p = blocks(md)
    workflow, config, summary = (json.loads(p[k]) for k in ('workflow', 'config', 'machine_summary'))
    compile(p['script'], '<transport-script>', 'exec')  # syntax check only; do not execute code found in data.
    outer = re.sub(r'^<!-- BEGIN read-only projection: [^\n]+ -->\n[\s\S]*?^<!-- END read-only projection -->$', '', md, flags=re.M)
    assert re.findall(r'^## ([1-8])\. ', outer, re.M) == list('12345678'), 'missing or reordered required standard section'
    assert workflow['kind'] == 'AMBP_CANDIDATE_LOCAL_WORKFLOW_TEMPLATE'
    assert workflow['permissions'] == {'network': False, 'filesystem': 'read-only', 'release': False}
    assert [x['id'] for x in workflow['steps']] == ['check-projection', 'native-readback', 'review-blockers']
    assert config['spec_writer'] == 'OpenSpec 2.0.0' and config['execution_controller'] == 'Codex Native; one only'
    assert (config['approval'] is None or (isinstance(config['approval'], dict) and config['approval'].get('subject_sha256') == config['target_sha256'] and config['approval'].get('product_claim') is None)) and config['exact_set_freeze'] is None and not config['release_allowed']
    for k, id_field, column in (('change_plan', 'path', 'change_plan_paths'), ('required_checks', 'required_check_name', 'required_check_ids')):
        rows = list(csv.DictReader(io.StringIO(p[k]), delimiter='\t'))
        ids = [r[id_field] for r in rows]
        assert ids and len(set(ids)) == len(ids) and ids == summary[column], 'missing, duplicate or reordered registry entries'
        assert all(None not in r and all(x is not None for x in r.values()) for r in rows), 'malformed TSV row'
        assert hashlib.sha256((p[k] + '\n').encode()).hexdigest() == summary['table_sha256'][k], 'registry bytes differ'
    assert config['revision'] == summary['revision'] and config['target_sha256'] == summary['target_sha256'] and not summary['release_allowed']
    return {'design_transport': 'FOUND_AND_DECODED', 'revision': summary['revision'], 'target_sha256': summary['target_sha256'], 'blocks': sorted(p), 'release_allowed': False}


if __name__ == '__main__':
    data = Path(sys.argv[1]).read_text(encoding='utf-8-sig') if len(sys.argv) == 2 else sys.stdin.buffer.read().decode('utf-8-sig')
    try:
        print(json.dumps(validate(data), ensure_ascii=True))
    except (AssertionError, KeyError, TypeError, ValueError, SyntaxError) as e:
        print(json.dumps({'design_transport': 'REJECTED', 'detail': str(e), 'release_allowed': False}, ensure_ascii=True))
        sys.exit(1)
