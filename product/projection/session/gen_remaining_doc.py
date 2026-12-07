import csv, json, pathlib, sys
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
thin = set(harness.THIN)
rows = list(csv.DictReader(open(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo\acceptance\cases.tsv", encoding="utf-8-sig"), delimiter="\t"))
rem = [r for r in rows if r["case_id"] not in thin]

def cat(cid):
    if cid.startswith("CTRL01:"): return "CTRL01 治理閘門"
    if cid.startswith("SRC06:"): return "SRC06 native 閘門"
    if cid.startswith("SRC05:G"): return "SRC05 gate"
    if cid.startswith("SRC05:AC-Q09") or cid.startswith("SRC05:AC-Q02"): return "Live/paper 專屬（HOLD）"
    if cid.startswith("SRC05:"): return "SRC05 其餘閘門/交付"
    if cid.startswith("SRC04:Q02") or cid.startswith("SRC04:Q06"): return "Quant 資料完整度（無 API）"
    if cid.startswith("SRC04:"): return "SRC04 meta/量測"
    return "AMBP"

lines = ["# 剩餘覆蓋清冊（141 案）", "",
         "此清單列出尚未由產品 subject harness 執行的驗收 ID。**全部維持 NOT_EXECUTED**；",
         "不因本檔存在而視為 PASS。多數屬治理閘門（G/BX/PB）或需 live/paper/外部供應商證據，",
         "應由受保護評估、證據交叉核對或 Owner 見證完成。", ""]
groups = {}
for r in rem:
    groups.setdefault(cat(r["case_id"]), []).append(r)
for k in sorted(groups):
    lines.append(f"## {k}（{len(groups[k])}）")
    lines.append("")
    for r in groups[k]:
        lines.append(f"- `{r['case_id']}` — {r['expected']}")
    lines.append("")
lines += ["## 合計", "", f"- 已執行（正式 86 + 候選 150 的差量）：150", f"- 未執行：{len(rem)}", "- 分母：291（不得縮減）", ""]
p = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\REMAINING-COVERAGE.md")
p.write_text("\n".join(lines), encoding="utf-8")
print(len(rem), p.stat().st_size)
