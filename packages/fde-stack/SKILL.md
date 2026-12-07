---
name: pa-ases-fde
description: PA-ASES 私人自主建置與驗收堆疊（Work/Codex 端）。含 fde-execute、fde-assure、fde-deliver 三技能，負責 DAG 施工、獨立驗收與私人交付。當使用者要在本機自主施工、驗收或交付時使用。
---

# PA-ASES Autonomous Builder / FDE STACK

三技能：
- `fde-execute`：選 READY 切片、實作、真跑、checkpoint。
- `fde-assure`：readiness 與 exact-set 重判，拒絕缺案/skip/tamper/stale。
- `fde-deliver`：私人安裝、繁中入口、讀回、回復。

共用同一版 Portable Core（`core/manifest.json`）。
單一 Writer；不得自簽正式 verdict；正式資格只在 trust-root protected qualification。
