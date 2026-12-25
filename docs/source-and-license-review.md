# 两套技能的来源与许可证核验记录

核验日期：2026年12月25日，按协调世界时记录。

## 核验方式与结论边界

检查本机技能元数据、初始化与安装相关的可见执行记录，再读取 GitHub 原始仓库的固定提交、目录树、许可证及第三方声明；使用 Git 对象校验值比对未改动文件。公开记录只保留归纳结论、公开来源和校验值，不发布原始会话、私人目录或客户资料。

来源核验用于确认本次实际复用材料的归属，不代表穷尽互联网同名项目，也不把一次技能推荐当作已安装证据。

## 制造业务流程图技能

上游：[JoJo-LeanDigitalization/manufacturing-flowchart-skill](https://github.com/JoJo-LeanDigitalization/manufacturing-flowchart-skill)。作者字段：jojo。固定提交：[ed84b7d9c08b071b29856f4175a0a9734e92702c](https://github.com/JoJo-LeanDigitalization/manufacturing-flowchart-skill/commit/ed84b7d9c08b071b29856f4175a0a9734e92702c)。

核验依据如下：

1. 本地可见记录中存在该原始仓库的推荐与使用线索。
2. 本机技能名称、作者字段、目录及文件内容可与上游对应。
3. 下列五个未改动文件的 Git 对象校验值与固定提交一致，提供逐文件来源证据。

| 上游技能内路径 | 本机与上游一致的 Git 对象校验值 |
|---|---|
| `scripts/compare-connections.py` | `1d6dd04287ff4cc35d6d5ddbc4c0403f7b6a5dd6` |
| `scripts/audit-layout.cjs` | `3e0d3a4bcf879b3444c1e271c1bc41bc7189da20` |
| `references/plan.md` | `89becac9dffdd28788afa9dc473b9dede2e3d2a3` |
| `references/check.md` | `43534d3a59d826feaf65851fe145ce9ea718d8b4` |
| `references/receipt-and-retry.md` | `f515d07fb560b4d1ea110579f4b7d8ee9dfe01a1` |

本机技能入口后来经过定制，版本字段为 `1.11`；固定提交中的上游入口版本字段为 `1.9`。上述一致性只针对列出的文件，不表示本机整个技能包未经修改，也不把本地版本号当作上游发布标签。

## 许可证与分发处理

已读取[固定提交的许可证原文](https://github.com/JoJo-LeanDigitalization/manufacturing-flowchart-skill/blob/ed84b7d9c08b071b29856f4175a0a9734e92702c/LICENSE)及[第三方声明](https://github.com/JoJo-LeanDigitalization/manufacturing-flowchart-skill/blob/ed84b7d9c08b071b29856f4175a0a9734e92702c/THIRD_PARTY_NOTICES.md)，并非仅采用 GitHub 的许可证识别标签。第三方声明明确将原始技能及验证脚本列为 Apache License 2.0。许可证第四条列出再分发、修改标识及保留通知的要求；本仓库按所选复用范围保留原文并说明修改。

- 连线比较脚本：从固定提交复制，内容不改，仅调整所在目录；随技能独立安装。
- 绘制与验证方法：根据已读取的技能入口、业务规划、业务与图面复核、跨系统回执与重试说明改编，标明来源、许可和修改范围。
- 许可证及上游第三方声明：全文保留，文件校验值写入[来源清单](../skills/business-swimlane-diagram/third_party/manufacturing-flowchart-skill/provenance.json)。固定提交的目录树没有单独名为 `NOTICE` 的文件，已有第三方声明仍一并保留。
- 未纳入布局审计脚本：其配套执行环境没有随本技能提供，不能把“来源已核验”写成“已经能够独立运行”。
- 未打包上游离线编辑器、图标库、构件库或制造示例；上游声明涉及的其他组件保留其各自原有条款，不将整个发行包都解释为只有一种许可证。

具体保留与改编文件见[第三方使用声明](../THIRD_PARTY_NOTICES.md)。

## 业务泳道图技能

可见本地记录包含使用技能初始化工具创建 `business-swimlane-diagram`、写入自定规则、验证和安装的过程，后续又根据需求反复修订。因此它是本地整理创建的技能，并非已查证的第二套 GitHub 下载技能。

没有找到其独立的第三方 GitHub 原始仓库或历史独立许可证。本仓库是目前查到的首次公开发布位置。维护者现已明确选择将本项目新增和整理的技能规则、说明文档、验证代码，以及演示案例的可编辑源图与导出预览，采用 Apache License 2.0 发布，见根目录 [LICENSE](../LICENSE) 与 [NOTICE](../NOTICE)。这项新增许可选择与此前的来源核验结论分开记录；涉及制造业务流程图技能的借鉴继续单列并保留原有归属。

核验范围内另有其他流程图仓库的历史推荐，但没有足够证据把它们认定为这两套本机技能的来源。本次不从这些未核实项目复制内容，也不在致谢中误标为实际使用。

## 本次验证记录

- 核对所复制的三个文件与来源清单中的上游 Git 对象校验值。
- 使用完整四页饮食图册比较保存副本，核对没有预期外的接线变化。
- 在临时副本故意改变一条线的目标和线标，核对脚本会报告需要核实的变化。
- 检查技能元数据、相对引用、来源清单、案例页面与普通单层操作框。

这些是来源、打包与脚本行为检查；本次没有修改案例图，也没有重新执行真实企业微信和主动健康管理平台的业务验证。
