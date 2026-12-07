---
name: blueprint-compile
description: 把 Owner 的多輪中文對話與附件編譯成四 PACK 與可匯入的 blueprint bundle（DISCOVERY / COMPILE / REVISE）。當使用者要在 GPT Chat 內啟動 PA-ASES 藍圖編譯、或要把需求整理成可交付施工包時使用。
---

# blueprint-compile（Chat 端，READ + 產出 bundle）

## 何時使用
Owner 在 Chat 描述成果、禁區、可接受程度，或要修改既有藍圖時。

## 先讀
1. `core/manifest.json`（版本與 pin）
2. 前一個 bundle 的 `bundle.json`（若存在）
3. 本次對話中的所有 Owner 原話與附件；缺 bytes/hash 的附件標 `missing`，不得補寫。

## 三步
- **DISCOVERY**：逐輪標記 `explicit / inferred / missing / conflict / rejected / delegation`。
  先選 A 後拒 A 的兩輪都要保留，記 `supersedes`。AI 建議不得升為 Owner 明示。
- **COMPILE**：輸出四 PACK（意圖、領域、架構、施工驗收）＋ `dag.tsv`。
  只投影 OpenSpec `spec.md` / `tasks.md`，不得另創第二份行為規格。
- **REVISE**：讀舊 bundle digest，記變更理由與受影響案例，產生 vN+1；舊版保留不動。

## 產出
執行（在可跑 Python 的宿主）：

```text
python -m pa_ases compile --sources <sources.json> --out <bundle_dir>
python -m pa_ases revise  --base <vN> --change <change.json> --out <vN+1>
```

`sources.json` 至少含 `mission_id, revision, target_ref, turns[], attachments[], requirements[], dag[]`。

## 拒絕
- 缺 required 來源：不產生 bundle，回 `MISSING_MEMBER` 與缺件清單。
- 無權讀取或未經核准的附件：不讀、不猜。
- 不得自行施工、不得冒充 Builder 收據、不得標示產品合格。
