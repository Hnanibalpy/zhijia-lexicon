# 词条 Schema v0.5

每个词条一个 YAML 文件，路径 `terms/<id>.yaml`，`<id>` 用小写英文短横线命名。

## 字段定义

```yaml
id: noa                      # 全局唯一，同文件名
term: NOA                    # 词条主名（通用名，不用品牌营销名）
aliases:                     # 同义词，中英文分列
  zh: [导航辅助驾驶, 领航辅助]   # 中文同义词/俗称
  en: [Navigate on Autopilot]  # 英文同义词/全称
category: nav-assist         # 分类，见下方枚举
domain: 市场                 # 一级分类：标准 | 市场（见下方说明）

std_definition:              # 标准定义列表：只放标准/法规原文口径
  - std: "GB 47955-2026"     # 标准/法规编号+版本
    clause: "3.1"            # 条款号，可核查是底线
    text: "……"             # 定义原文口径
    note: "……"             # 可选：跨标准差异、状态等说明
  # 同一术语在多个标准中定义不一致时，逐条列出并注明差异——
  # 跨标准定义对齐是本库的核心场景
  # 无标准定义的词：std_definition: []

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

versions:                    # 代际版本（可选）：有版本号迭代的商品名族专用，一条记录两个路由
  - id: ads-huawei-4         # 版本 slug，全局唯一（= 独立页路由 wiki/ads-huawei-4.md 的文件名）
    name: 乾崑 ADS 4          # 版本名（官方口径）
    released: "2025-04"      # 发布时间，粒度到月；未知写 null
    page: true               # true=生成独立页；false=只在族页版本表留一行
    upgrades:                # 本版升级要点，只写可核实事实；无据不填
      - "……"
    source: "……"            # upgrades 的来源：官方资料/发布活动，媒体口径须注明
    note: "……"              # 可选：缺失说明等

schemes:                     # 方案档位（可选）：同一代际内的配置分档，不是版本，不单独成页
  - id: ads-huawei-5-pro      # 方案 slug，全局唯一
    name: 乾崑 ADS Pro         # 方案名（官方口径）
    version: ads-huawei-5     # 仅内部归档：决定该方案出现在哪一代版本页；族页「方案档位」表不显示所属版本
    note: "媒体称 ADS 5 Pro；华境 S 五座版首搭"  # 可选：媒体别名、首发车型等

confused_with: [ads]         # 易混淆词条 id（渲染站点时生成超链接）
related: [odd, ddt]          # 相关词条 id（同上）
```

## versions 字段规则

- 仅用于**有代际迭代的品牌/系统词条**（如 乾崑 ADS 2.0 → 3.0 → 4 → 5）；`version_of` 隐含指向所属词条，不另写。
- 版本不是独立词条，不单独建 `terms/*.yaml`；由 `scripts/build_wiki.py` 从 `versions` 生成。
- `oem_mappings` 的行可用 `version: <版本 id>` 标注该车型对应哪个版本，族页版本表的“搭载”与版本页“搭载”由它反查生成，不在别处重复写。
- 版本发布/首秀事件从 `evolution` 迁入 `versions.released`，`evolution` 只留族级事件（首次亮相、品牌升级、品牌线拆分）。
- `page: true` 门槛：≥3 条可引来源 + 至少一项本版独有字段；否则 `page: false`，只在族页留摘要。
- 方案名/配置档位（如 ADS 5 Pro、ADS Max、ADS SE、ADS Ultra）**不是版本**，不进 `versions`；统一收进族级 `schemes`，用 `version` 挂到所属代际。
- `schemes[].version` 必须指向存在的版本 id；族页渲染「方案档位」表，版本页只显示属于该代的方案。
- `oem_mappings` 的行可用 `scheme: <方案 id>` 标注具体方案档位（如华境 S 五座版 → ADS 5 Pro）。
- `upgrades` 写"这一版比上一版改了什么"，不写族级定位、不写评价。

## domain 一级分类

- `标准`：有标准或法规文本定义的词（含强制性国标、推荐性国标、ISO、UN 法规——来源层级在 std 编号中体现）
- `市场`：无标准定义的词（车企商品名、行业惯用词、营销造词）

## category 枚举

- `nav-assist` 领航辅助及车企智驾商品名、功能词
- `core-concept` 核心概念（分级、ODD、DDT 等）
- `regulation` 法规/标准/政策相关
- `algorithm` 技术路线与算法词（端到端、世界模型等）

## 收录标准

**收录**（满足其一）：有量产车搭载的功能对应词 / 已进入标准或法规文本的词 / 行业媒体与工程圈高频通用的词。
**不收录**：无实车、无下文的发布会一次性用词。

## 写作纪律

- `std_definition` 只放标准/法规原文口径，禁止自撰；跨标准定义不一致时逐条列出，不和稀泥
- `industry_usage` 只陈述可核实的客观事实（谁在用、什么含义、与标准义的偏差是什么），禁止评价性、倾向性表述
- 不涉及营销侧内容
- 所有事实性表述须能指回来源（标准条款 / 官方资料 / 公开报道）
- 征求意见稿来源的定义须在 regulation.note 标注状态，报批稿发布后复核
