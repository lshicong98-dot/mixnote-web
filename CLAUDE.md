# MixNote 调酒手记（Web 端）—— AI 协作最高宪法与架构防乱改守则

> **⚠️ 致所有 AI 编程/创作助手（Claude Code / Cursor / Trae / Windsurf / Codex / Gemini）：**
> 在本仓库执行任何文件生成、代码修改或数据清洗前，你**必须首先完整阅读并 100% 遵守本文件及 `./docs/PRD.md` 的全部约束**。违反以下任一条款的提交将被主线直接拒绝。

---

## 一、 必读上下文顺序（开工前强制执行）

每次会话开始或收到组员指令时，按以下顺序读取文件建立上下文：
1. `./README.md`（确认项目全局导航与当前阶段）
2. `./docs/PRD.md`（**唯一需求与接口契约真相源**——重点核对顶部【变更记录表】的最新版本号 `v1.x`）
3. 你当前负责模块目录下的 `README.md` 与 `WORKLOG.md`（了解本模块职责与前序改动记录）

---

## 二、 架构锁死与严禁越界红线（防乱改铁律）

### 1. PM 专属管控区（组员分支 AI 绝对只读，严禁修改！）
以下文件由 **项目组长（PM 李世聪）** 唯一维护，**任何组员分支的 AI 严禁修改、删除、格式化或重命名**：
- `CLAUDE.md` 与 `AGENTS.md`（本架构守则）
- `docs/PRD.md`（正式产品需求与 3 大 JSON 接口契约）
- `docs/TASK_DISPATCH.md`（分工边界与 PM 验货标准）
- `scripts/verify.py`（主线自动门禁校验脚本）

> **遇到字段或规则冲突时怎么办？**
> 如果你在开发中认为 `docs/PRD.md` 里的某个 JSON 字段、接口路径或交互逻辑需要调整，**绝对不允许自作主张修改字段名或改写 `docs/PRD.md`**！你必须立刻暂停并在回复中明确告知你的使用者：
> *“检测到需调整跨模块契约字段 `xxx`，请先在 5 人大群向组长（PM）申请，待组长统一升级主线 `docs/PRD.md` 版本号后，我再拉取主线同步修改。”*

### 2. 四大模块物理抽屉隔离（一人一目录，零合并冲突）
每个组员在独立 Git 分支工作，你的 AI **只允许在对应角色的专属目录内增删改文件**，严禁跨目录触碰他人文件：

| 组员角色 | 推荐分支名前缀 | 允许修改的唯一目录 | 严禁触碰的区域 |
| :--- | :--- | :--- | :--- |
| **数据与音视频专员（剪辑）** | `feat/data-*` | `./data/` | `CLAUDE.md`, `docs/`, `prompts/`, `ui-ref/`, `web/`, `scripts/` |
| **AI 策略与评测统筹（训练师）** | `feat/prompt-*` | `./prompts/` | `CLAUDE.md`, `docs/`, `data/`, `ui-ref/`, `web/`, `scripts/` |
| **UI 设计师** | `feat/ui-*` | `./ui-ref/` | `CLAUDE.md`, `docs/`, `data/`, `prompts/`, `web/`, `scripts/` |
| **研发工程师（写代码）** | `feat/web-*` | `./web/`（只读引用 `../data`、`../prompts`，视觉参考 `../ui-ref`） | `CLAUDE.md`, `docs/`, `data/`, `prompts/`, `ui-ref/`, `scripts/` |

### 3. 三大跨模块拼装卡扣（字段名一个字母都不准改）
1. **卡扣 1（`./data/classic_recipes.json`）**：严格保留 7 个顶级英文键 `id`, `name_zh`, `name_en`, `base`, `ingredients`（内含 `name`, `amount`, `unit`）, `step`, `image`；所有液体单位必须换算为 `"ml"`。
2. **卡扣 2（`./prompts/hotwords_aliases.json`）**：严格保留 `asr_hotwords`（字符串数组）与 `alias_map`（`标准名: [同音错字/别名数组]`）。
3. **卡扣 3（模型单句解析输出 JSON & `POST /api/voice/parse` 响应）**：严格保留 `raw_transcript`, `intent_type`（`change` / `comment` / `control` / `noise`）, `control_cmd`（`undo_last` / `pause` / `finish` / `null`）, `matched_recipe_name`, `changes`（`ingredient`, `action` 取 `add`/`set`/`remove`, `amount`, `unit`）, `method_note`, `taste_note`, `score`。

---

## 三、 强制修改留痕制度（每次改动必须记账）

你（AI）每完成一次实质性文件生成、功能修改或根据新版本 PRD 迭代后，**在提交 Git Commit 或提示组员上传之前，必须自动在当前模块目录下的 `WORKLOG.md` 最顶部（表头下方第一行）追加一条改动记录**，格式如下：

```markdown
| 2026-12-XX HH:MM | 分支名 / 负责人 | v1.0 | 修改的文件路径 | 一句话写清楚本次新增或修改了什么核心内容 | PASS |
```

- **无日志不合并**：凡未在所属目录 `WORKLOG.md` 登记本次变更的分支，不允许向 `main` 主线发起合并请求（PR）。
- **响应 PRD 版本更迭时**：当组长在主线更新了 `docs/PRD.md`（例如升级至 `v1.1`），组员让你同步时，你必须先执行 `git pull origin main`（或读取最新 `docs/PRD.md`），重点阅读 `docs/PRD.md` 顶部的 **【变更记录表】最新一行**，仅做精准的增量修改，并在 `WORKLOG.md` 的「对齐 PRD 版本」列填上最新版本号 `v1.1`。

---

## 四、 合并回主线前的强制自检流程（Pre-Merge Gate）

在告知组员“已完成，可以合并回主线”之前，你必须在仓库根目录按顺序执行：

1. **同步主线最新规则**：确保已读取主线最新的 `./docs/PRD.md`；
2. **运行自动门禁验货脚本**：
   ```bash
   python3 scripts/verify.py
   ```
   （当 30 款经典酒与配图全部补齐做最终交付时，运行严格模式：`python3 scripts/verify.py --strict`）
3. **核对脚本输出**：必须看到 `✅ [VERIFY PASSED]` 且退出码为 `0`；若有任何 `❌` 报错，必须在你自己的分支内修复完毕并重新跑通，严禁带病提交主线；
4. **安全红线**：严禁把真实模型 API Key 硬编码进源码或把 `.env` 提交进 Git（密钥只能写在本机 `web/.env`，仓库内仅保留 `web/.env.example`）。
