# 已知限制（B7）

1. 正式 200/291；候選 203/291；剩餘 88 案 NOT_EXECUTED。
2. environment secret `PAASES_ADMIN_TOKEN` 需 Owner UI（憑證無 Secrets 權限）。
3. D10 真資料 PARTIAL。
4. Chat/Work 入口以各宿主實測為準。
5. 實盤/真資產/Hermes B8 NOT_EXECUTED。
6. Windows 檔案鎖：deliver 有界重試。

## R20 追加限制
- 自舉可功能重建，但 bundle digest 非 content-addressed（含 created_at）；不得宣稱同 digest 重建或位元級可重現。見 vidence/SELFHOST-R20.json 與 FINDINGS-R20.md F-R20-11。

- determinism 修正（排除 created_at）在現行受保護 oracle 下會使 BX04/PB-G06 失敗；需 coordinated CR 更新 harness＋產品後重新凍結。未套用。
