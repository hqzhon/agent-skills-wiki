# Origin Pro MCP Skill（Windows COM 直连 OriginLab OriginPro 科研绘图的 23 工具 MCP + Skill）

**Tags:** science, research, plotting, originpro, mcp, windows, com, claude-code, codex, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2135410519158952037)（安装回复：[2135410550406590847](https://x.com/CommunismHaruh1/status/2135410550406590847)）· 2026-12-23 00:21（Asia/Shanghai）
**Engagement:** ❤️73 🔁10 🔖66。仓库 [leima-max/origin-pro-mcp-skill](https://github.com/leima-max/origin-pro-mcp-skill)（原帖报告 244★）。

## When to use
在 Windows 上使用 OriginLab OriginPro 处理实验数据，希望让 Claude Code 或 Codex 直接通过 COM 接口建工作簿、导入 CSV、做曲线拟合、执行 LabTalk 并导出期刊级科研图表时加载。

## What it does
- **原生 COM 自动化（`Origin.ApplicationSI`）**：提供 23 个 MCP 工具覆盖项目管理、工作表读写、数值 CSV 导入、散点/折线/柱状/直方/箱线图绘制、发表级样式调整、曲线拟合、LabTalk 执行与图表导出。
- **开箱即用 Skill 包**：仓库根目录自带中英双语 `SKILL.md`，并已做去敏清洗（无个人密钥或本机硬编码路径）。

## Recipe / links
- Repo: https://github.com/leima-max/origin-pro-mcp-skill（含 `SKILL.md`）
- 安装：`git clone https://github.com/leima-max/origin-pro-mcp-skill && cd origin-pro-mcp-skill && python -m pip install -e .`，按 README 配置 `origin-pro` MCP Server 并启动 OriginPro。

## Why it made the cut
把科研人员高频依赖但难以自动化的桌面软件 OriginPro 封装为标准 MCP + `SKILL.md`，覆盖从数据导入到曲线拟合与期刊出图的完整闭环。
