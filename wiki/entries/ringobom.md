# ringobom（扫描 macOS 应用、开发锁文件与 AI Agent Skills / MCP 配置的只读 Rust SBOM CLI）

**Tags:** security, macos, sbom, rust, cli, mcp, inventory, mit, tool
**Source:** [@techiee0suw](https://x.com/techiee0suw/status/2135700697823781345) · 2026-12-23 19:35（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [phine-apps/ringobom](https://github.com/phine-apps/ringobom)（MIT）。

## When to use
在 macOS 上同时使用多个 Coding Agents、MCP Server 与第三方 Agent Skills，希望一键只读盘点本机所有已装技能、MCP 配置、LaunchAgents 与开发锁文件，找出未锁版本工具和安全盲区时使用。

## What it does
- **一站式只读工作站快照**：以纯只读 Rust CLI 扫描 macOS 应用、Homebrew 软件包、LaunchAgents、项目依赖锁文件以及 AI Agent / MCP 配置文件。
- **支持 CycloneDX / BOM 输出**：将分散在各处的 Agent 技能与本机工具汇总为结构化物料清单（BOM），便于版本比对与安全审计。
- **暴露未锁版本与隐蔽风险**：帮助开发者快速发现未固定版本的 MCP/Skill 工具和异常自启项。

## Recipe / links
- Repo: https://github.com/phine-apps/ringobom（MIT）

## Why it made the cut
把传统软件供应链的 SBOM 理念直接延伸到 macOS AI Agent / MCP / Skills 工作站盘点，纯只读、MIT 开源，是排查本机 Agent 攻击面的实用基础设施。
