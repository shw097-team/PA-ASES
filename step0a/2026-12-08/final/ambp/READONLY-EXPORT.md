# PA-ASES AMBP｜唯讀傳輸摘錄 · 2026.12.08-local.5-step0a

下列從[同版單一全文](PA-ASES_AMBP_MASTER_單一版.md)使用同一程序生成；不可寫回。核對 [manifest](governance/manifest.json) 與 [入口](BOOTSTRAP-START.md)。

## Snapshot（唯讀）

```json
{
  "schema_version": 1,
  "revision": "2026.12.08-local.5-step0a",
  "state": "APPROVED_TARGET",
  "current": {
    "ref": "openspec/specs",
    "semantics": "empty Greenfield",
    "files": []
  },
  "ordered_active_deltas": [
    {
      "order": 1,
      "base": "empty Greenfield",
      "ref": "openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md",
      "sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
      "change": "openspec/changes/build-private-ase-stack"
    }
  ],
  "acceptance_refs": [
    "acceptance/cases.tsv",
    "acceptance/links.tsv",
    "acceptance/checkrun-contract.tsv",
    "acceptance/pb-negative-alias.tsv",
    "acceptance/phase-case-bindings.tsv",
    "acceptance/pb-negative-variants.tsv"
  ],
  "requirements": "governance/requirements.tsv",
  "tasks": "openspec/changes/build-private-ase-stack/tasks.md",
  "approval": {
    "approval_ref": "governance/approval.json",
    "approval_id": "PA-ASES-AMBP-REPAIR/OWNER-APPROVAL-2026-12-08-STEP0A",
    "subject_sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
    "scope": "private AMBP design baseline and STEP 0A A01-A08 contract refinements; not product qualification, not PB4, not B2/B3-B7, not public/live",
    "product_claim": null
  },
  "exact_set_freeze": null,
  "implementation_receipt": null,
  "supersedes": "2026.12.05-local.4",
  "derived_from": "2026.12.05-local.4",
  "approval_event_ref": "governance/approval.json"
}
```

### workflow

<!-- AMBP-TRANSPORT workflow -->
```json
{
  "kind": "AMBP_CANDIDATE_LOCAL_WORKFLOW_TEMPLATE",
  "trigger": "manual private validation after actual authorization; inert by default",
  "permissions": {
    "network": false,
    "filesystem": "read-only",
    "release": false
  },
  "steps": [
    {
      "id": "check-projection",
      "argv": [
        "python",
        "-B",
        "acceptance/check-transport-projection.py",
        "PA-ASES_AMBP_MASTER_單一版.md"
      ],
      "failure": "HOLD malformed projection; preserve raw"
    },
    {
      "id": "native-readback",
      "argv": [
        "openspec",
        "validate",
        "build-private-ase-stack",
        "--type",
        "change",
        "--strict",
        "--no-interactive",
        "--json"
      ],
      "failure": "HOLD invalid spec; no state changes"
    },
    {
      "id": "review-blockers",
      "consume": [
        "BOOTSTRAP-START.md",
        "AMBP-RESULT.md"
      ],
      "failure": "HOLD impaired scope, no publisher or controller"
    }
  ]
}
```
<!-- /AMBP-TRANSPORT -->

### script

<!-- AMBP-TRANSPORT script -->
```python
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
```
<!-- /AMBP-TRANSPORT -->

### config

