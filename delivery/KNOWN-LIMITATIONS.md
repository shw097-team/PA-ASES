# 已知限制（B6）

1. **覆蓋率**：正式 86/291；候選 185/291；其餘 106 案 NOT_EXECUTED。
2. **升格未執行**：無人值守 session 無真正隔離的管理面，依 Owner 條款保留現行 trust-root。
3. **D10（PoC1/2 真資料）**：PARTIAL。
4. **Chat／Work 入口**：私人 plugin 已安裝並觸發；跨宿主以各宿主實測為準。
5. **實盤／真資產／Hermes B8**：依 `SCOPE-DETERMINATION.md` 保持 NOT_EXECUTED。
6. **Windows 檔案鎖**：`deliver` 已加入有界重試；Linux CI 不受影響。
7. **workflow 斷言**：`observed.json` 存在性斷言未推送（Maker token 缺 workflow scope）；缺少時評估器仍 fail-closed。
