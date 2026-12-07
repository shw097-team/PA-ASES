import pathlib, sys
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
dl = base/"product"/"delivery"
groups={}
for cid in harness.THIN: groups.setdefault(cid.split(":")[0],[]).append(cid)
listing="\n".join("- **{0}**（{1}）：{2}".format(k,len(v),", ".join("`"+c+"`" for c in v)) for k,v in sorted(groups.items()))
acc = """# 驗收報告（B7 · 正式 200 → 候選 203 案）

## 1. 受保護狀態

| 項 | 值 |
|---|---|
| 現行 trust-root | `4044d54b06ce1cc7c885d0091b12e120f9a38a9a`（200 案） |
| 正式 verdict | run 47861129382 PASS，202/202 checks |
| 候選 | 203 案（本批次，待升格） |
| 剩餘 | **88**（`REMAINING-ADJUDICATION.json`） |

## 2. Exact set（203，候選）

{listing}

## 3. 升格能力
三次受控升格已實跑（e15c284→032378e→f96456c→4044d54），ruleset 全程恢復。
`promotion` environment 與 workflow 已就位；environment secret 需 Owner UI（憑證無 Secrets 權限）。

## 4. 聲明
- VERIFIED：200 案（202/202）
- 203 案：本機校準，待升格
- CLOSED：未成立（88 案、D10 真資料、JQ 簽署）
""".format(listing=listing)
closure = """# 結案報告（B7 現況）

**未達 CLOSED。**
- 正式：**200/291**（run 47861129382，202/202）
- 候選：**203/291**
- 剩餘：**88 案**
- 待獨立：JQ J5 簽署、D10 真資料決策、B7 收件

## 已完成
1. 三次受控升格（含 ruleset finally 恢復與權威讀回）。
2. 200 案正式 verdict；203 案本機校準。
3. 驗收器四缺口關閉；負測 9/9 全拒。
4. 產品修補五項（空 exact set、per-run raw、deliver 重試、quant universe/paper、freshness/scope）。
"""
known = """# 已知限制（B7）

1. 正式 200/291；候選 203/291；剩餘 88 案 NOT_EXECUTED。
2. environment secret `PAASES_ADMIN_TOKEN` 需 Owner UI（憑證無 Secrets 權限）。
3. D10 真資料 PARTIAL。
4. Chat/Work 入口以各宿主實測為準。
5. 實盤/真資產/Hermes B8 NOT_EXECUTED。
6. Windows 檔案鎖：deliver 有界重試。
"""
for name,text in (("ACCEPTANCE-REPORT.md",acc),("CLOSURE-REPORT.md",closure),("KNOWN-LIMITATIONS.md",known)):
    (dl/name).write_text(text,encoding="utf-8"); (ws/"product"/"delivery"/name).write_text(text,encoding="utf-8")
print("docs203")
