#!/usr/bin/env python3
"""
MixNote Web 端 —— GitHub 主线/分支自动化门禁与契约验货脚本
用法：
  1. 日常分支开发自检：python3 scripts/verify.py
  2. Day 3+ 完整交付严格验收（强制满 30 款酒 + 30 张图 + 25 道题）：python3 scripts/verify.py --strict
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_GOVERNANCE_FILES = [
    "CLAUDE.md",
    "AGENTS.md",
    "README.md",
    ".gitignore",
    "docs/PRD.md",
    "docs/TASK_DISPATCH.md",
    "data/WORKLOG.md",
    "prompts/WORKLOG.md",
    "ui-ref/WORKLOG.md",
    "web/WORKLOG.md",
    "web/.env.example",
]

ALLOWED_BASES = {"金酒", "朗姆酒", "威士忌", "伏特加", "龙舌兰", "白兰地", "利口酒", "无酒精"}
RECIPE_KEYS = {"id", "name_zh", "name_en", "base", "ingredients", "step", "image"}
INGREDIENT_KEYS = {"name", "amount", "unit"}
FORBIDDEN_UNITS = {"oz", "OZ", "盎司", "cl", "CL", "厘升", "份", "part", "parts"}

PROMPT_REQUIRED_FIELDS = [
    "raw_transcript",
    "intent_type",
    "control_cmd",
    "matched_recipe_name",
    "changes",
    "method_note",
    "taste_note",
    "score",
]


def check_governance_and_secrets(errors: list[str]) -> None:
    for rel in REQUIRED_GOVERNANCE_FILES:
        p = ROOT / rel
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"缺少核心规范或改动日志文件（或文件为空）：{rel}")

    # Prevent accidental commit of real .env files
    for env_candidate in [ROOT / ".env", ROOT / "web" / ".env"]:
        if env_candidate.exists():
            try:
                res = subprocess.run(
                    ["git", "ls-files", "--error-unmatch", str(env_candidate.relative_to(ROOT))],
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                )
                if res.returncode == 0:
                    errors.append(f"安全红线报警：{env_candidate.relative_to(ROOT)} 被纳入了 Git 追踪，严禁提交真实密钥！")
            except FileNotFoundError:
                pass


def check_worklogs(errors: list[str]) -> None:
    for mod in ["data", "prompts", "ui-ref", "web"]:
        wl = ROOT / mod / "WORKLOG.md"
        if not wl.exists():
            continue
        content = wl.read_text(encoding="utf-8")
        rows = [
            line for line in content.splitlines()
            if line.strip().startswith("|") and not re.match(r"^\|\s*:?-+", line.strip()) and "日期时间" not in line
        ]
        if len(rows) < 1:
            errors.append(f"{mod}/WORKLOG.md 没有任何有效改动记录行，请让 AI 按规范登记改动日志！")


def check_classic_recipes(strict: bool, errors: list[str], notes: list[str]) -> None:
    p = ROOT / "data" / "classic_recipes.json"
    if not p.exists():
        errors.append("缺少 data/classic_recipes.json")
        return
    try:
        recipes = json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:
        errors.append(f"data/classic_recipes.json JSON 语法解析失败：{e}")
        return

    if not isinstance(recipes, list) or len(recipes) == 0:
        errors.append("data/classic_recipes.json 必须为非空 JSON 数组")
        return

    if strict and len(recipes) < 30:
        errors.append(f"[严格模式] data/classic_recipes.json 当前仅 {len(recipes)} 款，未满 30 款交付要求")
    else:
        notes.append(f"经典鸡尾酒数据当前共 {len(recipes)} 款（字段与 ml 单位校验中）")

    seen_ids = set()
    for idx, r in enumerate(recipes, 1):
        if not isinstance(r, dict):
            errors.append(f"classic_recipes.json 第 {idx} 项不是对象")
            continue
        if set(r.keys()) != RECIPE_KEYS:
            errors.append(
                f"classic_recipes.json 第 {idx} 项（{r.get('name_zh','?')}）字段名被篡改！"
                f"期望 {sorted(RECIPE_KEYS)}，实际 {sorted(r.keys())}"
            )
            continue
        rid = r["id"]
        if rid in seen_ids:
            errors.append(f"classic_recipes.json 存在重复 id：{rid}")
        seen_ids.add(rid)

        if r["base"] not in ALLOWED_BASES:
            errors.append(f"classic_recipes.json [{rid} {r['name_zh']}] base='{r['base']}' 不在 8 大基酒枚举内")

        step = (r["step"] or "").strip()
        if not step or len(step) > 42:
            errors.append(f"classic_recipes.json [{rid} {r['name_zh']}] step 长度不合规（当前 {len(step)} 字，要求 1~35 字，硬上限 42 字）")

        ings = r["ingredients"]
        if not isinstance(ings, list) or len(ings) == 0:
            errors.append(f"classic_recipes.json [{rid} {r['name_zh']}] ingredients 不能为空")
        else:
            for ing in ings:
                if not isinstance(ing, dict) or set(ing.keys()) != INGREDIENT_KEYS:
                    errors.append(f"classic_recipes.json [{rid}] 配料子项字段必须为 name/amount/unit：{ing}")
                    continue
                if str(ing["unit"]).strip() in FORBIDDEN_UNITS:
                    errors.append(f"classic_recipes.json [{rid} {r['name_zh']}] 存在未换算为 ml 的单位：{ing}")

        img_name = str(r["image"]).strip()
        if img_name.startswith(("http://", "https://")):
            errors.append(f"classic_recipes.json [{rid}] image 严禁使用外网 URL：{img_name}")
        if strict:
            img_path = ROOT / "data" / "images" / img_name
            if not img_path.exists():
                errors.append(f"[严格模式] 缺少配图文件：data/images/{img_name}（对应 {rid} {r['name_zh']}）")


def check_prompts(strict: bool, errors: list[str], notes: list[str]) -> None:
    hw_path = ROOT / "prompts" / "hotwords_aliases.json"
    if not hw_path.exists():
        errors.append("缺少 prompts/hotwords_aliases.json")
    else:
        try:
            hw = json.loads(hw_path.read_text(encoding="utf-8"))
            if not isinstance(hw, dict) or "asr_hotwords" not in hw or "alias_map" not in hw:
                errors.append("prompts/hotwords_aliases.json 必须包含 asr_hotwords 和 alias_map 两个顶级键")
            elif not isinstance(hw["asr_hotwords"], list) or not isinstance(hw["alias_map"], dict):
                errors.append("prompts/hotwords_aliases.json 中 asr_hotwords 须为数组、alias_map 须为对象")
            else:
                notes.append(f"热词表当前包含 {len(hw['asr_hotwords'])} 个热词、{len(hw['alias_map'])} 组同音别名映射")
        except Exception as e:
            errors.append(f"prompts/hotwords_aliases.json JSON 解析失败：{e}")

    sp_path = ROOT / "prompts" / "system_prompt.md"
    if not sp_path.exists():
        errors.append("缺少 prompts/system_prompt.md")
    else:
        sp_text = sp_path.read_text(encoding="utf-8")
        for field in PROMPT_REQUIRED_FIELDS:
            if field not in sp_text:
                errors.append(f"prompts/system_prompt.md 丢失了卡扣 3 必需输出字段名：{field}")

    ev_path = ROOT / "prompts" / "eval_cases_25.json"
    if not ev_path.exists():
        errors.append("缺少 prompts/eval_cases_25.json")
    else:
        try:
            cases = json.loads(ev_path.read_text(encoding="utf-8"))
            if not isinstance(cases, list) or len(cases) == 0:
                errors.append("prompts/eval_cases_25.json 必须为非空数组")
            elif strict and len(cases) < 25:
                errors.append(f"[严格模式] prompts/eval_cases_25.json 当前仅 {len(cases)} 题，未满 25 道标准评测题")
            else:
                notes.append(f"吧台评测题库当前共 {len(cases)} 题")
        except Exception as e:
            errors.append(f"prompts/eval_cases_25.json JSON 解析失败：{e}")


def check_web_no_foreign_cdn(errors: list[str]) -> None:
    for folder in [ROOT / "web", ROOT / "ui-ref"]:
        if not folder.exists():
            continue
        for html_file in folder.rglob("*.html"):
            txt = html_file.read_text(encoding="utf-8", errors="ignore")
            if "cdn.tailwindcss.com" in txt or "fonts.googleapis.com" in txt:
                errors.append(
                    f"{html_file.relative_to(ROOT)} 检测到海外 CDN (Tailwind/Google Fonts)，请改为本地打包样式与系统字体！"
                )


def main() -> int:
    parser = argparse.ArgumentParser(description="MixNote Web 端契约与分支门禁校验")
    parser.add_argument("--strict", action="store_true", help="开启最终交付严格检查（要求满 30 款酒+配图、25 道考题）")
    args = parser.parse_args()

    errors: list[str] = []
    notes: list[str] = []

    check_governance_and_secrets(errors)
    check_worklogs(errors)
    check_classic_recipes(args.strict, errors, notes)
    check_prompts(args.strict, errors, notes)
    check_web_no_foreign_cdn(errors)

    print("=" * 62)
    print(f"MixNote Web 端契约校验报告 (mode={'STRICT' if args.strict else 'STANDARD'})")
    print("=" * 62)
    for n in notes:
        print(f"ℹ️  {n}")

    if errors:
        print("\n❌ [VERIFY FAILED] 发现以下问题，请修复后再提交合并：")
        for i, err in enumerate(errors, 1):
            print(f"  {i}. {err}")
        return 1

    print("\n✅ [VERIFY PASSED] 所有架构红线、JSON 字段卡扣、单位规范与改动日志校验全部通过！")
    return 0


if __name__ == "__main__":
    sys.exit(main())
