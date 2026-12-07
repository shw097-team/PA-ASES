import pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
old = "67a5b516c35ed0ab6a70d8c8d9ca1d1ad31384fa"
new = "ea7f9a9dec776bdfdcd20c8655ef00cd2d4609b6"
for name in ("CR-TRUST-ROOT-B6.md", "ACTION-REQUIRED-trust-root-b6.md"):
    p = ws/name
    t = p.read_text(encoding="utf-8").replace(old, new)
    p.write_text(t, encoding="utf-8")
cr = (ws/"CR-TRUST-ROOT-B6.md").read_text(encoding="utf-8")
cr = cr.replace("150 案 + 產品修補", "185 案 + 產品修補")
cr = cr.replace("（86 案，run 47834842228 PASS）", "（86 案，run 47834842228 PASS）")
cr = cr.replace("`PRODUCT_THIN` 由 86 擴至 150", "`PRODUCT_THIN` 由 86 擴至 185")
cr = cr.replace("Harness：**4 次全量 150/150 PASS**", "Harness：**2 次全量 185/185 PASS**")
cr = cr.replace("升格後正式覆蓋 **150 / 291**", "升格後正式覆蓋 **185 / 291**")
cr = cr.replace("其餘 **141** 案維持 NOT_EXECUTED", "其餘 **106** 案維持 NOT_EXECUTED")
cr = cr.replace("產品側（候選 commit 內）：", "產品側（候選 commit 內）：")
cr = cr.replace("2. `assure.run_exact_set` 將 raw 寫入 `raw/<run_id>/`，後續 run 不得覆寫先前（含失敗）raw。",
                "2. `assure.run_exact_set` 將 raw 寫入 `raw/<run_id>/`，後續 run 不得覆寫先前（含失敗）raw。\n3. `deliver` 的目錄切換加入有界重試，降低 Windows 檔案鎖造成的暫時 rollback 失敗。")
cr = cr.replace("7. 若任何一步失敗", "7. 若任何一步失敗")
cr = cr.replace("product_subject.checks 共 **152**（identity+trusted_harness+150）", "product_subject.checks 共 **187**（identity+trusted_harness+185）")
cr = cr.replace("session-2026-12-07-flat-v10", "session-2026-12-07-flat-v11")
(ws/"CR-TRUST-ROOT-B6.md").write_text(cr, encoding="utf-8")
act = (ws/"ACTION-REQUIRED-trust-root-b6.md").read_text(encoding="utf-8")
act = act.replace("product_subject.checks 共 **152**（identity+trusted_harness+150）", "product_subject.checks 共 **187**（identity+trusted_harness+185）")
act = act.replace("session-2026-12-07-flat-v10", "session-2026-12-07-flat-v11")
(ws/"ACTION-REQUIRED-trust-root-b6.md").write_text(act, encoding="utf-8")
print("cr/action updated")
