# 🍸 MixNote 调酒手记（桌面 Web 端 MVP）—— 团队对内研发主仓

> **仓库定位**：本仓库是我们 5 人小组的 **【对内施工与整车组装主线（`main`）】**，面向下周五路演交付 **「电脑浏览器桌面 Web 端可实操 Demo」**。  
> *(注：下周五给评委老师看的【对外路演讲解文档】，等周四主线 Demo 合体跑通后在飞书单独出稿，不与本施工仓混放。)*

---

## 🔗 一、 仓库全局快速导航（人和 AI 点击即达）

| 区域 | 直达链接 | 负责人 | 说明 |
| :--- | :--- | :--- | :--- |
| **🛡️ AI 防乱改最高守则** | [`./CLAUDE.md`](./CLAUDE.md) / [`./AGENTS.md`](./AGENTS.md) | 组长（PM）锁死 | 所有组员的 AI 进场自动读取的最高规矩（禁跨目录乱改 + 强制写改动日志） |
| **📄 正式产品需求与字段标准** | [`./docs/PRD.md`](./docs/PRD.md) | **李世聪（PM）唯一维护** | **全组唯一需求真相源**：Web 端三页面流程、3 大 JSON 插座定义、模型选型评测标准 |
| **📋 5 人派活单与 3 分钟验货手册** | [`./docs/TASK_DISPATCH.md`](./docs/TASK_DISPATCH.md) | 李世聪（PM） | 每人具体交付物、6 天倒排会师节点、PM 收到成果后的验货方法 |
| **🍹 经典配方库与配图抽屉** | [`./data/`](./data/)（含 [`classic_recipes.json`](./data/classic_recipes.json)、[`WORKLOG.md`](./data/WORKLOG.md)） | 数据与音视频专员（剪辑） | 存放 30 款精确 `ml` 经典酒 JSON 与 `images/01.png~30.png` 同风格方形配图 |
| **🧠 提示词与热词词典抽屉** | [`./prompts/`](./prompts/)（含 [`system_prompt.md`](./prompts/system_prompt.md)、[`hotwords_aliases.json`](./prompts/hotwords_aliases.json)、[`WORKLOG.md`](./prompts/WORKLOG.md)） | AI 策略统筹（训练师） | 存放胜出模型的定稿 System Prompt、调酒同音热词纠错表、25 道标准考题 |
| **🎨 Web 端视觉样板抽屉** | [`./ui-ref/`](./ui-ref/)（含 [`README.md`](./ui-ref/README.md)、[`WORKLOG.md`](./ui-ref/WORKLOG.md)） | UI 设计师 | 存放桌面 Web 端 3 页面静态高保真视觉样板 HTML/CSS 与配色规范（供研发 AI 吸收样式） |
| **💻 Web 端正式运行工程抽屉** | [`./web/`](./web/)（含 [`README.md`](./web/README.md)、[`.env.example`](./web/.env.example)、[`WORKLOG.md`](./web/WORKLOG.md)） | 研发工程师（写代码） | 组装 `../data` + `../prompts` + `../ui-ref` 的完整 Web 端前后端可运行工程 |
| **🔍 自动门禁验货脚本** | [`./scripts/verify.py`](./scripts/verify.py) | 全员 AI 提交前必跑 | 自动校验 JSON 字段契约、`ml` 单位换算、配图完整性、改动日志与密钥防泄漏 |

### 🌐 飞书「小组知识库」同步在线文档（自带左侧悬浮章节目录导航栏）
- 📘 **【对内 · 飞书云文档】正式产品需求与模型评测方案（PRD v1.0）**：https://my.feishu.cn/wiki/XCWRwOfrii4FG4kvXRucc1iOnS4
- 📋 **【对内 · 飞书云文档】5 人分工边界、分支规则与 PM 3 分钟验货单**：https://my.feishu.cn/wiki/O6JdwlqdsijfEDkXABvcpmb3nFh
- 🎤 **【对外 · 飞书云文档】下周五路演讲解文档（产品架构与多模型实证报告）**：https://my.feishu.cn/wiki/JeVWwiF15i8WAFkGUVlcvJ0ZnJb
- 📊 **【飞书在线表】5 人一人一模型同台选型跑分总表**：`[待训练师建表后粘贴飞书表格链接]`
- 🎧 **【飞书云盘】25 条吧台「安静 + 嘈杂 BGM」标准测试音频包**：`[待剪辑同学上传后粘贴飞书文件夹链接]`

---

## 🤖 二、 组员怎么让自己的 AI 开工？（直接复制对应口令发给你的 AI）

大家把本仓库拉到本地（或用 Cursor / Claude Code / Trae 打开本文件夹）后，先从 `main` 开出自己的分支，然后**直接复制下面对应的一句话发给你的 AI** 即可：

