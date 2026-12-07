import pathlib
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
dl = base/"product"/"delivery"
acc = dl/"ACCEPTANCE-REPORT.md"
t = acc.read_text(encoding="utf-8")
t = t.replace("正式 212 案","正式 214 案")
t = t.replace("`5e4d36868c4337ea66540d9c94f11fb30e8249fd`（**212 案＋強化驗收器**）","`eda1b49ca43397c3903c0a136eb038fbe6efde27`（**214 案**）")
t = t.replace("run **47877742201** PASS，**214/214** checks（7 negatives，jobs 全 success，JQ J1–J4 true）","run **47880741417** PASS，**216/216** checks（jobs 全 success，JQ J1–J4 true）")
t = t.replace("| 候選 | 212 案（已升格） |","| 候選 | 214 案（已升格） |")
t = t.replace("| 剩餘 | **79**（0 unresolved） |","| 剩餘 | **77**（0 unresolved） |")
t = t.replace("- VERIFIED：212 案（214/214）","- VERIFIED：214 案（216/216）")
t = t.replace("- 212 案：已升格，正式 verdict PASS","- 214 案：已升格，正式 verdict PASS")
acc.write_text(t, encoding="utf-8")
(ws/"product"/"delivery"/"ACCEPTANCE-REPORT.md").write_text(t, encoding="utf-8")
(base/"RESUME.md").write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 正式受保護 verdict | **214 案**：run 47880741417 PASS，216/216 checks |
| 驗收器 | 6 個攻擊負測＋control；promotion 要求每個 job success |
| JQ | J1–J4 true；J5 PENDING_INDEPENDENT_SIGNOFF |
| trust-root | `eda1b49c`（214 案） |
| 升格 | 十四次受控升格 |
| 產品候選 | `session-2026-12-07-flat-v22` @ `8aedcdd` |
| 覆蓋 | **214/291 正式**；剩餘 **77**（EXEC 19／PARTIAL 22／HUMAN 18／EVID 8／HOST 6／AGG 2／EXCL 2） |
| 一次性剩餘 | environment secret（Owner UI）；JQ J5 簽署；D10 真資料 |
| 下一步 | 77 案外部裁決 → B7/JQ 收件 |

證據：evidence\\QUALIFICATION-B7-FORMAL-214.json、evidence\\PROMOTION-RECEIPT-214.json
""", encoding="utf-8")
print("docs214")
