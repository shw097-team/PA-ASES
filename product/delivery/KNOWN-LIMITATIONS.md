# 已知限制（R22）

1. 正式 **226/291**（candidate `79850e1`）；剩餘 65 案已逐案分類（見 `REMAINING-ADJUDICATION.md` 與 `ADJUDICATION-DOSSIER.md`）。
2. 工作副本已含**未升格的新候選**（啟動器修正、工具與文件）；本地 226/226 PASS，但正式資格仍以 `79850e1` 為準。
3. JQ 五維合取 **NOT_PASS**：OVE NOT_MEASURED；RCV／IAQA／GACA／EIFS PARTIAL。Maker 不得自核。
4. Chat／Work 只有 metadata 級觸發；PROVEN 需 `functional_evidence: true`（D01/D02/D05 目前 PARTIAL）。
5. bundle／dist digest 含 `created_at`，不保證同 digest 重建；修正需 coordinated CR（`CHANGE-REQUEST-determinism-r21.md`），未套用。
6. environment secret `PAASES_ADMIN_TOKEN` 需 Owner 於獨立管理面設定。
7. 實盤／真資產／Hermes B8 NOT_EXECUTED；D10 真資料另行 qualification。
8. Windows 檔案鎖：deliver 有界重試。
9. run 47958454241 的 artifact bytes 尚未在本機驗證（需具權限下載）。
