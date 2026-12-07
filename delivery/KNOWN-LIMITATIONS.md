# 已知限制（B5）

1. **覆蓋率**：正式受保護驗收為 **86/291**；其餘 205 案尚未執行，不得視為已合格。
2. **D10（PoC1/2 真資料）**：維持 PARTIAL；合成 fixture 已通過，但真資料版本未取得。
3. **Chat／Work 入口**：私人 skills-plugin 已建立、安裝並觸發；跨宿主能力仍以各宿主實測為準（`ADAPTERS.md`）。
4. **真 browser**：P0-31/T14 以本機 HTTP 服務驗證；沙箱內 socket 受限時於宿主執行。
5. **實盤／真資產／Hermes B8**：依 `SCOPE-DETERMINATION.md` 保持 NOT_EXECUTED。
6. **workflow 斷言**：`observed.json` 存在性斷言未推送（Maker token 缺 workflow scope）；缺少時評估器仍 fail-closed（`SUMMARY_UNREADABLE`）。
7. **時間相依量測**：AC-007 逾時案例在極短預算下可能完成 0 或 1 個切片；觀測已改為布林值，不凍結時間敏感數字。
