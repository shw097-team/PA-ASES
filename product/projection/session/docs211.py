import pathlib
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
dl = base/"product"/"delivery"
acc = dl/"ACCEPTANCE-REPORT.md"
t = acc.read_text(encoding="utf-8")
t = t.replace("正式 210 案","正式 211 案")
t = t.replace("`63666ac7dadcebb1d172fd91711cd9ae1d4b5100`（**210 案**）","`d637d99628832ebed0a8cab83f65e543aa8c0e53`（**211 案**）")
t = t.replace("run **47871612146** PASS，**212/212** checks（JQ J1–J4 true）","run **47873657605** PASS，**213/213** checks（JQ J1–J4 true）")
t = t.replace("| 候選 | 210 案（已升格） |","| 候選 | 211 案（已升格） |")
t = t.replace("| 剩餘 | **81**（`REMAINING-ADJUDICATION.json`） |","| 剩餘 | **80**（0 unresolved） |")
t = t.replace("- VERIFIED：210 案（212/212）","- VERIFIED：211 案（213/213）")
t = t.replace("- 210 案：已升格，正式 verdict PASS","- 211 案：已升格，正式 verdict PASS")
acc.write_text(t, encoding="utf-8")
(ws/"product"/"delivery"/"ACCEPTANCE-REPORT.md").write_text(t, encoding="utf-8")
(base/"RESUME.md").write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 正式受保護 verdict | **211 案**：run 47873657605 PASS，213/213 checks |
| JQ | J1–J4 true；J5 PENDING_INDEPENDENT_SIGNOFF |
| trust-root | `d637d996`（211 案＋evidence binding） |
| 升格 | 十一次受控升格 |
| 產品候選 | `session-2026-12-07-flat-v21` @ `be76312` |
| 覆蓋 | **211/291 正式**；剩餘 **80**（0 UNRESOLVED；EXEC_ELSEWHERE 19／EVID 11／PARTIAL 22／HUMAN 18／HOST 6／AGG 2／EXCL 2） |
| 一次性剩餘 | environment secret（Owner UI）；JQ J5 簽署；D10 真資料 |
| 下一步 | 80 案裁決（證據消費/見證）→ B7/JQ 收件 |

證據：evidence\\QUALIFICATION-B7-FORMAL-211.json、evidence\\PROMOTION-RECEIPT-211.json、evidence\\REMAINING-ADJUDICATION.json
""", encoding="utf-8")
print("docs211")
