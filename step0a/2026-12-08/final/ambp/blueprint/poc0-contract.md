# PoC0 文件庫施工設計｜REQ-026 · S06

本檔是契約的實作綁定，不是第二行為規格。唯一外部行為見 [OpenSpec REQ-026](../openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md#requirement-req-026-合成文件管理器)。B2 鎖公開合成 input/expected 與獨立 holdout，B3/B4 測真產品；本檔不代表已凍結或已執行。

## 入口與狀態擁有者

單一私人本機程序、同產品 repo：優先沿 PACK04 候選的 Python + FastAPI + SQLite + Jinja2；缺依賴時先 B2 按版本、license、實際可用性採等價方案，不加網路動作。私有 UI 和 API 共用同一 service；不得由瀏覽器直接寫儲存。每個 `store_id` 一個 DB，文件、名稱、正文、關聯、異動版本同庫同 transaction。例行 UI 只看 Active；稽核／復原以受授權備份讀取 Deleted，沒有產品 UI 任意復活路徑。

| 操作（設計介面） | 寫入／讀回 | 出錯或不變處理 |
|---|---|---|
| `POST /v1/documents`：單一檔案 bytes、顯示檔名、source_ref；可選 category_id | 授權或 path 檢查在讀來源前。UTF-8 strict，不修改 bytes；RFC 風格的 media type 只描述 API，不執行正文。檔名是純顯示 basename，不傳給 shell；不接受絕對路徑、分隔符、保留或控制字元。單檔限額工程默認 1,048,576 bytes（同 scope 可於 B2 事前依法調整，不得因 FAIL 改）。Hash + 原始 bytes 比對；同 bytes 回既有 ID/revision，原 metadata 不動。若 tombstone，回 `DUPLICATE_DELETED` 帶既有 ID、零寫。Hash 相同但 bytes 不同不做去重。 | 按 authority/path、大小、解碼、空或全白、引用完整性次序回 `DENIED/PATH_DENIED`、`TOO_LARGE`、`INVALID_UTF8`、`EMPTY_DOCUMENT`、`INVALID_REFERENCE`。先驗全輸入再起交易；IO/DB 明確 rollback 才報 `STORAGE_FAILED`；commit 真相不明回 `EFFECT_UNKNOWN`，不盲重試。 |
| `GET /v1/documents?query&category_id&tag_id`、`GET /v1/documents/{id}` | 以 ID 穩定排序；只讀 Active，關鍵字使用 NFC/casefold 的字面包含，在 title/body 匹配，不解釋為 SQL/regex；query 空白等同不設關鍵字，無匹配回空列表。各合法篩選取交集。詳細顯示原文（HTML escape）。 | 不因不存在 ID 建資料；tombstone 與不存在統一正常查詢 `NOT_FOUND`。 |
| `POST /v1/categories`、`POST /v1/tags`、`PATCH /v1/documents/{id}`、`PUT/DELETE /v1/documents/{id}/tags/{tag}`、`DELETE /v1/documents/{id}` | 支持純文字標籤／分類名稱，以 NFC trim 後判重；以穩定 ID 綁關聯，標籤關聯 key `(doc_id, tag_id)` 唯一。標題非空；文件 revision 只隨實質變更遞增，既有 tag 重加／不存在關聯移除不變。使用 expected revision 防掉寫，soft-delete 原子記 tombstone；禁止一般業務更新 Deleted。 | 錯誤 `NOT_FOUND/INVALID_REFERENCE/VERSION_CONFLICT/STATE_DENIED`，所有不合規操作排除於 commit；失敗前後核本件、他件與關聯皆未變。 |
| `GET /v1/documents/{id}/export` | 版本 `poc0-export/v1`，UTF-8 JSON（無 BOM）：`schema_version,doc_id,file_name,title,source_ref,category,tags,content,content_sha256,revision`；category 為 null 或 `{id,label}`；tags 依 ID 排序，同格式元素。content 嚴格解碼後再編 UTF-8 的 bytes 可重建原 bytes；hash 按原 bytes。下載走私有本機路徑。 | 不匯出 Deleted/不存在文件，不依檔名覆寫任意路徑；UI 必須驗實際下載 bytes，而非按鈕或截圖。 |
| 支援程序 `backup`、`restore-to-new`、`switch-after-verify` | 是同 repo 受控命令而非額外服務。快照只含 committed 狀態；manifest `schema_version,store_id,store_revision,db_sha256,byte_count`；為固定 scope 讀回 Active/Tombstone 計數、文件 ID/bytes/hash/metadata、分類 tag、FK 與 revision。只在獨立新 DB 比對完畢再原子切換指標，保 LKG/原快照。 | 雜湊/版本/FK/資料不符拒切，LKG 依相同讀回可退。任一步無可信觀測留 UNKNOWN 並讀新/舊指標，不覆寫原 DB。 |

Effect identity 用 租戶或庫的 scope + 認可 principal + operation + idempotency key；權威 DB 同 transaction 寫 request hash 與 committed readback，subject 不同拒 `IDEMPOTENCY_CONFLICT`。寫前故障可證 `NOT_APPLIED` 才在合法餘額下以原 key 續；已 commit 報 `APPLIED` 並只讀回；未知停止該效果。日誌只留 reason code、匿名 run/candidate、時間和必要關聯，禁止記正文／合成敏感 marker／憑證。UI 將錯誤翻成繁中、不顯示 stack trace；API error `{code,message_zh,request_ref}` 無私密 payload。

## 施工與 Oracle 定位

B3：從真 Chat → 真 Builder → 實際匯入及 re-open；隔離固定缺陷只用 B2 已證同題 Oracle；最薄成功不能把全 50 標完。B4 沿同 DB/API/UI 擴滿 P0-01–50。候選程式命令不在本檔預造；B2 由 pin 的 runner 生成並鎖同 `case_id` 的 `fixture_ref` 與入口，B3 起實際核對 raw。實際輸入、正反控制、expected 與回復見 [逐案例正文](execution-cases.md)。
