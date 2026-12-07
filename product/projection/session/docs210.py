import pathlib, json
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
dl = base/"product"/"delivery"
acc = dl/"ACCEPTANCE-REPORT.md"
t = acc.read_text(encoding="utf-8")
t = t.replace("正式 208 案","正式 210 案")
t = t.replace("`8be7e81d65e436137cb60dc65a1ca2c98e751bbe`（**208 案＋evidence binding**）","`63666ac7dadcebb1d172fd91711cd9ae1d4b5100`（**210 案**）")
t = t.replace("run **47869380839** PASS，**210/210** checks（JQ J1–J4 true）","run **47871612146** PASS，**212/212** checks（JQ J1–J4 true）")
t = t.replace("| 候選 | 208 案（已升格） |","| 候選 | 210 案（已升格） |")
t = t.replace("| 剩餘 | **83**（`REMAINING-ADJUDICATION.json`） |","| 剩餘 | **81**（`REMAINING-ADJUDICATION.json`） |")
t = t.replace("- VERIFIED：208 案（210/210）","- VERIFIED：210 案（212/212）")
t = t.replace("- 208 案：已升格，正式 verdict PASS","- 210 案：已升格，正式 verdict PASS")
acc.write_text(t, encoding="utf-8")
(ws/"product"/"delivery"/"ACCEPTANCE-REPORT.md").write_text(t, encoding="utf-8")
(base/"RESUME.md").write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 正式受保護 verdict | **210 案**：run 47871612146 PASS，212/212 checks |
| JQ | J1–J4 true；J5 PENDING_INDEPENDENT_SIGNOFF |
| trust-root | `63666ac7`（210 案＋evidence binding） |
| 升格 | 十次受控升格（含一次 fail-closed 修正、一次 evidence refresh） |
| 產品候選 | `session-2026-12-07-flat-v19` @ `39c8c6f`（controller／docparse） |
| 覆蓋 | **210/291 正式**；剩餘 **81**（EXEC_ELSEWHERE 19／EVID 11／PARTIAL 22／HUMAN 18／HOST 6／UNRES 1／AGG 2／EXCL 2） |
| 一次性剩餘 | environment secret（Owner UI）；JQ J5 簽署；D10 真資料 |
| 下一步 | 81 案裁決 → B7/JQ 收件 |

證據：evidence\\QUALIFICATION-B7-FORMAL-210.json、evidence\\PROMOTION-RECEIPT-210.json、evidence\\REMAINING-ADJUDICATION.json
""", encoding="utf-8")
print("docs210")
