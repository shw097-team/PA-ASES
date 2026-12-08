# PACK01 · 原意、成果與非目標（bmk-local-cli）

## 原意 ledger（逐輪，不升格推論）
- `T1` [explicit] 我要一個本機 CLI 書籤工具 bmk，只使用 Python 標準函式庫，資料存 SQLite。
- `T2` [explicit] A1：bmk add <url> <title> 新增一筆書籤並回傳 id；重複 URL 需回傳既有 id，不新增第二筆。
- `T3` [explicit] A2：bmk list 依建立時間列出所有書籤（id、title、url）。
- `T4` [explicit] A3：bmk export --json 輸出單一 JSON 陣列到 stdout；空資料庫輸出 []。
- `T5` [explicit] 非目標：網路同步、瀏覽器擴充、多使用者。
- `T6` [explicit] 產出四個 PACK、bundle.json（含四個 PACK 的 sha256 與 content_digest）；不得引用本機絕對路徑、不得捏造未執行的測試結果。

## 非目標

- network synchronization
- browser extension
- multi-user support
