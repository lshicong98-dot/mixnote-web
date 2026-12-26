# 🍹 `data/` —— 经典配方数据与配图专属目录（@数据与音视频专员）

- **最高规范**：动工前请让 AI 必读 [`../CLAUDE.md`](../CLAUDE.md) 与 [`../docs/PRD.md`](../docs/PRD.md)（第 5 章）。
- **权限边界**：本分支**只允许修改 `data/` 目录内的文件**，严禁触碰其他目录。

## 本目录交付清单（Day 3 前完成）
1. [`./classic_recipes.json`](./classic_recipes.json)：扩充至 **30 款** 酒吧高频经典鸡尾酒（目前内置 `C01`、`C02` 两条标准样板）。
   - **7 个固定键名严禁改动**：`id`, `name_zh`, `name_en`, `base`, `ingredients`, `step`, `image`。
   - **液体单位 100% 换算为 `"ml"`**（`1 oz = 30 ml`，严禁出现 `oz`、`盎司`、`cl`、`份`）。
   - **`base` 只能取 8 个值之一**：`金酒`、`朗姆酒`、`威士忌`、`伏特加`、`龙舌兰`、`白兰地`、`利口酒`、`无酒精`。
   - **`step` 控制在 35 字以内**（只写 `杯型｜用冰＋核心动作`）。
2. [`./images/`](./images/)：按 UI 拍板的主底色放入 `01.png` ～ `30.png`（统一 1:1 正方形、同画风、无水印，文件名与 JSON 中 `image` 一一对应）。
3. [`./WORKLOG.md`](./WORKLOG.md)：每次让 AI 生成或修改完数据，必须在 `WORKLOG.md` 顶部登记一行记录，并在仓库根目录跑通 `python3 scripts/verify.py --strict`。
