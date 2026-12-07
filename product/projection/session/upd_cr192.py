import json, pathlib, sys
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
dl = base/"product"/"delivery"
old, new = "ea7f9a9dec776bdfdcd20c8655ef00cd2d4609b6", "03035379407ed3d0504c76127ec7cbd9b026dfa0"
for name in ("CR-TRUST-ROOT-B6.md","ACTION-REQUIRED-trust-root-b6.md"):
    p = ws/name
    t = p.read_text(encoding="utf-8").replace(old, new).replace("185 案","192 案").replace("185/185","192/192").replace("**185 / 291**","**192 / 291**").replace("其餘 **106**","其餘 **99**").replace("共 **187**","共 **194**").replace("identity+trusted_harness+185","identity+trusted_harness+192")
    p.write_text(t, encoding="utf-8")
# remaining list
import csv
thin=set(harness.THIN)
rows=list(csv.DictReader(open(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo\acceptance\cases.tsv", encoding="utf-8-sig"), delimiter="\t"))
rem=[r for r in rows if r["case_id"] not in thin]
def cat(cid):
    if cid.startswith("CTRL01:"): return "CTRL01 治理閘門"
    if cid.startswith("SRC06:"): return "SRC06 native 閘門"
    if cid.startswith("SRC05:G"): return "SRC05 gate"
    if cid.startswith("SRC05:AC-Q09") or cid.startswith("SRC05:AC-Q02"): return "Live/paper 專屬（HOLD）"
    if cid.startswith("SRC05:"): return "SRC05 其餘閘門/交付"
    if cid.startswith("SRC04:Q02"): return "Quant 資料完整度（無 API）"
    if cid.startswith("SRC04:"): return "SRC04 meta/量測"
    return "AMBP"
lines=["# 剩餘覆蓋清冊（%d 案）"%len(rem),"","此清單列出尚未由產品 subject harness 執行的驗收 ID。**全部維持 NOT_EXECUTED**；","不因本檔存在而視為 PASS。多數屬治理閘門（G/BX/PB）或需 live/paper/外部供應商證據，","應由受保護評估、證據交叉核對或 Owner 見證完成。",""]
g={}
for r in rem: g.setdefault(cat(r["case_id"]),[]).append(r)
for k in sorted(g):
    lines.append("## %s（%d）"%(k,len(g[k]))); lines.append("")
    for r in g[k]: lines.append("- `%s` — %s"%(r["case_id"],r["expected"]))
    lines.append("")
lines+=["## 合計","","- 已執行（候選 192；正式 86）：192","- 未執行：%d"%len(rem),"- 分母：291（不得縮減）",""]
(ws/"REMAINING-COVERAGE.md").write_text("\n".join(lines), encoding="utf-8")
print("remaining",len(rem))
