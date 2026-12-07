import pathlib, json
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
dl = base/"product"/"delivery"
acc = dl/"ACCEPTANCE-REPORT.md"
t = acc.read_text(encoding="utf-8")
t = t.replace("正式 205 案","正式 208 案")
t = t.replace("`04433e1e538853a10626b884616f2b04907c11f0`（**205 案**）","`41602331619f10986fa2c91f5ce036d45fc4e20b`（**208 案**）")
t = t.replace("run **47866492083** PASS，**207/207** checks","run **47868593035** PASS，**210/210** checks")
t = t.replace("| 候選 | 205 案（已升格） |","| 候選 | 208 案（已升格） |")
t = t.replace("| 剩餘 | **86**（`REMAINING-ADJUDICATION.json`） |","| 剩餘 | **83**（`REMAINING-ADJUDICATION.json`） |")
t = t.replace("- VERIFIED：205 案（207/207）","- VERIFIED：208 案（210/210）")
t = t.replace("- 205 案：已升格，正式 verdict PASS","- 208 案：已升格，正式 verdict PASS")
acc.write_text(t, encoding="utf-8")
(ws/"product"/"delivery"/"ACCEPTANCE-REPORT.md").write_text(t, encoding="utf-8")
(base/"RESUME.md").write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 正式受保護 verdict | **208 案**：run 47868593035 PASS，210/210 checks |
| JQ | J1–J4 true；J5 PENDING_INDEPENDENT_SIGNOFF |
| trust-root | `41602331619f10986fa2c91f5ce036d45fc4e20b`（208 案） |
| 升格 | 八次受控升格（含一次 fail-closed 修正） |
| 產品候選 | `session-2026-12-07-flat-v18` @ `e53b355` |
| 覆蓋 | **208/291 正式**；剩餘 **83**（EVID 21／PARTIAL 26／HUMAN 18／HOST 6／EXEC 5／UNRES 3／AGG 2／EXCL 2） |
| 一次性剩餘 | environment secret（Owner UI）；JQ J5 簽署；D10 真資料 |
| 下一步 | 83 案裁決 → B7/JQ 收件 |

證據：evidence\\QUALIFICATION-B7-FORMAL-208.json、evidence\\PROMOTION-RECEIPT-208.json、evidence\\REMAINING-ADJUDICATION.json
""", encoding="utf-8")
print("docs208")