<!-- AMBP-TRANSPORT config -->
```json
{
  "kind": "materialization template, not runtime grant",
  "revision": "2026.12.08-local.5-step0a",
  "target_sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
  "native_spec": "openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md",
  "spec_writer": "OpenSpec 2.0.0",
  "execution_controller": "Codex Native; one only",
  "scope": "private candidate diagnostics only",
  "artifact_manifest": "governance/manifest.json",
  "approval": {
    "schema_version": 1,
    "approval_id": "PA-ASES-AMBP-REPAIR/OWNER-APPROVAL-2026-12-08-STEP0A",
    "subject_revision": "2026.12.08-local.5-step0a",
    "subject_sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
    "decision": "APPROVED_TARGET",
    "scope": "private AMBP design baseline and STEP 0A A01-A08 contract refinements; not product qualification, not PB4, not B2/B3-B7, not public/live",
    "approved_by": "唯一真人 Owner 於本對話明示採用 STEP 0A 修補與正式落盤",
    "approved_at_taipei": "2026-12-08T20:01:15+08:00",
    "authority_ref": "governance/grant.json",
    "qualification_ref": "evidence/QUALIFICATION.md",
    "review_refs": [
      "evidence/SOURCE-CLOSURE.md",
      "evidence/REPAIR-REVIEW.md",
      "evidence/codex-local-native-readback.json",
      "evidence/document-verification.json"
    ],
    "approval_basis": "Owner 2026-12-08 指令：保留原 AMBP 架構，完成必要 AMBP 修補、歷史保留、合法新版啟用、控制文件同步及施工讀取確認；A01-A08、CP-R24-01-08、原 291 驗收不變。",
    "product_claim": null,
    "pb": "BOOTSTRAP_READY",
    "product": "PRODUCT_HOLD",
    "release_allowed": false,
    "activation_event": {
      "event": "ACTIVATE_STEP0A_REVISION",
      "revision": "2026.12.08-local.5-step0a",
      "sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
      "scope": "new revision created inside the existing PA-ASES_AMBP root; old local.4 preserved; root ACTIVE-TARGET will point to this revision after validation",
      "observed_taipei": "2026-12-08T20:01:15+08:00",
      "rollback": "restore the previous ACTIVE-TARGET pointer bytes; old local.4 and the full backup remain"
    },
    "construction_authorization": {
      "decision": "AUTHORIZED",
      "authorized_by": "唯一真人 Owner 於本對話明示",
      "authorized_at_taipei": "2026-12-08T20:01:15+08:00",
      "scope": "STEP 0B/W0 read-confirm then W1-W5 product construction under r3 and this AMBP revision",
      "precondition": "B2 FROZEN + BOOTSTRAP_READY + trust-root qualification",
      "product_claim": null
    }
  },
  "exact_set_freeze": null,
  "release_allowed": false,
  "on_missing_permission_or_trust": "HOLD; no B2/B3 or publishing",
  "template_products_executed": 0
}
```
<!-- /AMBP-TRANSPORT -->

### machine_summary

