# 绘图工具与可选技能协作

本技能可以独立提供业务梳理、图面规范及跨图复核指导。绘图采用当前环境可用的语义图元编辑器，保留文字、图形和绑定连线，交付可编辑源图与预览。

若已合法安装 `flowchart-drawing`，可结合其构件、接线、预览和检查能力。只在实际存在时读取该技能及需要的参考资料，不依赖开发者电脑上的目录或软件路径。

业务泳道模式采用黑白单线与普通单层操作框；制造作业和物料流程采用其各自适用规范。已核验的上游是 [JoJo-LeanDigitalization/manufacturing-flowchart-skill](https://github.com/JoJo-LeanDigitalization/manufacturing-flowchart-skill)，固定提交为 `ed84b7d9c08b071b29856f4175a0a9734e92702c`。上游原始技能及验证脚本采用 Apache License 2.0。

本技能已纳入[改编后的绘制与验证方法](reusable-drawing-methods.md)和[原样保留的连线比较脚本](../scripts/compare-connections.py)，随附[许可证](../third_party/manufacturing-flowchart-skill/LICENSE)、[上游第三方声明](../third_party/manufacturing-flowchart-skill/THIRD_PARTY_NOTICES.md)与[来源清单](../third_party/manufacturing-flowchart-skill/provenance.json)。这些文件随技能安装，不依赖仓库外部目录。脚本使用 Python 标准库，可独立比较保存前后的图册；没有纳入依赖配套软件的布局审计脚本、离线编辑器、图标库或构件库。

工具缺失时选择可用替代方案，并如实说明没有执行的检查。不得把静态结构检查当作真实渲染、把图面检查当作业务逻辑正确，也不得声称已经验证真实业务系统。

## 统一入口与跨会话规则

业务流程图、主流程图和子流程图也属于本技能的使用范围。原流程图入口存在时保留其工具能力，并关联本技能的[流程层次与节点措辞](process-levels-and-wording.md)。跨会话规则需要写入当前工具的用户级指令，方法见仓库的全局流程图规则文档；仅上传仓库不会自动改变其他设备。
