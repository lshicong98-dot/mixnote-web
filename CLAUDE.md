# MixNote 调酒手记（Web 端）—— AI 协作守则与契约保护规范

> **⚠️ 致所有 AI 编程/创作助手（Claude Code / Cursor / Trae / Windsurf / Codex / Gemini）：**
> 本项目主战场在飞书 [《对内 PRD》v1.1](https://my.feishu.cn/wiki/XCWRwOfrii4FG4kvXRucc1iOnS4)（非研发同学直接交货在飞书，无需操作 Git）；本仓库是**研发主导的 Web 代码总装仓与契约基准**。动工前请先完整阅读本文件与 `./docs/PRD.md`。

---

## 一、 必读上下文顺序
1. `./README.md`（确认当前状态与 4 步协作节奏）
2. `./docs/PRD.md`（**唯一需求与接口契约真相源**——核对顶部【变更记录表】最新版本号）
3. 当前操作目录下的 `README.md`（如 `web/README.md`）

---

## 二、 只读管控与契约防乱改红线

### 1. PM 专属管控区（只读，严禁 AI 私自修改）
以下文件由 **项目组长（PM 李世聪）** 唯一维护，任何开发分支 AI 不得私自修改、删除或重命名：
- `CLAUDE.md` 与 `AGENTS.md`
- `docs/PRD.md`
- `scripts/verify.py`

如发现字段或接口需要变更，必须暂停并提示使用者先在群内向 PM 申请升级 `docs/PRD.md` 版本号，确认后再同步调整代码。

### 2. 研发总装权限说明（务实精简，不卡死唯一开发者）
- **研发工程师（及 PM）**：主责 `./web/` 开发；当组员在飞书交齐成品后，**允许研发工程师（及 PM）将成品同步导入 `./data/`、`./prompts/`、`./ui-ref/` 完成总装**，不必受限于人工跨目录拦截。
- **可选分支协作**：如果 UI / 剪辑 / 训练师自愿通过 Git 协作，建议各自只改对应抽屉（`ui-ref/`、`data/`、`prompts/`），避免与 `web/` 冲突。

### 3. 三大 JSON 拼装契约（字段名一个字母都不准改）
1. **卡扣 1（`./data/classic_recipes.json`）**：严格保留 7 个顶级英文键 `id`, `name_zh`, `name_en`, `base`, `ingredients`（内含 `name`, `amount`, `unit`）, `step`, `image`；所有液体单位必须换算为 `"ml"`。
2. **卡扣 2（`./prompts/hotwords_aliases.json`，仅两段式 ASR 胜出时启用）**：若存在则保留 `asr_hotwords`（字符串数组）与 `alias_map`（`标准名: [别名数组]`）；可由 AI 从 30 款经典酒自动提取生成，无需人工手填。
3. **卡扣 3（模型单句解析输出 JSON & `POST /api/voice/parse` 响应）**：严格保留 `raw_transcript`, `intent_type`（`change` / `comment` / `control` / `noise`）, `control_cmd`（`undo_last` / `pause` / `finish` / `null`）, `matched_recipe_name`, `changes`（`ingredient`, `action` 取 `add`/`set`/`remove`, `amount`, `unit`）, `method_note`, `taste_note`, `score`。

---

## 三、 修改留痕、自检与安全红线

1. **代码改动日志**：研发每完成一次实质性功能或总装导入，请在 `web/WORKLOG.md` 顶部追加一行改动记录（非研发抽屉的 `WORKLOG.md` 仅在直接通过 Git 提交时可选填写，不作强制阻断）。
2. **提交前强制自检**：
   ```bash
   python3 scripts/verify.py
   ```
   （当 30 款酒、30 张配图、25 道题齐备做最终验收时加 `--strict`。）必须看到 `✅ [VERIFY PASSED]` 且退出码为 `0`。
3. **安全与网络红线**：
   - 严禁把真实模型 API Key 写入源码或提交 `.env` 到 Git（仅保留 `web/.env.example`，真实密钥仅放本机 `web/.env`）。
   - 严禁引用 `cdn.tailwindcss.com` 或 `fonts.googleapis.com` 等海外公共 CDN，样式必须本地化、字体使用系统原生无衬线字体栈。
