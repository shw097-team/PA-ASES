# 本輪 Codex Local 讀回與既有工具鏈

**local.4 差量**：[OpenSpec 2.0.0 `spec-driven` 實跑](../evidence/codex-local-native-readback.json) 同候選 spec/design/tasks 三個 digest 綁定：strict validate、show、status、current、changes。Git/Python/Node 舊輸出只列歷史能力；不重採安裝或 Seed fixture 識別。目標讀回為候選檔案封裝，不宣稱 git commit。CLI 在當次程序使用 `OPENSPEC_TELEMETRY=0`、`DO_NOT_TRACK=1`；不是改全域設定。

原生 Goal 回報 `usageLimited`，本回合仍原生允許受控並行唯讀與指定兩路徑寫候選；使用原本唯一持久 plan。和前輪逐次 permission 有別，本輪平台授權 `scope=turn`（見 [grant](../governance/grant.json)）。這是受控 local.4 候選寫讀證據，不是 S07/產品併行、PB write-deny 負測，或足以授 PB4/B1 的真宿主測量。

**B1 限域查核**：既有 `_seed_setup/INSTALL-LOCK.json` 真 SHA-256 等於 [local-lock](local-lock.json) 的 Seed 摘要，Seed 報告原工作根不是此根，Work 舊 fixture 不可借給此候選。實際可確認的是這個 Codex Local 的 OpenSpec 功能、候選與工作區許可；Chat/Work/Cloud 目標未作逐面私裝、真 trigger 和回復。[受保護 runner 清冊](../acceptance/checkrun-contract.tsv) 的正式 `qualify-record` 未綁、`pa-ase/qualified` 為 MISSING；在本輪可驗配置未找到可信完整 PB/B2 信任根，並非斷言 Owner 外部資產不存在。無許可不探索外部帳號、不執行 PB 否證、不進 B2。
下方舊指引、`native-readback.json` 與 `verify-patch.py` 是 **local.2 歷史證據**。`verify-patch.py` 鎖舊 290 集合及舊 subject，只可在原 local.2 讀回驗證，不得在 local.3／local.4 當驗收工具。新版的正文／內容／封包檢查另見 [本輪證據索引](../evidence/REPAIR-REVIEW.md)。

下表為 local.1 證據；local.2 只重驗改動目標的 [原生 CLI 讀回](../evidence/native-readback.json)，不重裝也不冒稱目標宿主能力。
| 工具 | 同根實測／用途 | 不能據此主張 |
|---|---|---|
| OpenSpec 2.0.0 | `spec-driven`；init --tools none、新建變更、instructions；strict validate、show JSON、status | status 的 done 是作者工件齊備，非已施工 |
| Git 2.53.0.windows.1 | 對新 delta 執行只讀 hash-object；Git blob f5a88c874ddd5caec54266d79283dbcf2aaae919。包以 SHA-256 manifest 版本化，無 git init/commit | 非已提交、非外部可信簽章 |
| Runner | 本機 Python 3.11.9、Node v24.19.0，PowerShell 執行。Python 標準庫抽取、解析及檢查；未安裝套件 | 未建立正式 verifier |
| Matt 精選 | Seed 鎖 4536c43243015826ff5a107fa6379f3f2419ae6c；本會話可見 domain-modeling，參照術語、例外及架構取捨。未另外執行 to-tickets/grilling 或宣稱有新的掛載試驗 | 不把 Skill 文件讀取當成產品 trigger |
| Superpowers | Seed 鎖 22f0b463e7a5e579904dd6211a520321035526f7，7.0.2；本會話可見除錯與完成前驗證；REQ-024 缺反向案例以原失敗與增量讀回查證 | 不啟動產品 TDD、全域 hook 或第二外圈 |

Seed 原報告（私有工作根相對位置 `_seed_setup/SEED-RESULT.md`，未複製到 ZIP）、安裝鎖（私有工作根相對位置 `_seed_setup/INSTALL-LOCK.json`，未複製到 ZIP）、舊 Work 探針（私有工作根相對位置 `_seed_setup/smoke/work-probe.txt`，未複製到 ZIP） 沿用安裝來源與舊測試背景；不是新根權限。原生實際輸出：建立（私有工作根相對位置 `_ambp_work/writer-change.log`，未複製到 ZIP）、驗證（私有工作根相對位置 `_ambp_work/validate.log`，未複製到 ZIP）、讀回（私有工作根相對位置 `_ambp_work/readback.json`，未複製到 ZIP）、schema 狀態（私有工作根相對位置 `_ambp_work/artifact-status.json`，未複製到 ZIP）。本次 CLI 關閉遙測、停用互動，不註冊 IDE 插件。無新私有資料外送、安裝、發布、費用或交易操作。
