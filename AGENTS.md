# MixNote 调酒手记（Web 端）—— AI 协作守则与契约保护规范

> 本文件与根目录 `./CLAUDE.md` 完全同步，供 Codex / Cursor / Windsurf / Trae / Antigravity 等遵循 `AGENTS.md` 规范的 AI 代理自动加载。

请首先完整读取并严格执行根目录 [`./CLAUDE.md`](./CLAUDE.md) 中的核心约束：
1. **协作定位与必读顺序**：飞书 [《对内 PRD》v1.1](https://my.feishu.cn/wiki/XCWRwOfrii4FG4kvXRucc1iOnS4) 是全组 5 人交货主战场（非研发不折腾 Git）；本仓库是研发总装车间。开工前依次读 `./README.md` → `./docs/PRD.md`（核对顶部最新版本号）→ 当前操作目录 `README.md`。
2. **PM 管控只读与研发总装权**：严禁 AI 私自修改 `CLAUDE.md`、`AGENTS.md`、`docs/PRD.md`、`scripts/verify.py`；研发工程师（及 PM）主责 `./web/` 并可直接导入组员在飞书交付的成品到 `./data/`、`./prompts/`、`./ui-ref/` 完成总装。严禁改动 3 大 JSON 契约字段名。
3. **日志与自检**：研发每次实质改动请在 `web/WORKLOG.md` 顶部登记（非研发抽屉的 `WORKLOG.md` 仅直接走 Git 时可选填写）；提交前在根目录跑通 `python3 scripts/verify.py`（退出码 `0`）。
4. **安全与网络红线**：严禁上传真实 API Key 或 `.env`，严禁引用海外 Tailwind / Google Fonts CDN。
