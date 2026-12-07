---
name: fde-deliver
description: 對已取得可信資格且 digest 相同的 subject 做私人發行、本機安裝、繁中入口、讀回與回復（LKG）。當使用者要安裝、交付、回復或檢查版本時使用。
---

# fde-deliver（Delivery 端）

## 前置
- 同 digest 的 scoped qualification（或明確標示 `TEST_ENV_ONLY` 的本地證據）。
- 安裝權限、宿主 lock、上一版 LKG 與備份位置。

## 命令
```text
python -m pa_ases deliver build    --root <product> --out <dist>
python -m pa_ases deliver install  --dist <dist> --dest <private_dir>
python -m pa_ases deliver rollback --dest <private_dir>
```

## 讀回
安裝後必須逐檔重算 digest、記版本與 `dist_digest`、寫 `install-receipt.json`；
再以真入口啟動一次（PoC0 `serve`＋中文 UI），讀回狀態。失敗即回 LKG。

## 拒絕
- digest 不同、無資格、無安裝權限、回復失敗 → `HOLD`，不得用舊收據沿用。
- 不得把未驗 scope 寫成完整交付；不得在交付包放入憑證。