<!-- AMBP-TRANSPORT machine_summary -->
```json
{
  "revision": "2026.12.08-local.5-step0a",
  "target_sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
  "target": "APPROVED_TARGET",
  "claim": "AMBP_APPROVED / APPROVED_TARGET",
  "required_gates": [
    "G01–G10 per predeclared scope",
    "PB4/B1 before B2",
    "B2 frozen before B3"
  ],
  "applicability": {
    "document_candidate": "AMBP repair candidate only",
    "pb": "PRE_BOOTSTRAP_HOLD",
    "product": "PRODUCT_HOLD",
    "b2": "not admitted",
    "b3_b7": "not executed"
  },
  "current_gates": {
    "document_verification": "evidence/document-verification.json",
    "native_readback": "evidence/codex-local-native-readback.json",
    "pb4": "MISSING",
    "product": "MISSING"
  },
  "case_registry_rows": 291,
  "pb_variant_rows": 26,
  "native_task_status_authority": "openspec/changes/build-private-ase-stack/tasks.md",
  "approval": {
    "schema_version": 1,
    "approval_id": "PA-ASES-AMBP-REPAIR/OWNER-APPROVAL-2026-12-08-STEP0A",
    "subject_revision": "2026.12.08-local.5-step0a",
    "subject_sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
    "decision": "APPROVED_TARGET",
    "scope": "private AMBP design baseline and STEP 0A A01-A08 contract refinements; not product qualification, not PB4, not B2/B3-B7, not public/live",
    "approved_by": "唯一真人 Owner 於本對話明示採用 STEP 0A 修補與正式落盤",
    "approved_at_taipei": "2026-12-08T20:01:15+08:00",
    "authority_ref": "governance/grant.json",
    "qualification_ref": "evidence/QUALIFICATION.md",
    "review_refs": [
      "evidence/SOURCE-CLOSURE.md",
      "evidence/REPAIR-REVIEW.md",
      "evidence/codex-local-native-readback.json",
      "evidence/document-verification.json"
    ],
    "approval_basis": "Owner 2026-12-08 指令：保留原 AMBP 架構，完成必要 AMBP 修補、歷史保留、合法新版啟用、控制文件同步及施工讀取確認；A01-A08、CP-R24-01-08、原 291 驗收不變。",
    "product_claim": null,
    "pb": "BOOTSTRAP_READY",
    "product": "PRODUCT_HOLD",
    "release_allowed": false,
    "activation_event": {
      "event": "ACTIVATE_STEP0A_REVISION",
      "revision": "2026.12.08-local.5-step0a",
      "sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
      "scope": "new revision created inside the existing PA-ASES_AMBP root; old local.4 preserved; root ACTIVE-TARGET will point to this revision after validation",
      "observed_taipei": "2026-12-08T20:01:15+08:00",
      "rollback": "restore the previous ACTIVE-TARGET pointer bytes; old local.4 and the full backup remain"
    },
    "construction_authorization": {
      "decision": "AUTHORIZED",
      "authorized_by": "唯一真人 Owner 於本對話明示",
      "authorized_at_taipei": "2026-12-08T20:01:15+08:00",
      "scope": "STEP 0B/W0 read-confirm then W1-W5 product construction under r3 and this AMBP revision",
      "precondition": "B2 FROZEN + BOOTSTRAP_READY + trust-root qualification",
      "product_claim": null
    }
  },
  "pb": "PRE_BOOTSTRAP_HOLD",
  "product": "PRODUCT_HOLD",
  "release_allowed": false,
  "change_plan_paths": [
    "Blueprint Compiler / blueprint-compile",
    "Builder / fde-execute",
    "Builder / fde-assure",
    "Builder / fde-deliver",
    "Quant adapter / synthetic",
    "Semantic adapter / synthetic",
    "blueprint/BLUEPRINT.md",
    "blueprint/01-intent-outcomes.md",
    "blueprint/02-domain-ontology-requirements.md",
    "blueprint/03-architecture-contracts.md",
    "blueprint/04-implementation-verification.md",
    "blueprint/OWNER-REVIEW.md",
    "blueprint/EXECUTION.md",
    "AGENTS.md",
    "plugins/blueprint-compiler/skills/blueprint-compile/SKILL.md",
    "plugins/fde-stack/skills/fde-execute/SKILL.md",
    "plugins/fde-stack/skills/fde-assure/SKILL.md",
    "plugins/fde-stack/skills/fde-deliver/SKILL.md",
    "plugins/fde-stack/references/",
    "openspec/",
    "contracts/",
    "scripts/ci.sh",
    ".github/workflows/candidate-ci.yml",
    "private-trust-root/frozen/",
    "private-trust-root/verifier/check_record.py",
    "private-trust-root/verifier/test_check_record.py",
    "private-trust-root/.github/workflows/trusted-record.yml",
    "private-trust-root/runs/",
    "delivery/START-HERE.md",
    "delivery/USER-GUIDE.md",
    "delivery/ACCEPTANCE-REPORT.md",
    "delivery/KNOWN-LIMITATIONS.md",
    "quantitative/",
    "semantic-fabric/"
  ],
  "required_check_ids": [
    "candidate-smoke",
    "qualify-record",
    "pa-ase/qualified",
    "selection-benefit",
    "quant-scope",
    "semantic-scope"
  ],
  "table_sha256": {
    "change_plan": "f72f3f6b46afa119ac66c66e21923968d5ad16bcd771f1c7e149f663ba2080f8",
    "required_checks": "4e182c89a844a22db2c5feb3c459e61d03010a0f5a5a64a288df553d2d5499a5"
  }
}
```
<!-- /AMBP-TRANSPORT -->

### change_plan