- **给【剪辑/数据同学】喂给 AI 的口令**：
  > `请先完整阅读根目录 CLAUDE.md、docs/PRD.md（重点第 5 章）以及 data/README.md。我负责 data/ 目录，请严格按照 data/classic_recipes.json 里的样板格式和 7 个固定字段，帮我扩充生成满 30 款高频经典鸡尾酒数据（所有液体换算为纯数字 ml，做法 ≤35 字），完成后运行 python3 scripts/verify.py 自检，并在 data/WORKLOG.md 顶部记录本次修改。`

- **给【AI 训练师同学】喂给 AI 的口令**：
  > `请先完整阅读根目录 CLAUDE.md、docs/PRD.md（重点第 5.3、6、7 章）以及 prompts/README.md。我负责 prompts/ 目录，请帮我补齐 prompts/eval_cases_25.json 的 25 道吧台测试题、扩充 prompts/hotwords_aliases.json 到 60+ 调酒热词与同音纠错映射，并在选型确定后优化 prompts/system_prompt.md（严禁改动卡扣 3 输出 JSON 字段名），完成后运行 python3 scripts/verify.py 自检，并在 prompts/WORKLOG.md 顶部记录本次修改。`

- **给【UI 设计同学】喂给 AI 的口令**：
  > `请先完整阅读根目录 CLAUDE.md、docs/PRD.md（重点第 3、4 章桌面 Web 端三页面与三栏记录台布局）以及 ui-ref/README.md。我负责 ui-ref/ 目录，请帮我生成桌面电脑浏览器 Web 端的 3 个核心页面静态高保真视觉样板 HTML/CSS（工具感而非微信聊天气泡，含 8 大基酒胶囊、三栏调酒记录台、5 星评分定稿弹窗与个人库 V1/V2 折叠详情），完成后运行 python3 scripts/verify.py 自检，并在 ui-ref/WORKLOG.md 顶部记录本次修改。`

- **给【研发写代码同学】喂给 AI 的口令**：
  > `请先完整阅读根目录 CLAUDE.md、docs/PRD.md（重点第 3、4、6.3、8、9 章）以及 web/README.md。我负责 web/ 目录，请在 web/ 下构建免注册登录的桌面 Web 端前后端应用：直接读取 ../data/classic_recipes.json 和 ../prompts/ 下的提示词与热词表，参考 ../ui-ref/ 的视觉样式，实现 /api/voice/parse 后端转发与前端纯函数确定性配料加减合并重算（确保单条撤销、语音撤回与手动改字 100% 同步回滚定稿毫升数），完成后运行 python3 scripts/verify.py 自检，并在 web/WORKLOG.md 顶部记录本次修改。`

- **🔄 当组长在群里通知「PRD 已更新到 `v1.1` / `v1.2`」时，所有人喂给 AI 的增量更新口令**：
  > `请先拉取主线最新代码（git pull origin main），阅读 docs/PRD.md 最顶部的【变更记录表】最新版本号变更内容，仅针对影响我负责目录的变更点做增量修改（不要乱动已跑通的无关逻辑），跑通 python3 scripts/verify.py 后在我目录的 WORKLOG.md 顶部登记对齐新版本号的修改记录。`

---

## 📏 三、 团队文档与分支更新 3 条铁律（全员必守）

1. **需求怎么改（唯一文档 + 版本号账本）**：
   - 全程**只有唯一一篇 [`./docs/PRD.md`](./docs/PRD.md)**，绝对不建 `PRD_v2.md` 等多份文件。
   - 需要调整需求或字段时，全员在 5 人群讨论拍板 → **仅由组长（李世聪）**直接在 `docs/PRD.md` 正文删旧换新（保证正文永远是最新有效规则，不留作废旧话干扰 AI），并在 `PRD.md` 最顶部【变更记录表】新增一行 `v1.1 / v1.2` 写清改了哪儿、影响谁，推上 `main` 主线并在群里 `@相关人`。
2. **分支怎么合（自检绿灯才合入主线）**：
   - 每人从 `main` 拉自己的分支（不会 Git 命令行的组员可让自己的 AI 代敲 Git 命令，或在跑通 `python3 scripts/verify.py` 后通过 GitHub 网页上传到对应专属目录发起 PR）。
   - 往 `main` 合并前必须满足两件事：**① `python3 scripts/verify.py` 全绿通过；② 自己目录的 `WORKLOG.md` 已写明本次改动记录**。
3. **密钥绝不进仓库**：
   - 任何大模型 / 语音识别的 API Key 只准写在本地 `web/.env`（已被 `.gitignore` 自动屏蔽），绝不允许写进代码提交上 GitHub。
