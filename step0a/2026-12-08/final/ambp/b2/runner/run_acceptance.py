#!/usr/bin/env python3
"""B2 candidate acceptance harness. Not a product runner, frozen oracle, or protected verdict."""
import argparse,csv,hashlib,json,sys
from pathlib import Path

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def tsv(p):
    with Path(p).open(encoding='utf-8-sig',newline='') as h: return list(csv.DictReader(h,delimiter='\t'))
def jload(p):
    def hook(pairs):
        d={}
        for k,v in pairs:
            if k in d: raise ValueError('DUPLICATE_JSON_KEY:'+k)
            d[k]=v
        return d
    return json.loads(Path(p).read_text(encoding='utf-8'),object_pairs_hook=hook)

def original_cases(path):
    return {r['case_id']:r['expected'] for r in tsv(path)}

def structural(rows,exp,cases,fixtures,subject,manifest,freeze,exact,oracle):
    errs=[]; ids=[r.get('case_id','') for r in rows]
    if len(rows)!=291 or len(set(ids))!=len(ids): errs.append('CASE_COUNT_OR_DUPLICATE')
    if set(ids)!=set(cases): errs.append('ORIGINAL_CASE_SET_MISMATCH')
    if set(ids)!=set(exp): errs.append('ORACLE_CASE_MISMATCH')
    for r in rows:
        cid=r.get('case_id','')
        if cid not in cases or r.get('expected')!=cases.get(cid): errs.append('EXPECTED_MISMATCH:'+cid)
        if any(not r.get(k,'').strip() for k in ('req','scenario','task','expected','negative_control','fixture_id','oracle_id','source')): errs.append('EMPTY_REQUIRED_FIELD:'+cid)
        if r.get('status')!='NOT_EXECUTED': errs.append('FALSE_STATUS:'+cid)
        if r.get('fixture_id') not in fixtures: errs.append('FIXTURE_MISSING:'+cid)
    spec=Path('openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md')
    if not subject or len(subject)!=64 or not spec.exists() or subject!=sha(spec): errs.append('SUBJECT_MISMATCH')
    if sha(exact)!=manifest.get('exact_set_sha256') or sha(exact)!=freeze.get('exact_set_sha256'): errs.append('DIGEST_MISMATCH_EXACT')
    if sha(oracle)!=manifest.get('oracle_sha256'): errs.append('DIGEST_MISMATCH_ORACLE')
    return errs

def known_check(exp,known):
    if set(known)!=set(exp): return ['KNOWN_SUBSET_OR_EXTRA']
    return ['KNOWN_MISMATCH:'+cid for cid,obs in known.items() if exp.get(cid)!=obs]

def mutants(rows,exp,cases,fixtures,subject,manifest,freeze,exact,oracle):
    out={}
    out['missing_case']=bool(structural(rows[:-1] if rows else [],exp,cases,fixtures,subject,manifest,freeze,exact,oracle))
    out['duplicate_case']=bool(structural(rows+[rows[-1]] if rows else [],exp,cases,fixtures,subject,manifest,freeze,exact,oracle))
    changed=[dict(r) for r in rows]
    if changed: changed[0]['expected']=changed[0]['expected']+' (mutated)'
    out['changed_expected']=bool(structural(changed,exp,cases,fixtures,subject,manifest,freeze,exact,oracle))
    out['empty_set']=bool(structural([],exp,cases,fixtures,subject,manifest,freeze,exact,oracle))
    badexp=dict(exp); badexp['UNKNOWN:CASE']='x'
    out['unknown_case']=bool(structural(rows,badexp,cases,fixtures,subject,manifest,freeze,exact,oracle))
    fake=[dict(r) for r in rows]
    if fake: fake[0]['status']='PASS'
    out['false_status']=bool(structural(fake,exp,cases,fixtures,subject,manifest,freeze,exact,oracle))
    wrong=dict(manifest); wrong['exact_set_sha256']='0'*64
    out['wrong_digest']=bool(structural(rows,exp,cases,fixtures,subject,wrong,freeze,exact,oracle))
    return out

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--exact',default='b2/exact-set.tsv'); ap.add_argument('--oracle',default='b2/oracle/expected.json'); ap.add_argument('--cases',default='acceptance/cases.tsv'); ap.add_argument('--fixtures',default='b2/fixtures/fixture-manifest.json'); ap.add_argument('--manifest',default='b2/manifest.json'); ap.add_argument('--freeze',default='b2/b2-freeze.json'); ap.add_argument('--known',default='b2/synthetic/known-good.json'); ap.add_argument('--known-bad',default='b2/synthetic/known-bad.json'); ap.add_argument('--self-check',action='store_true'); ap.add_argument('--receipt',default='b2/CALIBRATION.json'); a=ap.parse_args()
    rows=tsv(a.exact); exp=jload(a.oracle); cases=original_cases(a.cases); fm=jload(a.fixtures); fids={x['fixture_id'] for x in fm.get('fixtures',[])}; man=jload(a.manifest); freeze=jload(a.freeze)
    subject=man.get('subject_spec_sha256','')
    errs=structural(rows,exp,cases,fids,subject,man,freeze,a.exact,a.oracle)
    known=jload(a.known); kb=jload(a.known_bad)
    ke=known_check(exp,known); kbe=known_check(exp,kb)
    if not ke: pass
    if not kbe: errs.append('KNOWN_BAD_NOT_REJECTED')
    mut=mutants(rows,exp,cases,fids,subject,man,freeze,a.exact,a.oracle) if a.self_check else {}
    if a.self_check and not all(mut.values()): errs.append('MUTANT_NOT_REJECTED')
    ok=(not errs and not ke and bool(kbe) and (not a.self_check or all(mut.values())))
    receipt={'schema_version':1,'scope':'B2 candidate structural/self-check only; not product execution','runner_sha256':sha(Path(__file__)),'manifest_sha256':sha(a.manifest),'exact_set_sha256':sha(a.exact),'oracle_sha256':sha(a.oracle),'cases_tsv_sha256':sha(a.cases),'fixture_manifest_sha256':sha(a.fixtures),'known_good_sha256':sha(a.known),'known_bad_sha256':sha(a.known_bad),'checked_count':len(rows),'case_count':len(rows),'expected_count':len(exp),'structural_errors':errs,'known_good_errors':ke,'known_bad_errors':kbe,'mutants':mut,'status':'UNTRUSTED_SELF_CHECK' if ok else 'FAIL','trust_state':'BLOCKED_NO_PROTECTED_PRINCIPAL','product_claim':None}
    Path(a.receipt).parent.mkdir(parents=True,exist_ok=True); Path(a.receipt).write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps(receipt,ensure_ascii=False,indent=2)); return 0 if ok else 1

if __name__=='__main__': sys.exit(main())
