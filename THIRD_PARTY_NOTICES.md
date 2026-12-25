# 第三方使用声明与修改范围

## 制造业务流程图技能

作者标注：jojo。上游维护者：JoJo-LeanDigitalization。

来源：[manufacturing-flowchart-skill](https://github.com/JoJo-LeanDigitalization/manufacturing-flowchart-skill)。核验固定提交：`ed84b7d9c08b071b29856f4175a0a9734e92702c`。许可证：Apache License 2.0。

本仓库复用范围：

| 本仓库文件或内容 | 上游来源及处理 |
|---|---|
| `skills/business-swimlane-diagram/scripts/compare-connections.py` | 来自上游同名脚本，内容未修改，仅改变打包位置。 |
| `skills/business-swimlane-diagram/references/reusable-drawing-methods.md` | 根据上游技能入口、业务规划、业务与图面复核、跨系统回执与重试说明改编。删去制造专用图元要求，改用业务泳道的完整表述与适用边界，并接入本项目的拆图规则。该文件标明采用 Apache License 2.0。 |
| 业务对象追踪、条件走读、接线、预览和可编辑性检查方法 | 在本项目技能说明和检查清单中整合、改编；具体借鉴与项目新增的边界见 [README](README.md#来源许可证与借鉴范围)。不把这些上游原则声称为本项目独创。 |

随包保留[上游许可证全文](skills/business-swimlane-diagram/third_party/manufacturing-flowchart-skill/LICENSE)及[上游第三方声明原文](skills/business-swimlane-diagram/third_party/manufacturing-flowchart-skill/THIRD_PARTY_NOTICES.md)，原文未修改。上游没有单独名为 `NOTICE` 的文件；已有第三方声明一并保留，完整来源校验值见[来源清单](skills/business-swimlane-diagram/third_party/manufacturing-flowchart-skill/provenance.json)。

上游声明中提及的离线编辑器及其依赖、图标库、构件库和制造示例没有随本仓库分发；保留该声明不表示扩大任何组件原有的许可范围。

## 本地整理内容

业务泳道图技能由本地需求讨论和修订逐步形成，未查到独立的第三方 GitHub 上游或独立许可证。本仓库为这些本地创作部分尚未单独声明许可证；本文件只说明第三方归属与已标明的许可，不为整个仓库另行授予统一许可证，也不限制第三方原许可已授予的权利。

主图与子流程拆分、普通单层框、跨图恢复点及饮食服务审核与发送细化规则的边界，见 [README](README.md#本项目新增或针对业务细化的规则)。
