# 🧠 `prompts/` —— 系统提示词、热词词典与评测题库目录（@AI策略与评测统筹）

- **最高规范**：动工前请让 AI 必读 [`../CLAUDE.md`](../CLAUDE.md) 与 [`../docs/PRD.md`](../docs/PRD.md)（第 5.3、6、7 章）。
- **权限边界**：本分支**只允许修改 `prompts/` 目录内的文件**，严禁触碰其他目录，**严禁私自更改卡扣 3 的输出 JSON 字段名**。

## 本目录交付清单
1. [`./eval_cases_25.json`](./eval_cases_25.json)（Day 1～2 交）：补齐满 **25 道** 覆盖 6 类吧台真实口语边界的测试题，发给剪辑同学录制双环境测试音频。
2. [`./hotwords_aliases.json`](./hotwords_aliases.json)（Day 3～4 交）：结合 30 款经典酒扩充至 **50～80 个** 调酒热词与同音易错字映射。
3. [`./system_prompt.md`](./system_prompt.md)（Day 3～4 交）：在全组 5 人飞书表跑分选出胜出模型后，针对胜出模型调优定稿 System Prompt（嘈杂题库综合准确率 ≥ 90%），供 `../web/` 后端直接读取调用。
4. [`./WORKLOG.md`](./WORKLOG.md)：每次修改后在顶部追加改动记录，并运行 `python3 scripts/verify.py` 验证通过。
