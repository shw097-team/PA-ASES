import json, pathlib, sys
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
dl = base/"product"/"delivery"
groups={}
for cid in harness.THIN: groups.setdefault(cid.split(":")[0],[]).append(cid)
listing="\n".join("- **{0}**（{1}）：{2}".format(k,len(v),", ".join("`"+c+"`" for c in v)) for k,v in sorted(groups.items()))
acc = """# 驗收報告（B7 · 正式 86 案 / 候選 192 案）

## 1. 兩層狀態

| 層 | 狀態 | 依據 |
|---|---|---|
| 正式受保護（trust-root `e15c284`） | **PASS，86 案** | run `47834842228`，product_subject 88/88 |
| 候選（`tr-product-subject-b5` @ `0303537`） | **本機校準 PASS，192 案** | 2×全量 PASS、observed 0 差異、受保護入口模擬 PASS |
| 候選升格 | **未執行**（無隔離管理面） | `ACTION-REQUIRED-trust-root-b6.md` |
| 產品候選 | `session-2026-12-07-flat-v13` | 含三項產品修補 |

## 2. 正式受保護 run（86 案）

| 項 | 值 |
|---|---|
| run | `47834842228`（conclusion success） |
| candidate | `dff28599c7e3352108b8c9537c40131e428a863c` |
| trust-root | `e15c28432887607878e10ef1fea9e37f8f758422` |
| product_subject | 88 checks 全 true |
| required_checks | 六項全 true；7/7 mutants；checked=expected=291 |
| 證據 | `evidence/QUALIFICATION-B5-FORMAL-86.json`、`evidence/qualification-b5/` |

## 3. 候選 192 案（未升格）

- Harness 192/192 PASS ×2；`observed` 跨次 0 差異。
- 產品修補：空 exact set 拒收、per-run raw 保存、deliver 目錄切換重試。
- 新增可執行行為：rerun 保留失敗歷史、兩個隔離工作區併行 chain、獨立對照偵測錯配、無過度聲明。
- 證據：`evidence/CANDIDATE-192-CALIBRATION.json`。

## 4. Exact set（候選 192，不增不減）

{listing}

## 5. 覆蓋率

- 正式生效：**86 / 291**
- 已校準候選：**192 / 291**
- 未執行：**99**（`REMAINING-COVERAGE.md`），一律 NOT_EXECUTED。

## 6. 聲明等級

| 等級 | 狀態 |
|---|---|
| DESIGNED / IMPLEMENTED / EXECUTED | 成立（含受保護 86 案 real run） |
| VERIFIED | 成立（88/88 獨立重判） |
| QUALIFIED（product-thin） | 成立（86 案）；192 案待升格 |
| DELIVERED | 進行中 |
| CLOSED | 未成立（99 案與 D10 未完成） |
""".format(listing=listing)
closure = """# 結案報告（B7 現況）

## 結論

**未達 CLOSED。** 正式受保護資格為 **86/291 PASS**；候選 **192/291** 已本機校準但
尚未升格（無隔離管理面）；其餘 **99 案**與 D10 未完成。

## 已成立

1. 受保護 86 案 PASS（run `47834842228`，88/88 checks）。
2. 驗收器四缺口關閉。
3. 候選 192 案：2×全量 PASS、observed 0 差異。
4. 產品修補：空 exact set 拒收、per-run raw、deliver 重試。
5. 驗收器負測 9/9 全拒。
6. 99 案已分類列冊（`REMAINING-COVERAGE.md`），未以推論記 PASS。

## 未完成（阻斷 CLOSED）

| 項目 | 現況 | 唯一安全續行 |
|---|---|---|
| trust-root 升格至 192 | 未執行 | 隔離管理面依 `ACTION-REQUIRED-trust-root-b6.md` |
| 剩餘 99 案 | NOT_EXECUTED | 治理閘門證據核對；live/paper 需實體資源 |
| D10 PoC1/2 真資料 | PARTIAL | 真資料版本或明示 no-qualification |
| B7 最終收件 | 未完成 | Owner 驗收與 CLOSED 判定 |
"""
known = """# 已知限制（B7）

1. **覆蓋率**：正式 86/291；候選 192/291；其餘 99 案 NOT_EXECUTED。
2. **升格未執行**：無人值守 session 無真正隔離的管理面。
3. **D10（PoC1/2 真資料）**：PARTIAL。
4. **Chat／Work 入口**：私人 plugin 已安裝並觸發；跨宿主以各宿主實測為準。
5. **實盤／真資產／Hermes B8**：NOT_EXECUTED。
6. **Windows 檔案鎖**：deliver 已加入有界重試。
7. **workflow 斷言**：observed.json 存在性斷言未推送（缺 workflow scope）。
"""
for name,text in (("ACCEPTANCE-REPORT.md",acc),("CLOSURE-REPORT.md",closure),("KNOWN-LIMITATIONS.md",known)):
    (dl/name).write_text(text,encoding="utf-8"); (ws/"product"/"delivery"/name).write_text(text,encoding="utf-8")
cal = json.loads((ws/"CANDIDATE-185-CALIBRATION.json").read_text(encoding="utf-8"))
cal["candidate_trust_root"]={"branch":"tr-product-subject-b5","commit":"03035379407ed3d0504c76127ec7cbd9b026dfa0","exact_set":192,"parent":"ea7f9a9dec776bdfdcd20c8655ef00cd2d4609b6"}
cal["harness"]={"cases":192,"local_full_runs":2,"verdicts":["PASS 192/192","PASS 192/192"],"observed_reproducibility":"0 differences across the two full runs"}
cal["coverage"]={"executed":192,"denominator":291,"remaining":99}
cal["candidate_product"]={"branch":"session-2026-12-07-flat-v13","commit":"HEAD recorded in run manifest"}
(ws/"CANDIDATE-192-CALIBRATION.json").write_text(json.dumps(cal,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
(ws/"CANDIDATE-185-CALIBRATION.json").unlink(missing_ok=True)
base_resume = """# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 正式受保護 verdict | run **47834842228**：PASS，86 案，88/88 checks，candidate `dff28599` |
| trust-root | `e15c284`（86 案）；ruleset `28907936` active |
| 候選 trust-root（待升格） | `tr-product-subject-b5` @ `0303537`（**192 案**） |
| 候選產品 | `session-2026-12-07-flat-v13` |
| 本機校準 | 192/192 PASS×2、observed 0 差異、受保護入口 pre-flight PASS |
| 正式／候選覆蓋 | **86/291 正式**、**192/291 候選**；剩餘 **99**（`delivery/REMAINING-COVERAGE.md`） |
| 產品修補 | 空 exact set 拒收、per-run raw、deliver 重試 |
| 唯一安全續行 | 隔離管理面依 `delivery/ACTION-REQUIRED-trust-root-b6.md`：e15c284→0303537 → dispatch v13 → 讀回 manifest |
| 之後 | 99 案治理證據核對、D10 決策、B7 收件、CLOSED 判定 |

證據：evidence\\QUALIFICATION-B5-FORMAL-86.json、evidence\\CANDIDATE-192-CALIBRATION.json、evidence\\qualification-b5\\
"""
(base/"RESUME.md").write_text(base_resume,encoding="utf-8")
print("docs+cal done", len(harness.THIN))
