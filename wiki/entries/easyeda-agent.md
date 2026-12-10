# easyeda-agent（嘉立创 EDA 专业版：数据手册建库 / 原理图 / PCB 布局布线 / 检查导出）

**Tags:** eda, pcb, schematic, easyeda, jlc, electronics, hardware, cli, mcp, chinese, skill
**Source:** [@hsianghui](https://x.com/hsianghui/status/2130682524406047087) · 2026-12-09 23:14（Asia/Shanghai）
**Engagement:** 介绍帖 4 赞 / 2 收藏；仓库 [zhoushoujianwork/easyeda-agent](https://github.com/zhoushoujianwork/easyeda-agent) 1,472★，MIT（从 Easy_EDA_PCB_Beautify 移植的 `extension/src/beautify/` 保留 Apache-2.0），最近推送 2026-12-09 23:45（Asia/Shanghai）。

## When to use
在嘉立创 EDA 专业版（EasyEDA Pro，目标 V4，建议 V4.1.60 或更新的 V4）里，让 agent 依据需求和真实器件数据做原理图、布局布线 PCB、跑 DRC 并导出制造文件时。也用于按数据手册建符号 / 封装 / 器件库，或复用已有电路模块。

## What it does
通过 EasyEDA Pro 官方 `eda.*` 接口，把 Go CLI + 本地 daemon、连接器扩展、Agent Skill 和本地 stdio MCP 接到一起。动作使用类型化输入和结构化回读，agent 能核对真实器件、引脚、网络、几何、DRC 结果和保存状态。

- 数据手册建库：按文档里的引脚 / 封装数据建 Symbol、Footprint、Device，校验证据和引脚到焊盘的对应。
- 原理图：选型、规范化引脚 / 网络数据、模块组合、摆放、连线、回读检查。
- PCB：按模块摆放、板框、禁布区、遵守规则的短走线、过孔、铺铜和丝印调整。
- 检查与交付：连通性和几何检查、官方 DRC、BOM、网表、制造导出、审计日志和显式保存。
- 工作循环（SKILL.md）：明确约束 → `easyeda health` 确认窗口和工程 → 保留原始快照并核实库身份 → 在源副本里生成候选 → 先 dry-run 再写入 → 回读对账 → 稳定检查点显式保存。

限制（README）：密集板的迷宫布线要借助外部 Freerouting；扩展 API 没有可编程撤销；介质厚度、Er、铜厚无法完整读取，不支持自动受控阻抗审批；软件检查不代表实物、装配或制造验收。配套的 EdaDesk Desktop 是另一款闭源产品。

## Recipe / links
- Repo: https://github.com/zhoushoujianwork/easyeda-agent
- 技能：`.agents/skills/easyeda-agent/SKILL.md`（另有 easyeda-repo-lookup、easyeda-repo-maintain）
- 安装 CLI 和 Skill（README，macOS / Linux）：
  ```bash
  curl -fsSL https://raw.githubusercontent.com/zhoushoujianwork/easyeda-agent/main/install.sh | bash
  ```
  Windows PowerShell：`irm https://raw.githubusercontent.com/zhoushoujianwork/easyeda-agent/main/install.ps1 | iex`
- 在 EasyEDA Pro 扩展管理器里装 EDA Agent Connector，打开 **Settings → Allow external interaction**，再运行 `easyeda health`。

## Why it made the cut
面向具体 EDA 工具的可加载技能，SKILL.md 把工作循环、回读对账和「未知不能当作空」写得很细，并明确列出限制。1,472★、MIT，CLI / Skill / MCP 三种接入都有文档。与 kicad-happy（KiCad 审查）互补：这条是在 EasyEDA Pro 里直接画和改。
