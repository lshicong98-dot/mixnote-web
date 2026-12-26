# 🧠 `prompts/` —— 提示词、评测题库与热词表目录

- **交货方式（推荐）**：AI 训练师直接在飞书 [《对内 PRD》v1.1 第 `7.4.1`（25 句考题）、`7.4.3`（5 模型打分）、`6.4`（终版 Prompt 与 Badcase）](https://my.feishu.cn/wiki/XCWRwOfrii4FG4kvXRucc1iOnS4) 填写，**无需折腾 Git**；定稿后由研发 / AI 同步到本目录。
- **当前状态**：`system_prompt.md` 为初版基准 Prompt；`eval_cases_25.json` 目前内置 `T01`～`T06` **6 句打样题**。

## 文件说明
1. [`./eval_cases_25.json`](./eval_cases_25.json)：补齐满 **25 道** 覆盖 6 类吧台真实口语边界的测试题，供剪辑录安静/嘈杂双版音频。
2. [`./system_prompt.md`](./system_prompt.md)：全组跑分拍板胜出模型后，针对胜出模型调优的终版 System Prompt（**卡扣 3 输出 JSON 字段名严禁改动**）。
3. [`./hotwords_aliases.json`](./hotwords_aliases.json)：**不需人工逐条手填！** 仅当胜出方案为「两段式 ASR+LLM」时，由 AI 训练师把 30 款经典酒喂给 AI 一键提取生成并抽检即可。
