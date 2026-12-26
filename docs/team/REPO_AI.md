# 仓库与 AI 接入

[返回 PRD](../PRD.md) · [分工与交付](./TASKS.md) · [技术规格](./SPEC.md)

仓库：https://github.com/lshicong98-dot/mixnote-web

## 目录
| 位置 | 内容 | 谁改 |
| --- | --- | --- |
| [`web/`](../../web/) | 页面和接口 | 研发（`theme.css` 归 UI） |
| [`data/`](../../data/) | 经典酒和配图 | 剪辑/数据 |
| [`prompts/`](../../prompts/) | 提示词、热词、考题、结果 | AI 训练师 |
| [`ui-ref/`](../../ui-ref/) | 视觉稿 | UI |
| [`docs/`](../) | 需求与分工 | PM |

## 让 AI 开工（按角色复制）
通用开头：`先读 AGENTS.md、CLAUDE.md、docs/PRD.md、docs/team/SPEC.md。不改字段名，不提交密钥。`
- **研发：** `在 web/ 现有骨架上接录音和 /api/voice/parse，只替换 parser.js 的实现，返回格式不变。`
- **AI 训练师：** `按 docs/team/TASKS.md 补齐 25 句考题，写批量评测脚本。`
- **剪辑/数据：** `按 SPEC 的字段整理经典酒，保留 C01、C02。我会提供来源，不要编配比。`
- **UI：** `只改 web/theme.css 和样式结构，不改数据逻辑。`

## 协作
分支：`dev/web`、`ai/prompts`、`data/recipes`、`ui/design`。开工先拉 main，当晚开 Pull Request，PM 合并。卡住超过 2 小时就在群里说。

飞书页面需要登录，AI 工具通常打不开，所以 AI 要读的内容以仓库为准。需求改动由 PM 更新 `docs/PRD.md`，再同步到飞书。

## 进度与问题
| 日期 | 谁 | 做完 | 卡点 |
| --- | --- | --- | --- |
