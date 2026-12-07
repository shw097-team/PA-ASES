import json, pathlib, sys
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
delivery = base/"product"/"delivery"
groups = {}
for cid in harness.THIN:
    groups.setdefault(cid.split(":")[0], []).append(cid)
listing = "\n".join("- **{0}**（{1}）：{2}".format(k, len(v), ", ".join("`"+c+"`" for c in v))
                    for k, v in sorted(groups.items()))

acc = """# 驗收報告（B6 · 正式 86 案 / 候選 150 案）

## 1. 兩層狀態

| 層 | 狀態 | 依據 |
|---|---|---|
| 正式受保護（trust-root `e15c284`） | **PASS，86 案** | run `47834842228`，product_subject 88/88 |
| 候選（`tr-product-subject-b5` @ `cb52d44`） | **本機校準 PASS，150 案** | 4×全量 PASS、observed 0 差異、受保護入口模擬 PASS |
| 候選升格 | **未執行**（無隔離管理面） | `ACTION-REQUIRED-trust-root-b6.md` |
| 產品候選 | `session-2026-12-07-flat-v7` @ `d3462b8` | 含兩項產品修補 |

## 2. 正式受保護 run（86 案）

| 項 | 值 |
|---|---|
| run | `47834842228`（conclusion success） |
| candidate | `dff28599c7e3352108b8c9537c40131e428a863c` |
| trust-root | `e15c28432887607878e10ef1fea9e37f8f758422` |
| product_subject | 88 checks 全 true（identity、trusted_harness、86 案 raw＋凍結 observed） |
| required_checks | 六項全 true；7/7 mutants；checked=expected=291 |
| 證據 | `evidence/QUALIFICATION-B5-FORMAL-86.json`、`evidence/qualification-b5/` |

## 3. 候選 150 案（未升格）

- Harness 150/150 PASS ×4；`observed` 跨次 0 差異。
- Flat 候選模擬：受保護入口 PASS、required_checks 六項全 true。
- 產品修補：
  1. `consume` 拒收空 exact set；
  2. `run_exact_set` 以 `raw/<run_id>/` 保存，避免覆寫失敗 raw。
- 證據：`evidence/CANDIDATE-150-CALIBRATION.json`。

## 4. Exact set（候選 150，不增不減）

{listing}

## 5. 覆蓋率

- 正式生效：**86 / 291**
- 已校準候選：**150 / 291**
- 未執行：**141**（清冊與分類見 `REMAINING-COVERAGE.md`）；一律 NOT_EXECUTED，不記 PASS。

## 6. 聲明等級

| 等級 | 狀態 |
|---|---|
| DESIGNED / IMPLEMENTED / EXECUTED | 成立（含受保護 86 案 real run） |
| VERIFIED | 成立（88/88 獨立重判） |
| QUALIFIED（product-thin） | 成立（86 案）；150 案待升格 |
| DELIVERED | 進行中（安裝/回復/文件已具備，B7 收件未完成） |
| CLOSED | 未成立（141 案與 D10 未完成） |

## 7. 限制

- 141 案未執行；D10（PoC1/2 真資料）PARTIAL。
- 實盤／真資產／Hermes B8 依 `SCOPE-DETERMINATION.md` 保持 NOT_EXECUTED。
""".format(listing=listing)

closure = """# 結案報告（B6 現況）

## 結論

**未達 CLOSED。** 正式受保護資格為 **86/291 PASS**；候選 **150/291** 已本機校準但
尚未升格（無隔離管理面）；其餘 **141 案**與 D10 未完成。

## 已成立

1. 受保護 86 案 PASS（run `47834842228`，88/88 checks）。
2. 驗收器四缺口關閉（exact-set 唯一性、observed 凍結重判、trusted harness 綁定、Required Check 收斂）。
3. 候選 150 案：4×全量 PASS、observed 0 差異、受保護入口模擬 PASS。
4. 產品修補：空 exact set 拒收、per-run raw 保存（不覆寫失敗）。
5. 驗收器負測 9/9 全拒。
6. B3–B5 既有成果維持有效；私人 install/UI/backup/restore/rollback 讀回通過。
7. 141 案已分類列冊（`REMAINING-COVERAGE.md`），未以推論記 PASS。

## 未完成（阻斷 CLOSED）

| 項目 | 現況 | 唯一安全續行 |
|---|---|---|
| trust-root 升格至 150 | 未執行 | 隔離管理面依 `ACTION-REQUIRED-trust-root-b6.md` |
| 剩餘 141 案 | NOT_EXECUTED | 治理閘門以受保護評估/證據核對；live/paper 需實體資源 |
| D10 PoC1/2 真資料 | PARTIAL | 真資料版本或明示 no-qualification |
| B7 最終收件 | 未完成 | Owner 驗收與 CLOSED 判定 |

## 資源

額外費用 NT$0；未擴張平台權限；未上傳任何憑證。
"""

known = """# 已知限制（B6）

1. **覆蓋率**：正式 86/291；候選 150/291；其餘 141 案 NOT_EXECUTED。
2. **升格未執行**：無人值守 session 無真正隔離的管理面，依 Owner 條款保留現行 trust-root。
3. **D10（PoC1/2 真資料）**：PARTIAL。
4. **Chat／Work 入口**：私人 plugin 已安裝並觸發；跨宿主以各宿主實測為準。
5. **實盤／真資產／Hermes B8**：依 `SCOPE-DETERMINATION.md` 保持 NOT_EXECUTED。
6. **Windows 檔案重命名**：少數 rollback 案例在 Windows 可能受檔案鎖影響而暫時失敗（Linux CI 不受影響）。
7. **workflow 斷言**：`observed.json` 存在性斷言未推送（Maker token 缺 workflow scope）；缺少時評估器仍 fail-closed。
"""

for name, text in (("ACCEPTANCE-REPORT.md", acc), ("CLOSURE-REPORT.md", closure), ("KNOWN-LIMITATIONS.md", known)):
    (delivery/name).write_text(text, encoding="utf-8")
    print(name, len(text))
