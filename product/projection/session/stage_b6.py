import pathlib, shutil
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
ev = base/"evidence"; dl = base/"product"/"delivery"; wprod = ws/"product"
for name in ("CR-TRUST-ROOT-B6.md", "ACTION-REQUIRED-trust-root-b6.md", "REMAINING-COVERAGE.md"):
    shutil.copy2(ws/name, ev/name)
    shutil.copy2(ws/name, dl/name)
shutil.copy2(ws/"CANDIDATE-150-CALIBRATION.json", ev/"CANDIDATE-150-CALIBRATION.json")
for name in ("ACCEPTANCE-REPORT.md","CLOSURE-REPORT.md","KNOWN-LIMITATIONS.md","CR-TRUST-ROOT-B6.md","ACTION-REQUIRED-trust-root-b6.md","REMAINING-COVERAGE.md"):
    shutil.copy2(dl/name, wprod/"delivery"/name)
resume = base/"RESUME.md"
resume.write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 正式受保護 verdict | run **47834842228**：PASS，86 案，88/88 checks，candidate `dff28599` |
| trust-root | `e15c284`（86 案）；ruleset `28907936` active |
| 候選（未升格） | `tr-product-subject-b5` @ `cb52d44`（**150 案**）；產品 `session-2026-12-07-flat-v8` |
| 本機校準 | 150/150 PASS ×4、observed 0 差異、受保護入口模擬 PASS、pytest 59 passed |
| 正式／候選覆蓋 | **86/291 正式**、**150/291 候選**；剩餘 **141**（清冊 `delivery/REMAINING-COVERAGE.md`） |
| 產品修補 | consume 拒空 exact set；raw 依 run_id 保存不覆寫 |
| 下一步（唯一安全） | 隔離管理面依 `delivery/ACTION-REQUIRED-trust-root-b6.md` 升格 → dispatch v8 → 讀回 manifest |
| 之後 | 治理閘門證據核對、D10 決策、B7 收件、CLOSED 判定 |

證據：evidence\\QUALIFICATION-B5-FORMAL-86.json、evidence\\CANDIDATE-150-CALIBRATION.json、evidence\\qualification-b5\\
""", encoding="utf-8")
print("copied; resume", resume.stat().st_size)
