# 词条 Schema v0.1

每个词条一个 YAML 文件，路径 `terms/<id>.yaml`，`<id>` 用小写英文短横线命名。

## 字段定义

```yaml
id: noa                      # 全局唯一，同文件名
term: NOA                    # 词条主名（通用名，不用品牌营销名）
aliases: [导航辅助驾驶, 领航辅助]   # 也叫：同义词/中文俗称
category: nav-assist         # 分类，见下方枚举
status: verified             # 状态机，见下方
last_reviewed: 2026-11-25    # 最近人工审核日期

std_definition:              # 标准定义：只放标准/法规原文口径，禁止自撰
  text: "……"               # 无标准定义则整个字段留空，写 industry_usage 并标 status: draft
  sources:
    - std: "SAE J3016:2021"  # 标准编号+版本
      clause: "3.x"          # 条款号，可核查是底线

industry_usage: "……"         # 行业惯用义：圈子里实际怎么用，含与标准义的偏差
marketing_note: "……"         # 可选：营销话术中的变形/夸大点（祛魅核心字段）

oem_mappings:                # 车企映射：该通用概念在各家的商品名
  - brand: 小鹏
    name: NGP / XNGP
    note: "城市版为 XNGP"

regulation:                  # 法规状态
  in_regulation: false       # 该词是否已进入法规/强标文本
  note: "……"

confused_with: [ngp]         # 易混淆词条 id
related: [odd, ddt]          # 相关词条 id
```

## category 枚举

- `nav-assist` 领航辅助及车企智驾商品名
- `core-concept` 核心概念（分级、ODD、DDT 等）
- `regulation` 法规/宣传规范相关
- `sensor-hardware` 传感器与硬件（暂未启用，v0.2 扩）
- `algorithm` 算法与技术路线（暂未启用，v0.2 扩）

## 状态机

| status | 含义 | 使用场景 |
|---|---|---|
| `draft` | 待考，无标准依据，仅有惯用观察 | 新收录、来源不足 |
| `verified` | 已核实，有标准条款或厂商官方资料支撑 | 默认目标态 |
| `contested` | 有争议，词本身或定义存在多方分歧 | 营销造词、分级擦边词，须写明争议双方依据 |
| `deprecated` | 已弃用/改名 | 保留词条并指向继任词，不删除（历史是数据） |

## 收录与枪毙标准

**收录**（满足其一）：有量产车搭载的功能对应词 / 已进入标准或法规文本的词 / 行业媒体与工程圈高频通用的词。
**枪毙**：纯一次性 campaign 词、无实车无下文的发布会词。被枪毙词进 `inbox/rejected.md` 并注明理由——"枪毙清单"本身是内容资产。
