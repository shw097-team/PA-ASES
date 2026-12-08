## Context
此為 Greenfield 目標，不遷移舊 repo；舊失敗保留作案例而不取得舊資格。

## Goals / Non-Goals
串接同版來源、規格、執行和判定；不建立通用排程器、共享產品帳本或新的驗收權威。

## Decisions
唯一規格在本 change。使用 [架構與契約](../../../blueprint/03-architecture-contracts.md) 分配寫入權；case、批准與實測證據各自持有。新任務只讀可攜 bundle，不讀聊天記憶。

## Risks / Trade-offs
單 writer 犧牲部分並行，換取版本可驗。宿主不支援時標明降級而不替宿主認證；異步行動沒有回執時先對帳。

## Migration Plan
先查 B2 凍結、分支工作區與已知可回復版本；依 tasks 切片、同版驗收。失敗保留 delta 和失敗原始證據；不得將未實作版本同步 current。

## Refinements · 2026.12.05-local.2
- Compiler與Builder 由一個 Portable Core 封兩私人入口；各面單獨真證 install/trigger/restore。受保護 verifier 不共 writer。
- PoC0 選可回退單體候選 document/relation/query/export/store，安全匯入與備份驗證須有零部分寫入。PoC1/2 隔離資料/憑證/權威；account ledger 與 ontology 都不能由工程工具直寫。
- 具名技術路由見 PACK03；DAG/slice/試驗/回復見 PACK04。先 B2 信任根，B3 真薄路徑，B4 完整範圍，B5/6 獨立資格與回退，未施工時本 change 永遠不同步 current。

## B2/B3/B4 interface, not another task controller
- `PB4/B1→B2`: same approved snapshot + actual trust path + B1 target probes. In B2 freeze nonempty source-backed case IDs, expected/fixtures, protected runner/env and identity; use independent known-good/known-bad/negative calibration. Do not require an implemented S06 system or S09 product verdict. Calibration failure stops B3.
- `B2→B3`: the same product repository and stable IDs; thin contributions from existing S01/S02/S03/S04/S05/S06/S08/S09/S10/S11 implement and verify one real roundtrip. Use the B2-issued case/runner locator; no product CLI placeholder is claimed runnable. Failed hop resumes from last verified readback, not a second demo repo.
- `B3→B4→B7`: extend in place. DSVT uses scoped cases in [phase-case bindings](../../../acceptance/phase-case-bindings.tsv); keep primary `B4` case set including all 50 PoC0; Q/S each qualify only their applicable scope. Continue B5 on qualified vN (isolated vN+1), B6 clean while preserving pinned providers, B7 per-host same-subject release; revert to the last truly verified version if any exit fails.
- Details: [PoC0](../../../blueprint/poc0-contract.md), [profiles](../../../blueprint/profile-contracts.md), [DAG design](../../../blueprint/04-implementation-verification.md), [receipt/authority](../../../blueprint/03-architecture-contracts.md).

## Same-subject continuation · local.4
- `S02→S03`: candidate export is read-only for construction; build handoff requires applicable source/review/approval and actual grant. Editorial work does not enter B2.
- `S05/S11`: active controller must stop before transfer; a receiver verifies stop, authenticated checkpoint, HEAD/tree/dirty state, remaining actual budget and affected outcomes before it can write. `BLOCKED_EVIDENCE` is not permission to continue an unbounded run.
- `S09/S10`: qualification binds immutable subject asset closure, actual delivery artifact and complete findings; delivery without independent same-subject qualification and demonstrated restore is not D18 closure. Security incidents require containment, authorized human disposition and readmission, not a generic repair retry.

## STEP 0A contract refinements · 2026.12.08-STEP0A-r1（PROPOSED）

> 狀態：候選，未核准、未啟用；canonical `spec.md`、原 REQ／scenario／expected／cases 不變。展開見 PACK03 §03.2／03.6／03.7 與 PACK04 §04.2／04.4／04.5／04.7／04.9。

- **A01 兩個生命週期／Native-first**：B3–B7、S01–S12 只屬 PA-ASES 自身施工；新專案由真實 Chat Compiler 產 bundle，host native Goal/Plan/Task 執行。固定 Sxx handler 不是通用 Builder，缺 task mapping 限域 HOLD。
- **A02 Bundle 單一契約**：producer、adapter、importer 共用實際 schema／validator；候選檢查唯讀，施工 import 需 target／scope／grant／host／approval／DAG／roles，任一失配即拒，current/tasks 零部分寫入。
- **A03 Native task route**：只取真依賴、真 write_scope、可觀測退出的 native task；真併行需重疊 run 與整合回歸，不以串行或文字狀態冒充。
- **A04 Input／effect／資源**：每次效果前固定完整輸入身份與 checkpoint；UNKNOWN 先對帳，APPLIED 依權威 postcondition，同 key 異 payload CONFLICT；不得擴張舊 grant。
- **A05 信任與 required check**：治理／部署缺陷修補，不改原信任規格；Maker 不讀管理秘密；正式升格與 `pa-ase/qualified` 須獨立有權面、精確 subject/run/attestation、保護持續。
- **A06 同件證據**：內容、artifact bytes、run provenance 三層 identity；原 291 exact set／expected 不變；缺／skip／tamper／stale 只 HOLD 受影響責任。
- **A07 OVE／JQ／自舉**：消費原始 O2D 9 runs 與五段／12 指標；合格 vN 真入口做 vN+1；B5/B6/B7 與 S09/S10 分期不循環。
- **A08 封裝／清冊／恢復**：原 ZIP／manifest／簽證不改；B2 READINESS `3658/b305fcff…` vs manifest `3595/b0790608…` 保持 HOLD；ACTIVE-TARGET 的 pb／product 不一致記 finding，不直接改指標。

本節不新增 REQ／scenario／case，不修改 canonical spec；若後續發現真行為矛盾，另開 CR。
