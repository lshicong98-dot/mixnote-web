# 💻 `web/` —— 桌面 Web 端正式前后端运行工程目录（@研发工程师）

- **最高规范**：动工前请让 AI（Cursor / Claude Code 等）必读 [`../CLAUDE.md`](../CLAUDE.md) 与 [`../docs/PRD.md`](../docs/PRD.md)（重点第 3、4、6.3、8、9、10 章）。
- **权限边界**：本分支**只允许在 `web/` 目录内增删改代码**；运行时直接以只读方式引用 [`../data/classic_recipes.json`](../data/classic_recipes.json)、[`../data/images/`](../data/images/)、[`../prompts/system_prompt.md`](../prompts/system_prompt.md)、[`../prompts/hotwords_aliases.json`](../prompts/hotwords_aliases.json)，并吸收 [`../ui-ref/`](../ui-ref/) 的桌面三栏视觉样式。

## 核心工程铁律
1. **免注册登录桌面 Web 端**：电脑 Chrome / Edge 打开即用，**严禁引用 Tailwind CDN / Google Fonts 等海外公共外链**（样式全部本地化 + 系统原生字体栈）。
2. **纯函数确定性配料合并重算（根治撤销/改字不回滚 Bug）**：
   - 严格按 `docs/PRD.md` 第 6.3-(2) 节实现纯函数：`右栏实时合成预览 & 定稿配料表 = 当前挂载基准配方快照 ⊕ 所有未撤销流水栈条目`（精确区分 `add` 累加、`set` 覆盖、`remove` 移除，以及空白开录收到 `matched_recipe_name` 时自动挂载基准配方）。
3. **暂停锁与本地草稿防丢**：【暂停】期间挂起音频采集与接口提交；流水变动实时同步 `localStorage: mixnote_active_draft`；个人配方保存采用「后端本地 SQLite/JSON 文件 + 前端 `localStorage` 双写兜底」。
4. **密钥隔离**：复制 [`./.env.example`](./.env.example) 为本机 `web/.env` 填写模型 API Key，通过后端 `POST /api/voice/parse` 代理调用，**严禁把真实 Key 写进前端或提交 Git**。
5. [`./WORKLOG.md`](./WORKLOG.md)：每次迭代后在顶部追加改动记录，并在仓库根目录跑通 `python3 scripts/verify.py`。
