#!/usr/bin/env python3
"""从 terms/*.yaml 生成 README.md 的词条总览区块。

用法：python scripts/build_readme.py
README 中 <!-- TERMS:BEGIN --> 与 <!-- TERMS:END --> 之间的内容由本脚本重写，
其余部分手工维护。词条增改后重跑一次即可。
"""
import glob
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")

BEGIN = "<!-- TERMS:BEGIN -->"
END = "<!-- TERMS:END -->"

CATEGORY_ORDER = ["regulation", "core-concept", "nav-assist", "algorithm"]
CATEGORY_LABEL = {
    "regulation": "法规与标准",
    "core-concept": "核心概念",
    "nav-assist": "功能与商品名",
    "algorithm": "技术路线",
}


def first_sentence(text: str) -> str:
    """取 industry_usage 首句作为一句话说明。"""
    if not text:
        return ""
    text = re.sub(r"\s+", "", text)
    m = re.split(r"(?<=。)", text, maxsplit=1)
    s = m[0]
    return s if len(s) <= 60 else s[:57] + "..."


def load_terms():
    terms = []
    for path in sorted(glob.glob(os.path.join(ROOT, "terms", "*.yaml"))):
        with open(path, encoding="utf-8") as f:
            d = yaml.safe_load(f)
        terms.append(d)
    return terms


def render_table(terms) -> str:
    lines = ["| 词条 | 其他名称 | 描述 |", "|---|---|---|"]
    for t in terms:
        aliases = (t.get("aliases") or {})
        aka = "、".join((aliases.get("zh") or [])[:3])
        cell_term = f"[{t['term']}](./terms/{t['id']}.yaml)"
        lines.append(f"| {cell_term} | {aka} | {first_sentence(t.get('industry_usage', ''))} |")
    return "\n".join(lines)


def build_block(terms) -> str:
    out = ["## 词条总览", ""]
    total = len(terms)
    std = [t for t in terms if t.get("domain") == "标准"]
    mkt = [t for t in terms if t.get("domain") != "标准"]
    out.append(f"共 **{total}** 个词条：标准名词 {len(std)} · 市场名词 {len(mkt)}")
    out.append("")
    for label, group in (("标准名词", std), ("市场名词", mkt)):
        out.append(f"### {label}（{len(group)}）")
        out.append("")
        for cat in CATEGORY_ORDER:
            sub = [t for t in group if t.get("category") == cat]
            if not sub:
                continue
            out.append(f"**{CATEGORY_LABEL[cat]}**")
            out.append("")
            out.append(render_table(sub))
            out.append("")
    return "\n".join(out).rstrip() + "\n"


def main():
    with open(README, encoding="utf-8") as f:
        readme = f.read()
    if BEGIN not in readme or END not in readme:
        sys.exit("README 中缺少 TERMS:BEGIN/END 标记")
    block = BEGIN + "\n\n" + build_block(load_terms()) + "\n" + END
    new = re.sub(
        re.escape(BEGIN) + r".*?" + re.escape(END),
        lambda _: block,
        readme,
        flags=re.S,
    )
    with open(README, "w", encoding="utf-8", newline="\n") as f:
        f.write(new)
    print("README 词条总览已更新")


if __name__ == "__main__":
    main()
