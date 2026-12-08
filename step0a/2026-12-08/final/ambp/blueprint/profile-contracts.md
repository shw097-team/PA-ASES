# 領域切片：資料、操作與回復
設計解釋；正式行為見 [原生目標](../openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md)。

| 邊界 | 接收 → 產出 | 失敗時怎麼分辨及恢復 |
|---|---|---|
| Quant 資料/研究 | 帶 dataset_version、event_time、available_at 的行情與當時市場宇宙 → 固定 hypothesis/seed/split 的研究結果 | 未來才可得的報價即使 event_time 較早也須隔離；holdout 污染後不能用同一結果選策略 |
| Quant 風控/執行 | 模擬 signal → 獨立 deterministic PEP 決定限額、資格及 kill switch → 以 key 送 paper order | timeout 不等沒成交；先查訂單/成交再下結果。kill 阻新單，不把已成交改成撤銷 |
| Quant 帳務 | 部分成交、亂序成交、費用與幣別 → 數量、現金與手續費對帳 | 策略不得直寫持倉；差額不明先停。Q0–Q6 是不同資格，合成 PoC 不主張 shadow/live 或獲利 |
| Semantic identity/ontology | 來源版本、entity_id/alias、型別及關係 → 可按 valid_time/recorded_time 查的聲明 | 同名不同人不得合併；同一物件多別名不可平白拆分。衝突保留來源及版本，不升格為事實 |
| Semantic action | principal、scope、schema_version、expected_state_version、key → policy 決定、receipt、observed postcondition | 拒絕過期及版本衝突；只有提案沒有實際效果不得宣稱成功；UNKNOWN 先查，再決定重送 |
| Operational / migration | 已驗版本、備份、事件及回復點 → 在新隔離實例重播並比對 | 不覆寫 last-known-good；新 ontology 不相容時保持舊查詢語義或走合法破壞變更，重驗影響 cases |

Semantic 的五個平面是 Owner 互動、認知、語意世界、行動與政策、耐久執行；外部 Environment 是邊界，不是第六個業務資料庫。圖譜/RDF 路線不能互寫兩套 ontology；產品 action 與工程 agent 工具屬不同 principal。General 先以本機一個小型工具確認 Lite；有跨元件及外部效果時升級 Standard/Assured，而非按行數切分。

## 領域 producer → consumer 與失敗分流

| 介面（v1 切片欄位；非跨域共享 store） | 來源、消費與裁決 |
|---|---|
| Quant `TapeVersion{digest,calendar,tz,as_of,seed,events}`，事件需 `source,event_time,available_at,instrument_id`；`RiskDecision{key,risk_version,decision_time,limit_ref,allow,expires}` | 資料/研究只讀 as-of tape；risk service 先查時間、合格範圍、限額和 stop 再交 simulator/paper adapter。重跑比較使用同版本時區、split、seed／成本，未知或過期拒新暴險。 |
| Quant `OrderEvent{adapter_order_id,key,event_id,state,observed_at}` / `Fill{fill_id,order_id,qty,price,fee,currency,oracle_ref}` | 模擬／paper 權威 feed → append-only ledger，以 fill_id 唯一入帳。撤單請求與權威取消分開；可有撤單前後的競態成交。按原 order/key 查存在或明確不存在，差額/UNKNOWN 時先停，完成對帳再解除。paper Q3 必須 in-mode adapter/account 實證，禁止從合成推定。 |
| Semantic `Fact{entity_id,ontology_version,kind,source,valid_time,event_time,recorded_time,value,rule_version?,input_refs?}` | 知識 store 僅從確證事件寫 `OBSERVED`；派生有規則版與來源、假說與意圖各自獨立，未知不是 false。alias 對候選集合，確定唯一才解；時間欄不可互換。 |
| Semantic `ActionProposal{principal,key,scope,expected_state_version,capability,params}` → `PolicyDecision{allow,policy_version,reason}` → `Receipt{authenticated_identity,key,source_ref}` | Adapter 先驗 scope/ontology/expected_state/authority，同 key 不重做；驗真 receipt 且有權威 postcondition 才追加 observed event。缺其中之一則 UNKNOWN/reconcile；回放及 migration 比對舊 as-of 與 export/digest，失敗保 LKG。 |

切片覆核：Quant `SRC06:T-Q-TIME` → Q01/02 另查時區與改版；`T-Q-SCI` → Q03–05 另查固定 baseline 與試驗次數；`T-Q-RECON` → Q04/09/11；`T-Q-PAPER` → SRC05:AC-Q09，合成/paper 不混。Semantic `T-S-FACT` → S02/04 分驗非合併及 provenance，`T-S-TIME` → S03/11 三議題及舊版 replay，`T-S-POLICY/RECEIPT` → S05–10 分驗拒絕零效、真 readback、遺失 receipt、同 key，`T-S-INJECT` → S12 只以無害合成 canary 驗拒越權；`T-CROSS` → REQ-027 單向版本化匿名摘要、拒 ledger/position 寫入與 secret。等價操作共享，但獨立來源 ID 和子義不合消；未觀測即 NOT_EXECUTED。兩域先各自施工與資格，不以互通阻塞獨立 PoC。

## 合成／獲准運行域的 A6 退出契約

- **`RuntimeEvidence`**：各域 operation runtime→事故/合規 consumer，記 `{domain,subject_digest,policy_revision,run,attempt,correlation_id,event_or_error,resource,observed_at,redacted_raw_ref}`；log 刪敏只在核准儲存、依實際授權期限保存，不外送 token／私料。UNKNOWN 或外部效果不確定先 reconcile。
- **`DriftSignal`**：用 last-known-good 的 pinned data/model/strategy/ontology/provider/policy/env 比實際版本，+ affected cases；資料或策略漂移只提變更，不自行作用到部署、交易或 Ontology。依實際影響限域 stop、修後重驗。
- **`BackupManifest`**：保護方記核准位置、加密／最小存取政策引用、schema／version、checksums、checkpoint、restore runbook。復原在乾淨隔離實例重讀 digest、狀態與 scope；未核定 RPO/RTO 不宣稱達成。備份錯件/權限不明則不覆蓋 LKG。
- **`DeploymentDecision`**：事故先止、隔離修、重現及資格；有權 Receiver 核 approved same digest、版本/policy、migration dry-run、受控可回復備份和事前 health checks。只改安全 staging，health 全部同件讀回才承接；缺證或失敗停止新增效果，按上一 verified LKG 恢復並保 raw。交易、設備或其它真外部效果不由軟體 rollback 假裝撤銷。
**L0–L8 語意層（設計映射，非九服務）：** L0 compute/OS 依賴；L1 durable storage；L2 identity/ontology/alias；L3 event/state/valid-recorded time；L4 reasoning/context（只讀、不提權）；L5 trust/policy 與 PEP；L6 capability/action 與受控外部效果；L7 agent runtime/session/checkpoint；L8 Owner 自然語言互動與繁中輸出。五平面只覆蓋 L1–L8 的產品責任；L0 仍由實際 OS/Host 提供，不能以同名層改 OS 邊界或增加微服務。
