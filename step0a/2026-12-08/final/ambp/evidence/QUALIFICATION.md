# §6.1 修補驗收與主用候選判定

**Subject**：`2026.12.05-local.4`；spec SHA-256 `7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c`；27 REQ／156 scenarios；291 cases／291 bindings；12 tasks 全未勾；Greenfield current 空。此判定只針對 AMBP 設計與候選交付；B3–B7 與產品實跑不在範圍。

| §6.1 檢查 | 實際證據 | 判定 |
|---|---|---|
| 內容與原意 R01–R06 | 九源指紋；279/279 Owner 行 trace；108 條逐字 atoms；SRC01/07/08/09/10/11、SRC04、SRC05、SRC06 最終 fresh reviewer 在指定適用範圍無 residual semantic blocker；36/36 IB 單元；雙 AUDIT 路由 | PASS（適用範圍） |
| Native 規格與工程接線 R03/04/07/08 | OpenSpec 2.0.0 `validate --strict` exit 0；27 deltas；156 scenarios；1 change；12 tasks 0 完成；current 空；DAG 26 edges 無環；單一 Writer | PASS |
| 驗收與工具保真 R06/09/10 | 300 source-derived IDs／291 cases；26 PB 子例／10 alias；108 atoms；實際工具版本/lock/hash；B2 設計不等真跑；產品全部 `NOT_EXECUTED` | PASS（設計）；產品未跑 |
| 防降級負例 R01–R11 | 55 文件／內容變異、14 route 變異、4 transport 變異、8 ZIP 變異；缺件/否定/雙 Writer/循環/假 PASS/錯 digest/unsafe member 均 fail-closed | PASS |
| 可用性與交付 R11 | 正文＋證據附錄 ZIP、manifest/payload digest、本版相對連結、解包 OpenSpec 同 digest、繁中入口與結果、單一 `BOOTSTRAP-START.md` | PASS（候選） |

## 判定

- **AMBP 修補內容與候選交付：PASS（本輪適用 range）**。核准事件在 [approval.json](../governance/approval.json)；Owner 已預授權，不另要第二次真人簽核。
- **主用切換**：本版是唯一主用設計基線；root `PA-ASES_AMBP/ACTIVE-TARGET.json` 指向本 digest，未覆寫 local.1 manifest/snapshot、原件或 local.2/local.3。此為設計主用，不是產品 PASS。
- **PB / 產品**：`PRE_BOOTSTRAP_HOLD` 只剩 Work/Chat 宿主能力（PB-G04／G06）；`PRODUCT_HOLD` 因 B3–B7 全未跑、12 tasks 未勾。兩者不阻擋設計主用判定，但阻擋 B3 與任何產品 PASS。
- **不可推論**：這段 PASS 不代表已安裝、已簽 release、已交易、已公開或已交付產品；也不代表歷史缺件／舊 ABI 已承接。

**唯一恢復入口**：[BOOTSTRAP-START.md](../BOOTSTRAP-START.md)。**唯一主用候選**：本 revision。**rollback**：保留 local.2／local.3 與原 root pointer。

## B1／B2 判定（2026-12-07 更新）

| 項目 | 實際狀態 | 證據 |
|---|---|---|
| B1 local | `PASS`（Codex Local 施工宿主） | [B1-RECEIPT](../bootstrap/B1-RECEIPT.json)＋[B1-DELTA](../bootstrap/B1-DELTA-2026-12-07.json)：OpenSpec exit 0、Git commit/restore、候選寫入 PASS、Windows 寫入 DENY |
| Work/Chat host | Work `PASS_WITH_LIMITS`；Chat `PASS_WITH_LIMITS` | [HOST-PROBE-RESULTS](../bootstrap/HOST-PROBE-RESULTS.json)：十欄實測；Work 同身分、Chat 無網路／root 容器 |
| B2 exact set | `FROZEN_ATTESTED`；291 cases | [exact-set](../b2/exact-set.tsv)、[ATTESTATION-BINDING](../b2/ATTESTATION-BINDING.json) |
| B2 oracle/fixtures | `FROZEN_ATTESTED`／`PLAN_ONLY` | [oracle](../b2/oracle/expected.json)、[fixtures](../b2/fixtures/fixture-manifest.json) |
| B2 校準 | `ATTESTED_STRUCTURAL`＋`13/13` 擴充 | [CALIBRATION-ATTESTED](../b2/CALIBRATION-ATTESTED.json)、[CALIBRATION-EXTENDED](../b2/CALIBRATION-EXTENDED.json) |
| B2 formal freeze | **`FROZEN`（`ATTESTED_STRUCTURAL`）** | [b2-freeze](../b2/b2-freeze.json)、[trust](../b2/trust/README.md) |
| BOOTSTRAP_READY | **YES**（施工宿主＝Codex Local） | PB-G04／G06／G09／G10 已閉，限制已記錄 |

因此 B1／B2 前置已閉，具 B3 入場資格；本次仍不啟動 B3–B7。不得把結構性 attestation 或 Owner 設計批准冒充產品 PASS。

## GitHub 受保護 qualification（2026-12-07）

- Repo `shw097-team/PA-ASES`（public）；main ruleset `28904758`（禁刪除、禁 force-push、需 PR、bypass 空）；`qualification` environment `29804955229`（只允許 `main`）。
- 信任根 `refs/heads/trust-root`（bypass-free ruleset `28907936`）；`qualification` environment 接受 `main`／`trust-root`，但執行的是固定在 trust-root 的 reusable workflow。
- **自主閉環**：Maker 以 `repository_dispatch`（僅需 contents write）觸發，run `47759314085` success；Owner 不需逐輪介入。
- 受保護入口執行：baseline 驗證、四個變異負例、結構檢查（291 案、known-bad 被拒、7 mutants 全拒）、真實 good/bad 行為觀測（9 案；bad 僅在 SRC06:T-RAW 被偵測）與 13/13 擴充校準。
- receipt `6b58b075…`；DSSE 簽章、Fulcio 鏈（至 v1 root）、Rekor SET 與 checkpoint 均驗證通過；SAN 綁 `…@refs/heads/trust-root`。
- 已知平台缺陷：Rekor inclusionProof 的 logIndex 與條目 logIndex 不一致（treeSize 小於條目索引），Merkle inclusion 無法正面驗證；已記錄於 [ATTESTATION-VERIFICATION](../b2/ATTESTATION-VERIFICATION.json)。
- Maker 實測：更新／刪除信任根 DENIED 422、改 workflow／ruleset／environment DENIED 403、刪除 run DENIED 403。
- 受限 Maker：fine-grained PAT 只給 Contents/PR/Actions；admin 端點實測 403；探針分支已刪、PR 已關閉。
- receipt 內 `trust_state=GITHUB_HOSTED_UNPROTECTED` 是受測 workflow 不得自證保護的誠實標記；信任判斷只採平台 attestation 憑證。詳見 [GITHUB-STATUS](../bootstrap/GITHUB-STATUS.json)。
