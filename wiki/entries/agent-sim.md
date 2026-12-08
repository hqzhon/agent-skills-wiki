# agent-sim（在 Linux 上给 agent 跑 iOS 模拟器）

**Tags:** ios, simulator, testing, mcp, linux, skill
**Source:** [@sketch942001](https://x.com/sketch942001/status/2128794663226310742) · 2026-12-04 18:12（Asia/Shanghai）
**Engagement:** 介绍帖 2 赞 / 1 收藏；仓库 [Developing-Gamer/agent-sim](https://github.com/Developing-Gamer/agent-sim) 现 687★，Apache-2.0。技能在 `skills/agent-sim/SKILL.md`，另提供 MCP。

## When to use
要在 **x86-64 Linux**（不是 Mac）上让 agent 安装、点击、输入并读取 iOS 应用界面时用：跑 UI 测试、复现 bug、看屏幕，而不必准备 Mac mini 或 macOS CI。机器需要已安装 agent-sim，并完成一次性的 Apple iOS runtime 解包。项目仍偏早期，仓库有 `KNOWN_ISSUES.md`；图形是 CPU 渲染，适合功能向 UI 自动化，不适合硬件加速的 3D 性能剖析。

## What it does
在 [x86Sim](https://github.com/x86sim/x86sim) 之上做 agent 编排层：CLI + MCP，工具包括 `snapshot`（把屏幕读成带元素 ID 和坐标的结构化文本）、`tap` / `type` / `scroll` / `swipe`、安装 `.ipa` 或模拟器 `.app`、启动/结束应用等。操作会返回更新后的界面。也可经 SSH 把 MCP 接到另一台机器上的编码 agent。README 建议 Ubuntu 24.04、8+ CPU、16 GB 内存、约 60 GB 磁盘；`agent-sim setup` 约半小时，会下载约 8 GB 的 Apple iOS runtime。

## Recipe / links
- 仓库：https://github.com/Developing-Gamer/agent-sim（687★，Apache-2.0）
- 技能：https://github.com/Developing-Gamer/agent-sim/blob/main/skills/agent-sim/SKILL.md
- 安装（x86-64 Linux）：
  ```sh
  curl -fsSL https://raw.githubusercontent.com/Developing-Gamer/agent-sim/main/install.sh | bash
  agent-sim setup
  agent-sim up
  agent-sim snapshot
  ```
- MCP 示例：`claude mcp add agent-sim -- agent-sim mcp`

## Why it made the cut
有可加载 `SKILL.md` 和 MCP，仓库星数高，场景（Linux 上做 iOS UI 自动化）非常具体。介绍帖互动一般，按仓库信号收录。使用前要接受体积大、准备时间长，以及 Apple runtime 的许可与合规要求。
