# OpenReadout（不装厂商软件读实验仪器文件）

**Tags:** science, lab, microscopy, mcp, cli, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2128688116131397886) · 2026-12-04 11:09（Asia/Shanghai）
**Engagement:** 介绍帖 2 赞 / 2 收藏 / 2 转；仓库 [openreadout/openreadout](https://github.com/openreadout/openreadout) 现 17★ / 3 forks，MIT OR Apache-2.0。2026-10-02 建仓，2026-12-03 仍有推送。

## When to use
agent 需要打开显微镜、质谱、流式、酶标仪、NMR、测序等原始仪器文件，查看内容与完整性、出预览图，或转成开放格式，而又不想安装厂商软件时用。它只读输入，不会改原文件。

## What it does
单文件 CLI，也可当 MCP 服务器（`openreadout mcp`）或 Python/R 包。官方技能 `openreadout` 说明何时调用 `info` / `check` / `preview` / `plot` 等命令。README 称支持 120+ 格式，不依赖 Java、Python 或厂商 DLL。

## Recipe / links
- 仓库：https://github.com/openreadout/openreadout（17★，MIT OR Apache-2.0）
- 文档与浏览器演示：https://openreadout.github.io/openreadout/
- 技能：[skills/openreadout/SKILL.md](https://github.com/openreadout/openreadout/blob/main/skills/openreadout/SKILL.md)
- 安装（macOS / Linux 也可用官方脚本或 npm/cargo）：
  ```bash
  brew install openreadout/tap/openreadout
  openreadout mcp --install claude    # 或 claude-desktop、codex、cursor、vscode、gemini
  ```
  Windows 可用 `irm https://raw.githubusercontent.com/openreadout/openreadout/main/scripts/install.ps1 | iex`。

## Why it made the cut
有完整 `SKILL.md`、双许可和非常具体的实验数据场景，文档和演示可复核。星不多，介绍帖互动也一般，按可验证配方收录，不单凭热度。
