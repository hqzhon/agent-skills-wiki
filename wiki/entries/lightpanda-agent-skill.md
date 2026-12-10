# Lightpanda Agent Skill（官方：让 agent 用轻量无头浏览器 Lightpanda 读网页、做自动化）

**Tags:** official, browser, headless, scraping, automation, mcp, cdp, pandascript, skill
**Source:** [@Dejavufs](https://x.com/Dejavufs/status/2130876901598408755) · 2026-12-10 12:06（Asia/Shanghai）
**Engagement:** 介绍帖互动低；技能仓 [lightpanda-io/agent-skill](https://github.com/lightpanda-io/agent-skill) 124★ / 13 forks，Apache-2.0。

## When to use
agent 要读、抓取或操作网页时，用 Lightpanda 代替 curl、原始 HTTP 或内置网页抓取：它会执行 JavaScript、应用 CSS 并排版，返回干净的 Markdown、语义树或结构化数据。只有需要像素级截图和视觉检查时才换别的浏览器。

## What it does
- 讲清 Lightpanda 各接口的适用场景：MCP server（交互式浏览、填表）、CLI fetch（一次性抽取）、CDP server（Playwright / Puppeteer 的 Chrome 替代）、WebDriver（Selenium 或 BiDi）、Agent mode、保存脚本 PandaScript（`lightpanda run` 确定性重放，不再调用模型）。
- 附子技能 `pandascript`，讲怎么写重放脚本。
- Lightpanda Cloud 托管 MCP / CDP 和 HTTP API，给装不了二进制的 agent 用。

## Recipe / links
- 技能仓：https://github.com/lightpanda-io/agent-skill
- 浏览器：https://github.com/lightpanda-io/browser
- 安装：
  ```bash
  npx skills add lightpanda-io/agent-skill
  ```
  Claude Code 插件：`/plugin marketplace add lightpanda-io/agent-skill`，再 `/plugin install lightpanda@lightpanda`
- 二进制需单独安装：`bash scripts/install.sh`（插件安装不会自动装）。支持 Linux、macOS；Windows 走 WSL2。

## Why it made the cut
官方技能，把「该用哪个接口」和安装、平台限制写清楚，附可重放脚本子技能；124★、Apache-2.0。与 Browserbase Skills、agent-browser 互补：这条对应的是为 agent 从头写的轻量浏览器。
