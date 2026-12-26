# MixNote 调酒手记（Web 端）—— AI 协作最高宪法与架构防乱改守则

> 本文件与根目录 `./CLAUDE.md` 完全同步，供 Codex / Cursor / Windsurf / Trae / Antigravity 等遵循 `AGENTS.md` 规范的 AI 代理自动加载。

请首先完整读取并严格执行根目录 [`./CLAUDE.md`](./CLAUDE.md) 中的四项强制铁律：
1. **必读上下文顺序**：开工前依次读取 [`./README.md`](./README.md) → [`./docs/PRD.md`](./docs/PRD.md)（重点核对顶部【变更记录表】最新版本号）→ 当前模块目录下的 `README.md` 与 `WORKLOG.md`。
2. **只读保护与抽屉隔离**：严禁任何组员分支修改 `CLAUDE.md`、`AGENTS.md`、`docs/PRD.md`、`docs/TASK_DISPATCH.md`、`scripts/verify.py`；数据分支只改 `./data/`，提示词分支只改 `./prompts/`，UI 分支只改 `./ui-ref/`，研发分支只改 `./web/`。严禁私改 3 大 JSON 卡扣字段名。
3. **强制修改留痕**：每次修改完成提交前，必须在本模块的 `WORKLOG.md` 顶部追加一行包含「时间、分支/负责人、对齐 PRD 版本号、变更文件、变更摘要、自检结果」的日志。
4. **合并前强制自检**：提交或发起 PR 前必须在根目录运行 `python3 scripts/verify.py` 并确保全部通过（退出码 `0`），严禁上传包含真实 API Key 的 `.env` 文件。
