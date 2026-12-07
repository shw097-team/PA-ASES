import json, pathlib, sys
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
dl = base/"product"/"delivery"
groups={}
for cid in harness.THIN: groups.setdefault(cid.split(":")[0],[]).append(cid)
listing="\n".join("- **{0}**（{1}）：{2}".format(k,len(v),", ".join("`"+c+"`" for c in v)) for k,v in sorted(groups.items()))
acc = """# 驗收報告（B7 · 正式 86 案 / 候選 195 案）

## 1. 兩層狀態

| 層 | 狀態 | 依據 |
|---|---|---|
| 正式受保護（trust-root `e15c284`） | **PASS，86 案** | run `47834842228`，product_subject 88/88 |
| 候選（`tr-product-subject-b5`） | **本機校準 PASS，195 案** | 2×全量 PASS、observed 0 差異 |
| 候選升格 | 待執行（promotion 已工程化） | `.github/workflows/promotion.yml` + `b2/promotion/promote.py` |
| 產品候選 | `session-2026-12-07-flat-v14` | 含 quant universe/paper 與三項修補 |

## 2. 正式受保護 run（86 案）

run `47834842228`，candidate `dff28599`，product_subject 88/88，required_checks 全 true。
證據：`evidence/QUALIFICATION-B5-FORMAL-86.json`、`evidence/qualification-b5/`。

## 3. 候選 195 案

- Harness 195/195 PASS ×2；observed 跨次 0 差異。
- 新增：survivorship as-of universe（Q02）、synthetic paper session（Q09）、rerun 保留失敗、雙工作區併行、錯配偵測、無過度聲明。
- 產品修補：空 exact set 拒收、per-run raw、deliver 重試。
- 證據：`evidence/CANDIDATE-195-CALIBRATION.json`。

## 4. Exact set（候選 195，不增不減）

{listing}

## 5. 覆蓋率

- 正式：**86/291**；候選：**195/291**；未執行：**96**（`REMAINING-COVERAGE.md`）。

## 6. 聲明等級

| 等級 | 狀態 |
|---|---|
| EXECUTED / VERIFIED | 成立（受保護 86 案） |
| QUALIFIED（product-thin） | 成立（86 案）；195 案待升格 |
| DELIVERED | 進行中 |
| CLOSED | 未成立 |
""".format(listing=listing)
closure = """# 結案報告（B7 現況）

**未達 CLOSED。** 正式 86/291；候選 195/291；剩餘 96 案與 D10 未完成。
升格能力已工程化為 `promotion` workflow（受保護環境 + 一次性 secret  provisioning）。

## 已成立
1. 受保護 86 案 PASS（run 47834842228）。
2. 候選 195 案本機校準 PASS×2、observed 0 差異。
3. 產品修補三項；quant survivorship/paper 能力。
4. 驗收器負測 9/9 全拒。

## 未完成
| 項目 | 現況 | 續行 |
|---|---|---|
| 首次升格 | 待環境 secret | `promotion` workflow（bootstrap 一次） |
| 剩餘 96 案 | 分類列冊 | 證據消費/聚合/真宿主/見證 |
| D10 真資料 | PARTIAL | 合成已納入；真資料另行裁定 |
| B7 收件 | 未完成 | 升格後正式 qualification |
"""
known = """# 已知限制（B7）

1. 正式 86/291；候選 195/291；剩餘 96 案 NOT_EXECUTED。
2. 升格需一次性環境 secret（`promotion` environment）；之後可自動化。
3. D10 真資料 PARTIAL。
4. Chat/Work 入口以各宿主實測為準。
5. 實盤/真資產/Hermes B8 NOT_EXECUTED。
6. Windows 檔案鎖：deliver 有界重試。
7. workflow 斷言未推送（缺 workflow scope）。
"""
for name,text in (("ACCEPTANCE-REPORT.md",acc),("CLOSURE-REPORT.md",closure),("KNOWN-LIMITATIONS.md",known)):
    (dl/name).write_text(text,encoding="utf-8"); (ws/"product"/"delivery"/name).write_text(text,encoding="utf-8")
(base/"RESUME.md").write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 正式受保護 verdict | run **47834842228**：PASS，86 案，88/88 |
| trust-root | `e15c284`（86 案）；ruleset active |
| 候選 trust-root | `tr-product-subject-b5`（**195 案**，promotion 已工程化） |
| 候選產品 | `session-2026-12-07-flat-v14` |
| 本機校準 | 195/195 PASS×2、observed 0 差異 |
| 覆蓋 | **86/291 正式**、**195/291 候選**；剩餘 **96** |
| 升格 | `.github/workflows/promotion.yml`；一次性 provisioning `PAASES_ADMIN_TOKEN`（environment `promotion`） |
| 之後 | 首次 bootstrap 升格 → 正式 qualification → 剩餘 96 案裁定 → B7/JQ/D 收件 |

證據：evidence\\QUALIFICATION-B5-FORMAL-86.json、evidence\\CANDIDATE-195-CALIBRATION.json
""",encoding="utf-8")
print("docs 195 done")
