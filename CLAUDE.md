# AI 协作守则（MixNote）

动手前依次读：`docs/PRD.md`（v1.2）、`docs/team/SPEC.md`、`docs/team/TASKS.md`、当前目录的 `README.md`。`docs/archive/` 仅为历史记录，不作依据。

## 只有 PM 能改
`CLAUDE.md`、`AGENTS.md`、`docs/PRD.md`、`docs/team/SPEC.md`、`scripts/verify.py`。需要改字段或需求时先停下，请使用者找 PM。

## 契约（字段名不改）
- 经典酒：`id`、`name_zh`、`name_en`、`base`、`ingredients`（`name`、`amount`、`unit`）、`step`、`image`；液体一律用 ml。
- 热词表：`asr_hotwords`、`alias_map`。
- 解析结果：`raw_transcript`、`intent_type`、`control_cmd`、`matched_recipe_name`、`changes`（`ingredient`、`action`、`amount`、`unit`）、`method_note`、`taste_note`、`score`。

## 提交与安全
- 运行 `python3 scripts/verify.py` 和 `node web/merge.test.js`。
- 改 `web/` 时在 `web/WORKLOG.md` 顶部记一行。
- 不提交密钥和 `.env`，不引用海外 CDN。
