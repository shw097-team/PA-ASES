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
