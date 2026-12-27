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


def render_versions(t):
    """族页「版本」区块：一条 versions 记录汇总成表；page: true 的版本链到独立页。"""
    vers = t.get("versions") or []
    if not vers:
        return []
    out = ["## 版本", "", "| 版本 | 发布时间 | 升级要点 | 搭载 |", "|---|---|---|---|"]
    for v in vers:
        ups = v.get("upgrades") or []
        if ups:
            first = ups[0] if len(ups[0]) <= 30 else ups[0][:29] + "…"
            brief = first + (f"（共 {len(ups)} 项）" if len(ups) > 1 else "")
        else:
            brief = v.get("note") or "待补"
        brief = brief.replace("|", "｜")
        carriers = [m.get("name", "") for m in (t.get("oem_mappings") or [])
                    if m.get("version") == v.get("id")]
        name = v["name"]
        if v.get("page"):
            name = f"**[{name}]({v['id']}.md)**"
        out.append(
            f"| {name} | {v.get('released') or '—'} | {brief} | {'、'.join(carriers) or '—'} |"
        )
    out.append("")
    return out


def render_schemes(t):
    """族页「方案档位」区块：方案名≠版本，挂到所属代际；方案不单独成页。"""
    schemes = t.get("schemes") or []
    if not schemes:
        return []
    vmap = {v["id"]: v for v in (t.get("versions") or [])}
    out = ["## 方案档位", "", "| 方案 | 所属版本 | 说明 |", "|---|---|---|"]
    for s in schemes:
        v = vmap.get(s.get("version"))
        if v is None:
            vlabel = s.get("version") or "—"
        elif v.get("page"):
            vlabel = f"[{v['name']}]({v['id']}.md)"
        else:
            vlabel = v["name"]
        note = (s.get("note") or "—").replace("|", "｜")
        out.append(f"| {s['name']} | {vlabel} | {note} |")
    out.append("")
    return out


def render_version_page(t, v):
    """独立版本页：同族切换 + 升级要点 + 来源 + 搭载车型（由 oem_mappings.version 反查）。"""
    vers = t.get("versions") or []
    out = [f"# {v['name']}", ""]
    short = v["name"].replace(t["term"], "").strip() or v["name"]
    out.append(f"> 术语族：[{t['term']}]({t['id']}.md) › {short} · {v.get('released') or '发布时间待补'}")
    siblings = []
    for u in vers:
        if u.get("id") == v.get("id"):
            siblings.append(f"**{u['name']}**")
        elif u.get("page"):
            siblings.append(f"[{u['name']}]({u['id']}.md)")
        else:
            siblings.append(u["name"])
    if siblings:
        out.append("> 同族版本：" + " · ".join(siblings))
    out.append("")

    out.append("## 升级要点")
    out.append("")
    ups = v.get("upgrades") or []
    if ups:
        for u in ups:
            out.append(f"- {clean(u)}")
        out.append("")
    else:
        out.append("暂无升级要点记录。")
        out.append("")
    if v.get("note"):
        out.append(f"> {v['note']}")
        out.append("")
    if v.get("source"):
        out.append(f"来源：{clean(v['source'])}")
        out.append("")

    schemes = [s for s in (t.get("schemes") or []) if s.get("version") == v.get("id")]
    if schemes:
        out.append("## 方案档位")
        out.append("")
        out.append("| 方案 | 说明 |")
        out.append("|---|---|")
        for s in schemes:
            out.append(f"| {s['name']} | {(s.get('note') or '—').replace('|', '｜')} |")
        out.append("")

    carriers = [m for m in (t.get("oem_mappings") or []) if m.get("version") == v.get("id")]
    out.append("## 搭载")
    out.append("")
    if carriers:
        out.append("| 品牌 | 商品名 | 备注 |")
        out.append("|---|---|---|")
        for m in carriers:
            out.append(f"| {m.get('brand','')} | {m.get('name','')} | {m.get('note','')} |")
    else:
        out.append("暂无收录搭载车型。")
    out.append("")
    return "\n".join(out)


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

    out.extend(render_versions(t))
    out.extend(render_schemes(t))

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

    out.append("")
    return "\n".join(out)


def main():
    terms = load_terms()
    os.makedirs(WIKI, exist_ok=True)
    vpages = 0
    for t in terms.values():
        with open(os.path.join(WIKI, f"{t['id']}.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(render(t, terms))
        for v in t.get("versions") or []:
            if v.get("page"):
                with open(os.path.join(WIKI, f"{v['id']}.md"), "w", encoding="utf-8", newline="\n") as f:
                    f.write(render_version_page(t, v))
                vpages += 1
    print(f"wiki/ 已生成 {len(terms)} 词条页 + {vpages} 版本页")


if __name__ == "__main__":
    main()
