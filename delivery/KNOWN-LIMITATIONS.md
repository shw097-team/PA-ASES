# 已知限制（R23）

1. 正式 **226/291**（candidate `79850e1`）；剩餘 65 案已逐案分類（見 `REMAINING-ADJUDICATION.md` 與 `ADJUDICATION-DOSSIER.md`）。
2. vN+1 候選 `78f34ea` 已取得受保護資格（run 47987479003，226/226 PASS），但**尚未升格**；正式資格仍以 `79850e1` 為準。
3. JQ 五維合取 **NOT_PASS**：OVE 資料已量測（九次試驗、12 指標），仍待 Maker 以外身分獨立裁決；RCV／IAQA／GACA／EIFS PARTIAL。
4. Chat／Work 只有 metadata 級觸發；PROVEN 需 `functional_evidence: true`（D01/D02/D05 目前 PARTIAL）。
5. 舊 `bundle_digest`／`dist_digest` 仍含 `created_at`，不可用作重建比較；穩定身分請用 `content_digest`（R23）。
6. environment secret `PAASES_ADMIN_TOKEN` 需 Owner 於獨立管理面設定；`pa-ase/qualified` 尚未列為 required check。
7. 實盤／真資產／Hermes B8 NOT_EXECUTED；D10 真資料另行 qualification。
8. Windows 檔案鎖：deliver 有界重試。
9. PROVEN_LOCAL 不等於完整 BX 正式資格；Chat／Work 宿主資格仍待 Owner 實機見證。
10. Manifest 的 sha256 以 LF（git blob）計算；Windows CRLF 工作樹的 raw hash 會不同，重建比較前必須先正規化換行。
