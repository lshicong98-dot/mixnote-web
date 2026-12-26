# 🧠 `prompts/` —— 提示词、评测题库与热词表目录

- **交货方式（推荐）**：AI 训练师直接在飞书 [分工与交付](../docs/team/TASKS.md) 填写，**无需折腾 Git**；定稿后由研发 / AI 同步到本目录。
- **当前状态**：`system_prompt.md` 为初版基准 Prompt；`eval_cases_25.json` 目前内置 `T01`～`T06` **6 句打样题**。

## 文件说明
1. [`./eval_cases_25.json`](./eval_cases_25.json)：补齐满 **25 道** 覆盖 6 类吧台真实口语边界的测试题，供剪辑录安静/嘈杂双版音频。
2. [`./system_prompt.md`](./system_prompt.md)：跑分确定模型后，针对胜出模型调优的终版 System Prompt（**卡扣 3 输出 JSON 字段名严禁改动**）。
3. [`./hotwords_aliases.json`](./hotwords_aliases.json)：测试前由 AI 训练师用经典酒数据生成并抽检。
