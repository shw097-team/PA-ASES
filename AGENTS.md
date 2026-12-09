# PA-ASES 原生工程入口

2026-12-09 已由 Codex 依法採用並讀回；第一階段 A 隔離候選已由第一階段 B 接管，本檔為現行工程入口。

- 以同一 `PA-ASES-NATIVE-CONSTRUCTION` Mission 的原生 Goal／Plan 施工。進入或恢復時，從登記的 PA-ASES 工作區讀回 `PA-ASES_AMBP/ACTIVE-TARGET.json` 所指 AMBP、approval 及 effective Standing Grant，核對目前 checkout／HEAD／dirty 狀態、宿主權限、資源與 LKG，依實際權限決定可執行範圍。
- 正式工作規格與核銷使用目前 checkout 的 `openspec/changes/build-private-ase-stack/`。原生 Plan 投影既有 tasks，唯一持續接管入口是工作區 `_construction/PA-ASES-NATIVE-CONSTRUCTION/RESUME.md`。Codex Main 是正式 OpenSpec、tasks 與 RESUME 的唯一 Writer。Work 只寫既有隔離候選。退役舊路由前，逐責任核對原意、批准、實際消費者及回復路徑。
- 先看 active AMBP 中的 `toolchain/local-lock.json` 和其原 Seed 參照，按當前宿主實際發現及已准入版本使用工具。需求探明使用 Matt Pocock 的 `grilling`／`domain-modeling`。故障根因、薄切片與完成前驗證分別可用 Superpowers 的 `systematic-debugging`、`test-driven-development`、`verification-before-completion`。Work 有工具缺口時用有效原生能力續行，保留受影響的待核證責任。
- 只並行相互獨立且寫入範圍互斥的工作，共用契約與受保護效果串行。派工附原任務和驗收、基準、讀寫界線、相依、回復方式。Main 整合實際結果和失敗證據。技術疑問查第一手資料及現場版本。合法可行時，對重複故障或擬全域停工做新上下文研究與反查，按具名 finding 修補並重驗受影響責任，持續其餘合法 READY／PREPARABLE。
- 保全原任務、凍結驗收、預期結果、保護域、授權及原始證據。以原受保護資格實際裁決。保留原資源餘額及每根因最多兩種策略的歷史。外部結果 UNKNOWN 時先對帳實際 receiver／postcondition 並維持原 effect key。依原案件流程只把真正需本人或授權方處理的事項送出 ACTION-REQUIRED。

- 角色契約檔 `.codex/agents/*.toml` 在本機版本未由專案級 loader 自動載入；Main 以固定原生 subagent 提示與互斥 write scope 實作同等角色分離，見 `.codex/agents/README.md`。不得宣稱自動 discovery。
