# 🍸 MixNote 调酒手记（桌面 Web 端 MVP）—— 研发总装仓与契约基准

> **仓库定位**：
> - **飞书 1 篇 [《对内 PRD》v1.1](https://my.feishu.cn/wiki/XCWRwOfrii4FG4kvXRucc1iOnS4) 是全组 5 人干活和交货的唯一主战场**（UI、剪辑、AI 训练师直接在飞书对应章节填空/贴链接，**无需折腾 Git**）。
> - **本 GitHub 仓库是研发主导的「代码总装车间 + JSON 字段契约基准」**——当前仓库内是**规范文档 + 契约模板 + 极少量打样示例**（2 款示例酒、6 句示例测试题、初版 Prompt）；`ui-ref/` 与 `web/` 尚待按 4 步协作节奏装入成品。

---

## 🔗 一、 飞书在线文档 & 仓库快速导航

### 🌐 飞书「小组知识库」（精简为 1 对内 + 1 对外）
- 📘 **【对内 · 全组交货主战场】《对内 PRD》调酒手记（MixNote Web 端）v1.1**（含 5 人交付填空位 & 自动目录导航）：
  https://my.feishu.cn/wiki/XCWRwOfrii4FG4kvXRucc1iOnS4
- 🎤 **【对外 · 下周五路演讲解文档】MixNote 调酒手记产品架构与多模型实证报告**：
  https://my.feishu.cn/wiki/JeVWwiF15i8WAFkGUVlcvJ0ZnJb

### 📁 仓库目录一览

| 区域 | 直达链接 | 当前状态与说明 |
| :--- | :--- | :--- |
| **🛡️ AI 协作守则** | [`./CLAUDE.md`](./CLAUDE.md) / [`./AGENTS.md`](./AGENTS.md) | 保护 PM 管控文件与 3 大 JSON 字段契约、禁提交密钥、禁引海外 CDN |
| **📄 PRD 与字段契约（同步镜像）** | [`./docs/PRD.md`](./docs/PRD.md) | 与飞书《对内 PRD》v1.1 保持同步，供研发与 AI 本地读取 |
| **💻 Web 端正式工程目录** | [`./web/`](./web/)（含 [`.env.example`](./web/.env.example)、[`WORKLOG.md`](./web/WORKLOG.md)） | **待研发构建**：组装 `../data` + `../prompts` + `../ui-ref` 的可实操桌面 Web Demo |
| **🍹 经典配方库与配图** | [`./data/`](./data/)（含 [`classic_recipes.json`](./data/classic_recipes.json)） | 当前内置 **2 款样板**（`C01`、`C02`）；剪辑交满 30 款与配图后同步入库 |
| **🧠 提示词、考题与热词表** | [`./prompts/`](./prompts/)（含 [`system_prompt.md`](./prompts/system_prompt.md)、[`eval_cases_25.json`](./prompts/eval_cases_25.json)） | 当前内置 **初版 Prompt + 6 句样题**；热词表仅在拍板两段式 ASR 时由 AI 生成 |
| **🎨 桌面 UI 静态样板** | [`./ui-ref/`](./ui-ref/) | **待 UI 交付后归档**（Figma 稿或静态 HTML/CSS），供研发 AI 参照还原样式 |
| **🔍 自动门禁校验脚本** | [`./scripts/verify.py`](./scripts/verify.py) | 校验 JSON 契约字段、`ml` 单位、配图完整性、密钥泄漏与海外 CDN |

---

## 🚀 二、 4 步落地协作节奏（怎么不卡壳地跑起来）

1. **第 1 步（并行启动）**：UI 先定主色调再做 3 个桌面页；AI 训练师补齐 25 句测试台词发剪辑；研发不等别人，先用仓库现有 2 款示例酒跑通「录音 → 调模型 → JSON → 代码重算」骨架。
2. **第 2 步（数据与选型）**：剪辑做 30 款酒/图 + 25 条嘈杂音频；全组 5 人用同一套嘈杂音频各测 1 款模型填飞书 `7.4.3`；PM 拍板胜出模型。
3. **第 3 步（总装合体）**：AI 训练师调优胜出模型终版 Prompt；研发把 UI 页面 + 30 款酒与图 + 胜出模型与 Prompt 装入 `web/` 骨架。
4. **第 4 步（验收与路演）**：PM 走完 6 步实机验收；剪辑周四录 1080P 一镜到底备份视频；PM 补齐《对外路演》文档。

---

## 🤖 三、 给研发 / 选用 AI 工具同学的开工口令

- **给【研发工程师】（主战仓库，直接复制发给 Cursor / Claude Code）**：
  > `请先完整阅读根目录 CLAUDE.md、docs/PRD.md（重点第 3、4、6.3、8、9、10 章）以及 web/README.md。我负责在 web/ 下搭建免注册登录的桌面 Web 端 Demo：先直接读取 ../data/classic_recipes.json 的 2 款样板和 ../prompts/ 跑通 /api/voice/parse 与前端纯函数确定性重算（确保撤销/改字 100% 同步更新右栏和定稿），后续再导入飞书收齐的 UI、30 款酒数据与胜出模型 Prompt。严禁改动 JSON 契约字段名、严禁引海外 CDN、严禁把真实 Key 写进代码。完成后运行 python3 scripts/verify.py，并在 web/WORKLOG.md 顶部登记修改。`

- **（可选）若 UI / 剪辑 / 训练师自己习惯用 AI 工具辅助生成飞书交付物**：
  - **UI**：对照 `docs/PRD.md` 第 3、4 章生成桌面 Web 3 页面静态 HTML/CSS 或设计稿，贴到飞书 `4.3`。
  - **剪辑**：按 `data/classic_recipes.json` 的 7 个字段和 `ml` 单位规则整理 30 款经典酒（填飞书 `5.4`）。
  - **AI 训练师**：按 `prompts/eval_cases_25.json` 样板扩充 25 句考题（填飞书 `7.4.1`），胜出后调优 Prompt（填飞书 `6.4`）；仅当拍板两段式 ASR 时让 AI 从 30 款酒一键生成 `prompts/hotwords_aliases.json`。

---

## 📏 四、 文档治理与安全 3 条底线

1. **唯一对内文档**：需求修改只在飞书《对内 PRD》与 `docs/PRD.md` 正文直接更新，并在顶部【变更记录表】新增一行版本号（`v1.2` / `v1.3`），不新建第二份 PRD。
2. **契约与自检**：研发导入数据和提交代码后，运行 `python3 scripts/verify.py`（最终满 30 款酒+30 图+25 题验收加 `--strict`）全绿通过。
3. **密钥绝不进仓库**：任何 API Key 只存本机 `web/.env`（已被 `.gitignore` 忽略），严禁写进源码提交 GitHub。
