# 驗收報告（B3 薄鏈 · 本機）

## 1. 聲明等級

| 等級 | 狀態 | 依據 |
|---|---|---|
| DESIGNED | 成立 | AMBP `2026.12.05-local.4` spec `7e6478…bf15c` |
| IMPLEMENTED | 成立 | product repo commit（見 `evidence/B3-EVIDENCE.json` `product_head`） |
| EXECUTED | 成立 | 本機 real run，raw 在 `evidence/b3-thin-run/assurance/raw/` |
| VERIFIED | 部分 | 本機獨立重判 ACCEPTED；**非**受保護正式 verdict |
| QUALIFIED | **HOLD** | trust-root qualification 尚無產品 subject 接縫（見 `CR-product-qualification-seam.md`） |
| DELIVERED | 部分 | 本機私人安裝＋讀回；Chat/Work 私裝待 Owner |

## 2. 本次 exact set（9 案，未增減）

`SRC06:T-E2E`, `SRC06:T-NEG`, `SRC06:T-RAW`, `SRC04:P0-01`, `SRC04:P0-04`,
`SRC04:P0-24`, `SRC04:P0-31`, `SRC04:P0-32`, `SRC04:P0-48`

| 案例 | 觀測 | 結果 |
|---|---|---|
| SRC06:T-E2E | bundle digest 一致、DAG 全 APPLIED、stage 安裝讀回全 true | PASS |
| SRC06:T-NEG | 植入缺陷讀回被截斷 → RED；同 Oracle 修補 → GREEN | PASS |
| SRC06:T-RAW | raw `exit=2` 但 summary 偽造 PASS → 消費者 REJECTED | PASS |
| SRC04:P0-01 | 內容、檔名、ID 皆讀回 | PASS |
| SRC04:P0-04 | 重讀 bytes SHA256 與原始相同 | PASS |
| SRC04:P0-24 | 關庫重開後文件存在 | PASS |
| SRC04:P0-31 | 真 HTTP UI：首頁／上傳／明細可操作 | PASS（真本機 socket） |
| SRC04:P0-32 | 無效 UTF-8 顯示繁中錯誤、有效檔顯示成功 | PASS |
| SRC04:P0-48 | stop_after=1 後續行，A 只執行 1 次、B 接續 | PASS |

## 3. 受保護驗收缺口（阻斷正式資格）

`trust-root` 的 `qualification.yml` 目前只在受保護 ref 內執行 trusted
synthetic/structural runner；candidate 僅被視為資料。它**不會執行產品程式碼**，
因此不能產生本產品的行為 verdict。若逕用它宣告 B3 PASS，即屬控制包禁止的
「借 synthetic PASS」。因此在建立產品 subject 接縫（需 Owner 核准的 CR）之前，
本產品維持 `PRODUCT_HOLD`。

## 4. 重跑指令

```powershell
$env:PYTHONPATH="<product>\src"
python -m pytest tests -q
python -m pa_ases chain --root <evidence>\b3-thin-run --sources <product>\sources.json
python -m pa_ases assure-consume --receipt <evidence>\b3-thin-run\assurance\latest.json `
  --exact "SRC06:T-E2E,SRC06:T-NEG,SRC06:T-RAW,SRC04:P0-01,SRC04:P0-04,SRC04:P0-24,SRC04:P0-31,SRC04:P0-32,SRC04:P0-48" `
  --subject <evidence>\b3-thin-run\bundle --oracle <evidence>\b3-thin-run\assurance\oracle.json
```
