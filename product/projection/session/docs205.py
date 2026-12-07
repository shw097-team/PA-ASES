import pathlib
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
dl = base/"product"/"delivery"
acc = dl/"ACCEPTANCE-REPORT.md"
t = acc.read_text(encoding="utf-8")
t = t.replace("正式 203 案","正式 205 案")
t = t.replace("| 現行 trust-root | `4acf97adcd1056fb459d531ba570be14e0bbc031`（**203 案**） |","| 現行 trust-root | `04433e1e538853a10626b884616f2b04907c11f0`（**205 案**） |")
t = t.replace("| 正式 verdict | run **47864606101** PASS，**205/205** checks |","| 正式 verdict | run **47866492083** PASS，**207/207** checks |")
t = t.replace("| 候選 | 203 案（已升格） |","| 候選 | 205 案（已升格） |")
t = t.replace("| 剩餘 | **88**（`REMAINING-ADJUDICATION.json`） |","| 剩餘 | **86**（`REMAINING-ADJUDICATION.json`） |")
t = t.replace("- VERIFIED：203 案（205/205）","- VERIFIED：205 案（207/207）")
t = t.replace("- 203 案：已升格，正式 verdict PASS","- 205 案：已升格，正式 verdict PASS")
acc.write_text(t, encoding="utf-8")
(ws/"product"/"delivery"/"ACCEPTANCE-REPORT.md").write_text(t, encoding="utf-8")
(base/"RESUME.md").write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 正式受保護 verdict | **205 案**：run 47866492083 PASS，207/207 checks |
| trust-root | `04433e1e`（205 案＋promotion＋evidence binding）；ruleset active |
| 升格 | 六次受控升格（含一次 fail-closed 修正） |
| 產品候選 | `session-2026-12-07-flat-v18` @ `e53b355` |
| 覆蓋 | **205/291 正式**；剩餘 **86**（EVID 24／PARTIAL 26／HUMAN 18／HOST 6／EXEC 5／UNRES 3／AGG 2／EXCL 2） |
| 一次性剩餘 | environment secret（Owner UI）；JQ J5；D10 真資料 |
| 下一步 | 86 案裁決 → B7/JQ 收件 |

證據：evidence\\QUALIFICATION-B7-FORMAL-205.json、evidence\\PROMOTION-RECEIPT-205.json、evidence\\REMAINING-ADJUDICATION.json
""", encoding="utf-8")
print("docs205")
