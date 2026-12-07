import json, pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
cal = json.loads((ws/"CANDIDATE-195-CALIBRATION.json").read_text(encoding="utf-8"))
cal["candidate_trust_root"] = {"branch":"tr-product-subject-b5","commit":"e0f3cdcaff814e4a7ba49ed373badaa42f7305fc","exact_set":195}
cal["candidate_product"] = {"branch":"session-2026-12-07-flat-v16","commit":"2128bed29531cb6a0a76ade2f60094d14c70267a"}
cal["promotion_seam"]["dry_run_target"] = "e0f3cdcaff814e4a7ba49ed373badaa42f7305fc"
cal["promotion_seam"]["workflow_template"] = "qualification/promotion/promotion.workflow.yml (copy to .github/workflows/promotion.yml once)"
(ws/"CANDIDATE-195-CALIBRATION.json").write_text(json.dumps(cal,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
(base/"evidence"/"CANDIDATE-195-CALIBRATION.json").write_text(json.dumps(cal,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
for n in ("REMAINING-ADJUDICATION.json","REMAINING-ADJUDICATION.md"):
    src = ws/n
    if src.is_file():
        (base/"evidence"/n).write_bytes(src.read_bytes())
        (base/"product"/"delivery"/n).write_bytes(src.read_bytes())
        (ws/"product"/"delivery"/n).write_bytes(src.read_bytes())
(base/"RESUME.md").write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 正式受保護 verdict | run **47834842228**：PASS，86 案，88/88 |
| trust-root | `e15c284`（86 案）；ruleset active |
| 候選 trust-root | `tr-product-subject-b5` @ `e0f3cdc`（**195 案**＋promotion seam） |
| 候選產品 | `session-2026-12-07-flat-v16` @ `2128bed` |
| 本機校準 | 195/195 PASS（多次）、AC08 穩定化、observed 0 差異、v16 受保護入口 pre-flight PASS |
| 覆蓋 | **86/291 正式**、**195/291 候選**；剩餘 **96** 已逐案裁定（`REMAINING-ADJUDICATION.json`） |
| 升格 | `b2/promotion/promote.py`＋workflow 模板；dry-run OK、5 類負測全拒 |
| 一次性 Owner 操作 | 複製 workflow、建立 environment `promotion` 與 `PAASES_ADMIN_TOKEN`、dispatch 一次 |
| 之後 | 首次 bootstrap 升格 → 正式 qualification → 96 案證據裁決 → B7/JQ/D 收件 |

剩餘裁定分布：EVIDENCE_AVAILABLE 31、PARTIAL_EVIDENCE 29、HUMAN_REQUIRED 18、HOST_REQUIRED 6、EXECUTED_ELSEWHERE 5、UNRESOLVED 3、AGGREGATE_PENDING 2、EXCLUDED_SCOPE 2。
""", encoding="utf-8")
print("finalized")