<!-- AMBP-TRANSPORT change_plan -->
```tsv
path	change_type	reason	source	gate	req	change_authority
Blueprint Compiler / blueprint-compile	ADD / proposed	自然語言→四 PACK 與增量	SRC04:§5.8	G01/G02	REQ-024	openspec/changes/build-private-ase-stack
Builder / fde-execute	ADD / proposed	真宿主有界執行及回復	SRC05:REQ-006	G03/G04	REQ-006	openspec/changes/build-private-ase-stack
Builder / fde-assure	ADD / proposed	組織雙來源驗證，不自簽	CTRL01:EP11	G05	REQ-012	openspec/changes/build-private-ase-stack
Builder / fde-deliver	ADD / proposed	同版私裝及繁中交付	CTRL01:EP15	G06/G10	REQ-001	openspec/changes/build-private-ase-stack
Quant adapter / synthetic	ADD / proposed	point-in-time、paper、對帳	SRC06:R20–23	G08	REQ-016	openspec/changes/build-private-ase-stack
Semantic adapter / synthetic	ADD / proposed	world state→受控 action→replay	SRC06:R24–26	G09	REQ-017	openspec/changes/build-private-ase-stack
blueprint/BLUEPRINT.md	ADD / SUBSTITUTED_CANONICAL	現用 MASTER-BLUEPRINT.md， 不新增第二閱讀權威	SRC04:L1332	G01	REQ-002	openspec/changes/build-private-ase-stack
blueprint/01-intent-outcomes.md	ADD / RETAINED_CANDIDATE	同路徑 PACK01，候選原意與評估規約	SRC04:L1333	G01	REQ-002,REQ-016	openspec/changes/build-private-ase-stack
blueprint/02-domain-ontology-requirements.md	ADD / SUBSTITUTED_CANONICAL	現用 blueprint/02-domain-requirements.md，只索引唯一 OpenSpec 行為	SRC04:L1334	G02	REQ-004,REQ-010	openspec/changes/build-private-ase-stack
blueprint/03-architecture-contracts.md	ADD / RETAINED_CANDIDATE	同路徑 PACK03；合約設計不等真 runtime	SRC04:L1335	G02	REQ-003,REQ-013	openspec/changes/build-private-ase-stack
blueprint/04-implementation-verification.md	ADD / RETAINED_CANDIDATE	同路徑 PACK04；施工未執行	SRC04:L1336	G02	REQ-011,REQ-012	openspec/changes/build-private-ase-stack
blueprint/OWNER-REVIEW.md	ADD / SUBSTITUTED_CANONICAL	現用 AMBP-RESULT.md 唯一 PB-D11 繁中結果，不另造結果狀態	SRC04:L1337	G01	REQ-001	openspec/changes/build-private-ase-stack
blueprint/EXECUTION.md	ADD / SUBSTITUTED_CANONICAL	現用 BOOTSTRAP-START.md、grant 與唯一 tasks 消費實權，不把文檔當授權	SRC04:L1338	G03	REQ-013	openspec/changes/build-private-ase-stack
AGENTS.md	ADD / B3_PLANNED	依 S04 安裝宿主時在真目標提供最小原生上下文，不另設主控	SRC04:L1339	G03	REQ-009	openspec/changes/build-private-ase-stack
plugins/blueprint-compiler/skills/blueprint-compile/SKILL.md	ADD / B3_PLANNED	S04/S05 的真 Chat 安裝、正反觸發及交接；格式依真宿主	SRC04:L1340	G03	REQ-024	openspec/changes/build-private-ase-stack
plugins/fde-stack/skills/fde-execute/SKILL.md	ADD / B3_PLANNED	S04/S05 的真宿主入口；不授執行權	SRC04:L1341	G04	REQ-006	openspec/changes/build-private-ase-stack
plugins/fde-stack/skills/fde-assure/SKILL.md	ADD / B3_PLANNED	S04/S09 的驗收介面；不持信任根或簽核身份	SRC04:L1342	G05	REQ-012	openspec/changes/build-private-ase-stack
plugins/fde-stack/skills/fde-deliver/SKILL.md	ADD / B3_PLANNED	S04/S10 的私交付、停止/回復入口；不授正式發布	SRC04:L1343	G06	REQ-001,REQ-025	openspec/changes/build-private-ase-stack
plugins/fde-stack/references/	ADD_AS_NEEDED / SCOPED_PLANNED	S02/S04 僅同源 references，按真宿主所需匯出	SRC04:L1344	G03	REQ-019,REQ-021	openspec/changes/build-private-ase-stack
openspec/	CONDITIONAL / CANDIDATE_PINNED	現用固定 2.0.0 及單一 change；無第二 spec writer，未 sync/archive	SRC04:L1345	G02	REQ-010	openspec/changes/build-private-ase-stack
contracts/	ADD_AS_NEEDED / SCOPED_PLANNED	S03/S06 在批准的產品 repo 物化最小合約，不複製行為規格	SRC04:L1346	G02	REQ-004,REQ-005	openspec/changes/build-private-ase-stack
scripts/ci.sh	ADD / SCOPED_PLANNED	S05/S08 候選煙霧入口；等真目標 OS 選原生腳本，不強制 shell、不授資格	SRC04:L1347	G04	REQ-007,REQ-012	openspec/changes/build-private-ase-stack
.github/workflows/candidate-ci.yml	ADD / CONDITIONAL_PLANNED	B2 僅在批准適用 GitHub CI 時採用；candidate job 只讀，非可信、不發資格	SRC04:L1348	G04	REQ-012,REQ-013	openspec/changes/build-private-ase-stack
private-trust-root/frozen/	SEPARATE_TRUST / NOT_PROVISIONED	B2 前只能設計；B2 依獨立真權限核准後閉合凍結	SRC04:L1349	G05	REQ-007,REQ-012	真獨立受保護 runner/權威（未取得），OpenSpec 僅描述責任
private-trust-root/verifier/check_record.py	OPTIONAL / HOLD	B2 先查現有可信檢查器，可復用不自造；只檢查，不簽發	SRC04:L1350	G05	REQ-012	真獨立受保護 runner/權威（未取得），OpenSpec 僅描述責任
private-trust-root/verifier/test_check_record.py	OPTIONAL / HOLD	B2 在可信隔離面校準，合成資料不得授正式 PASS	SRC04:L1351	G05	REQ-012	真獨立受保護 runner/權威（未取得），OpenSpec 僅描述責任
private-trust-root/.github/workflows/trusted-record.yml	CONDITIONAL / HOLD	B2 條件式可信紀錄工作流，不是發布流程；無真身份保持未取得	SRC04:L1352	G10	REQ-012,REQ-013	真獨立受保護 runner/權威（未取得），OpenSpec 僅描述責任
private-trust-root/runs/	SEPARATE_TRUST / NOT_PROVISIONED	B2/B4 由真獨立 runner 留同件原始觀測、一般 Maker 不可寫	SRC04:L1353	G05	REQ-007,REQ-012	真獨立受保護 runner/權威（未取得），OpenSpec 僅描述責任
delivery/START-HERE.md	ADD / B3_B7_PLANNED	S10 產生實際使用啟動入口（非本輪 AMBP BOOTSTRAP 設計入口）	SRC04:L1354	G06	REQ-001,REQ-025	openspec/changes/build-private-ase-stack
delivery/USER-GUIDE.md	ADD / B3_B7_PLANNED	S10 真宿主繁中非工程指南；含停、恢復與卸載	SRC04:L1355	G06	REQ-001,REQ-025,REQ-027	openspec/changes/build-private-ase-stack
delivery/ACCEPTANCE-REPORT.md	ADD / B7_PLANNED	S09 資格/原始證明，S10 同件只消費不自簽	SRC04:L1356	G06	REQ-012,REQ-025	openspec/changes/build-private-ase-stack
delivery/KNOWN-LIMITATIONS.md	ADD / B7_PLANNED	S10 收件列實際 scope、限制和未驗；不預填說成功	SRC04:L1357	G06	REQ-001,REQ-025	openspec/changes/build-private-ase-stack
quantitative/	SEPARATE_REPO / SYNTHETIC_PILOT_ONLY	S06 按合成/獲准紙上各自裁決；正式獨立 Repo 或交易另案	SRC04:L1358	G08	REQ-016	openspec/changes/build-private-ase-stack
semantic-fabric/	SEPARATE_REPO / SYNTHETIC_PILOT_ONLY	S06 獨立隔離合成 action；實體設備與完整獨立 Repo 另案	SRC04:L1359	G09	REQ-017	openspec/changes/build-private-ase-stack
```
<!-- /AMBP-TRANSPORT -->

### required_checks

<!-- AMBP-TRANSPORT required_checks -->
```tsv
required_check_name	producer	gate	degrade_strategy	status
candidate-smoke	Maker 本機非可信正式身份	G04	不簽資格	NOT_EXECUTED
qualify-record	獨立校準 runner；未綁定	G05	缺證 HOLD	NOT_EXECUTED
pa-ase/qualified	尚無可信發布身份	G01–10 依事前 scope	禁止空集合／未知身份發布	MISSING
selection-benefit	independent paired benchmark report	G07	no paired trials => NOT_MEASURED	NOT_EXECUTED
quant-scope	trusted paper/synthetic verifier	G08	no live key/market spec => paper-only HOLD for live	NOT_EXECUTED
semantic-scope	trusted sandbox action verifier	G09	unknown kernel/rights => synthetic middleware only	NOT_EXECUTED
```
<!-- /AMBP-TRANSPORT -->
