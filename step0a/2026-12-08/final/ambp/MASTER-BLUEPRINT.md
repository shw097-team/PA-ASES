# PA-ASES AMBP｜原生自舉與多宿主整合主藍圖

**2026.12.08-local.5-step0a · STEP 0A 契約細化已落盤之設計基線（AMBP_APPROVED / APPROVED_TARGET；產品 HOLD）**。唯一 scope：GPT private／Chat Compiler、Work/Codex Builder、三 Profiles、PoC0 完整文件庫與按合法凍結適用的合成／paper PoC1/2；Hermes B8 另案。沒有產品安裝或產品技術 PASS；設計主用已記錄，PB/產品仍 HOLD。

1. [PACK01 原意、成果、策略與 Owner Review](blueprint/01-intent-outcomes.md) — 誰要什麼、流轉時保留什麼、不得擴張什麼。
2. [PACK02 領域、本體、需求索引](blueprint/02-domain-requirements.md) — 指向唯一 native delta；[PoC0 工程契約](blueprint/poc0-contract.md) 與 [領域介面](blueprint/profile-contracts.md)。
3. [PACK03 架構、契約、宿主](blueprint/03-architecture-contracts.md) — A0–A6、兩入口四技能、三 Runtime、[方法與工具裁適](blueprint/method-routing.md)。
4. [PACK04 施工、驗收、交付](blueprint/04-implementation-verification.md) — B2 先凍結，B3 真 thin、B4 同庫 full、B5/6 自舉、B7 逐宿主交件。見[原始案例正文](blueprint/execution-cases.md)及[驗收設計](acceptance/README.md)。

## 唯一可施工權威

[候選 snapshot](governance/target-snapshot.json) → OpenSpec 2.0.0 `spec-driven`：[proposal](openspec/changes/build-private-ase-stack/proposal.md) / [唯一目標](openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md) / [design](openspec/changes/build-private-ase-stack/design.md) / [未施工 tasks](openspec/changes/build-private-ase-stack/tasks.md)。Greenfield current 是空的；有且僅有一個 ordered delta。未實作不得 sync/archive 或勾 tasks。[切片索引](governance/slice-interfaces.tsv)無狀態欄，不是第二 tracker。[單一 MD 全文](PA-ASES_AMBP_MASTER_單一版.md)及[傳輸資料](READONLY-EXPORT.md)均派生、不可改寫規格。

## 收件與恢復

先讀 [BOOTSTRAP-START](BOOTSTRAP-START.md)，再讀 [實際結果 / PB-D11](AMBP-RESULT.md)。[驗證清冊](governance/manifest.json)對應正文＋附錄，從同名同版兩 ZIP 裝配；[產製差量及剩餘未決](evidence/REPAIR-REVIEW.md)只證觀測，不作施工權威。
