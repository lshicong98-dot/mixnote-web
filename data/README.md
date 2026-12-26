# 🍹 `data/` —— 经典配方数据与配图目录

- **交货方式（推荐）**：剪辑 / 数据专员直接在飞书 [《对内 PRD》v1.1 第 `5.4` 节](https://my.feishu.cn/wiki/XCWRwOfrii4FG4kvXRucc1iOnS4) 填写配方表与粘贴配图网盘/云盘链接，**无需折腾 Git**；收齐后由研发 / AI 统一同步到本目录。
- **当前状态**：`classic_recipes.json` 目前内置 `C01`（莫吉托）、`C02`（尼格罗尼）**2 款打样示例**，`images/` 尚空。

## 最终数据标准（供同步入库前核对）
1. [`./classic_recipes.json`](./classic_recipes.json)：满 **30 款** 经典鸡尾酒，严格保留 7 个键名：`id`, `name_zh`, `name_en`, `base`, `ingredients`, `step`, `image`。
   - **液体单位 100% 为 `"ml"`**（`1 oz = 30 ml`，严禁出现 `oz`、`盎司`、`cl`、`份`）。
   - **`base` 8 选 1**：`金酒`、`朗姆酒`、`威士忌`、`伏特加`、`龙舌兰`、`白兰地`、`利口酒`、`无酒精`。
   - **`step` ≤ 35 字**（只写 `杯型｜用冰＋核心手法`）。
2. `./images/`：按 UI 拍板的底色放入 `01.png` ～ `30.png`（1:1 正方形、同画风、无水印，禁用外网图片 URL）。
3. 齐备后在仓库根目录运行 `python3 scripts/verify.py --strict` 校验通过。
