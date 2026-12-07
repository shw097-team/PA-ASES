import json, pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
cal = json.loads((ws/"CANDIDATE-150-CALIBRATION.json").read_text(encoding="utf-8"))
cal["candidate_product"]["branch"] = "session-2026-12-07-flat-v10"
cal["candidate_product"]["commit"] = "c2e8d41ea8bc0b9cafe4f4979cc1209e98a9e6b9"
cal["flat_candidate_simulation"]["target"] = "c2e8d41ea8bc0b9cafe4f4979cc1209e98a9e6b9 (session-2026-12-07-flat-v10)"
(ws/"CANDIDATE-150-CALIBRATION.json").write_text(json.dumps(cal, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
(base/"evidence"/"CANDIDATE-150-CALIBRATION.json").write_text(
    json.dumps(cal, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
(base/"RESUME.md").write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 正式受保護 verdict | run **47834842228**：PASS，86 案，88/88 checks，candidate `dff28599` |
| trust-root | `e15c284`（86 案）；ruleset `28907936` active |
| 候選 trust-root（待升格） | `tr-product-subject-b5` @ `67a5b51`（**150 案**） |
| 候選產品 | `session-2026-12-07-flat-v10` @ `c2e8d41`（含產品修補與 B6 交付文件） |
| 本機校準 | v10 樹 pre-flight：150/150 PASS×2、observed 0 差異、受保護入口 PASS |
| 正式／候選覆蓋 | **86/291 正式**、**150/291 候選**；剩餘 **141**（`delivery/REMAINING-COVERAGE.md`） |
| 產品修補 | consume 拒空 exact set；raw 依 run_id 保存不覆寫 |
| 唯一安全續行 | 隔離管理面依 `delivery/ACTION-REQUIRED-trust-root-b6.md`：e15c284→67a5b51 升格 → dispatch `c2e8d41` → 讀回 manifest |
| 之後 | 治理閘門證據核對、D10 決策、B7 收件、CLOSED 判定 |

證據：evidence\\QUALIFICATION-B5-FORMAL-86.json、evidence\\CANDIDATE-150-CALIBRATION.json、evidence\\qualification-b5\\、evidence\\CR-TRUST-ROOT-B6.md
""", encoding="utf-8")
print("resume/cal updated")
