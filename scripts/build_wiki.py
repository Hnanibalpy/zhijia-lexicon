#!/usr/bin/env python3
"""从 terms/*.yaml 生成 wiki/<id>.md 阅读页（一词一页，页间超链接）。

用法：python scripts/build_wiki.py
wiki/ 目录下所有 .md 均由本脚本生成，禁止手改；内容改动请改 terms/*.yaml 后重跑。
"""
import glob
import os
import re

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = os.path.join(ROOT, "wiki")

CATEGORY_LABEL = {
    "regulation": "法规与标准",
    "core-concept": "核心概念",
    "nav-assist": "功能与商品名",
    "algorithm": "技术路线",
}


def clean(text):
    """YAML 折行文本 -> 单段 Markdown。"""
    return re.sub(r"\s*\n\s*", " ", (text or "").strip())


def load_terms():
    terms = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "terms", "*.yaml"))):
        with open(path, encoding="utf-8") as f:
            d = yaml.safe_load(f)
        terms[d["id"]] = d
    return terms


def link(terms, tid):
    t = terms.get(tid)
    label = t["term"] if t else tid
    return f"[{label}]({tid}.md)"


def render(t, terms):
    a = t.get("aliases") or {}
    zh, en = a.get("zh") or [], a.get("en") or []
    out = []
    out.append(f"# {t['term']}")
    out.append("")
    out.append(
        f"> {t.get('domain', '')}名词 · {CATEGORY_LABEL.get(t.get('category', ''), t.get('category', ''))}"
    )
    aka = []
    if zh:
        aka.append("、".join(zh))
    if en:
        aka.append("英文：" + "、".join(en))
    if aka:
        out.append("> 其他名称：" + "；".join(aka))
    out.append("")

    std = t.get("std_definition") or []
    if std:
        out.append("## 标准定义")
        out.append("")
        for s in std:
            head = f"**{s['std']}**"
            if s.get("clause"):
                head += f"（{s['clause']}）"
            out.append(head)
            out.append("")
            out.append("> " + clean(s.get("text", "")))
            if s.get("note"):
                out.append(f"> *{s['note']}*")
            out.append("")
    else:
        out.append("## 标准定义")
        out.append("")
        out.append("暂无标准或法规文本定义。")
        out.append("")

    if t.get("industry_usage"):
        out.append("## 行业惯用")
        out.append("")
        out.append(clean(t["industry_usage"]))
        out.append("")

    oems = t.get("oem_mappings") or []
    if oems:
        out.append("## 车企映射")
        out.append("")
        out.append("| 品牌 | 商品名 | 备注 |")
        out.append("|---|---|---|")
        for m in oems:
            out.append(f"| {m.get('brand','')} | {m.get('name','')} | {m.get('note','')} |")
        out.append("")

    reg = t.get("regulation") or {}
    if reg:
        out.append("## 法规状态")
        out.append("")
        out.append("已进入法规/强标文本：" + ("是" if reg.get("in_regulation") else "否"))
        if reg.get("note"):
            out.append("")
            out.append(clean(reg["note"]))
        out.append("")

    evo = t.get("evolution") or []
    if evo:
        out.append("## 演进")
        out.append("")
        out.append("| 时间 | 事件 |")
        out.append("|---|---|")
        for e in evo:
            out.append(f"| {e.get('date','')} | {e.get('event','')} |")
        out.append("")

    rel = t.get("related") or []
    con = t.get("confused_with") or []
    if rel or con:
        out.append("## 相关词条")
        out.append("")
        if con:
            out.append("**易混淆**：" + "、".join(link(terms, x) for x in con))
            out.append("")
        if rel:
            out.append("**相关**：" + "、".join(link(terms, x) for x in rel))
            out.append("")

    out.append("---")
    out.append(f"<sub>数据来源：[terms/{t['id']}.yaml](../terms/{t['id']}.yaml) · 本页由 scripts/build_wiki.py 自动生成</sub>")
    out.append("")
    return "\n".join(out)


def main():
    terms = load_terms()
    os.makedirs(WIKI, exist_ok=True)
    for t in terms.values():
        with open(os.path.join(WIKI, f"{t['id']}.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(render(t, terms))
    print(f"wiki/ 已生成 {len(terms)} 页")


if __name__ == "__main__":
    main()
