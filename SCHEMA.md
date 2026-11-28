# 词条 Schema v0.2

每个词条一个 YAML 文件，路径 `terms/<id>.yaml`，`<id>` 用小写英文短横线命名。

## 字段定义

```yaml
id: noa                      # 全局唯一，同文件名
term: NOA                    # 词条主名（通用名，不用品牌营销名）
aliases:                     # 同义词，中英文分列
  zh: [导航辅助驾驶, 领航辅助]   # 中文同义词/俗称
  en: [Navigate on Autopilot]  # 英文同义词/全称
category: nav-assist         # 分类，见下方枚举

std_definition:              # 标准定义：只放标准/法规原文口径
  text: "……"               # 无标准定义则 text 留空、sources 留空
  sources:
    - std: "SAE J3016:2021"
      clause: "3.x"          # 条款号，可核查是底线

industry_usage: "……"         # 行业惯用义：只陈述客观事实，不评价、不带倾向

oem_mappings:                # 车企映射：该通用概念在各家的商品名
  - brand: 小鹏
    name: NGP / XNGP
    note: "城市版为 XNGP"

regulation:                  # 法规状态
  in_regulation: false       # 该词是否已进入法规/强标文本
  note: "……"               # 只引法规原文与官方表述，不解读立场

evolution:                   # 名词与含义的演进（可选，无据不编）
  - date: "2021-08"          # 时间点，粒度到月或年
    event: "……"            # 该时间点的命名/含义/法规状态变化，须有公开来源

confused_with: [ads]         # 易混淆词条 id
related: [odd, ddt]          # 相关词条 id
```

## category 枚举

- `nav-assist` 领航辅助及车企智驾商品名
- `core-concept` 核心概念（分级、ODD、DDT 等）
- `regulation` 法规/宣传规范相关

## 收录标准

**收录**（满足其一）：有量产车搭载的功能对应词 / 已进入标准或法规文本的词 / 行业媒体与工程圈高频通用的词。
**不收录**：无实车、无下文的发布会一次性用词。

## 写作纪律

- `std_definition` 只放标准/法规原文口径，禁止自撰
- `industry_usage` 只陈述可核实的客观事实（谁在用、什么含义、与标准义的偏差是什么），禁止评价性、倾向性表述
- 不涉及营销侧内容
- 所有事实性表述须能指回来源（标准条款 / 官方资料 / 公开报道）
