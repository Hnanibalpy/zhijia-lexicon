<div align="center">

# 智驾术语对齐库

**智驾名词层出不穷、鱼龙混杂——本库做一件事：澄清与对齐。**

[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC_BY--SA_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![词条数](https://img.shields.io/badge/词条-21-blue.svg)](./terms)
[![状态](https://img.shields.io/badge/状态-持续收录-green.svg)](./inbox)

车企营销名词 ↔ 通用能力 ↔ 法规等级 · 三方对齐

</div>

---

## 这是什么

智能驾驶行业的话语体系正在失控：同一个领航辅助功能，小鹏叫 NGP、华为叫 NCA、蔚来叫 NOP、极氪叫 NZP；"L2.9"这类虚构分级在发布会横行；"自动驾驶"在广告法语境下是高危禁词。

本库以**一词一文件**的结构化数据（YAML）收录智驾名词，每个词条回答四个问题：

1. **标准怎么说**（SAE J3016 / GB/T 40429 条款号，可核查）
2. **行业实际怎么用**（含与标准义的偏差）
3. **车企管它叫什么**（营销名 ↔ 通用能力映射）
4. **法规什么态度**（是否进入法规文本、宣传合规边界）

## 收录原则

- **可核查是底线**：没有标准条款或官方资料支撑的定义，标 `draft`（待考）
- **营销造词直接标 `contested`**：写明争议双方依据，不和稀泥
- **弃用词不删除**：标 `deprecated` 并指向继任词，历史是数据
- **枪毙也是内容**：被判定为营销噪音的词记入 [inbox/rejected.md](./inbox/rejected.md) 并注明理由

## 精选词条

| 词条 | 看点 |
|---|---|
| [NOA](./terms/noa.yaml) | 品类词源头，6 家车企换皮名对照 |
| [FSD](./terms/fsd.yaml) | 命名与实际等级差距最大的全球案例 |
| [L2.9](./terms/l29.yaml) | 无任何标准依据的营销造级，祛魅标杆 |
| [自动驾驶](./terms/autonomous-driving-term.yaml) | 广告法第 28 条适用，全行业最贵的词 |
| [组合驾驶辅助](./terms/combined-driving-assist.yaml) | 2027 强标实施后的唯一合规口径 |
| [ADS](./terms/ads.yaml) | 标准术语（L3+）与华为商品名撞名警示 |

完整目录见 [terms/](./terms)。

## 词条状态机

| 状态 | 含义 |
|---|---|
| `verified` | 有标准条款或官方资料支撑 |
| `draft` | 待考，仅有惯用观察 |
| `contested` | 有争议，已写明各方依据 |
| `deprecated` | 已弃用/改名，指向继任词 |

## 参与贡献

发现错误请提 Issue 或 PR，附上依据（标准条款号 / 官方链接）——没有依据的修改不合并。
收录流程与写作纪律见 [CONTRIBUTING.md](./CONTRIBUTING.md)，字段定义见 [SCHEMA.md](./SCHEMA.md)。

## License

[CC BY-SA 4.0](./LICENSE)：可自由转载与再创作，须署名并以相同协议共享。
