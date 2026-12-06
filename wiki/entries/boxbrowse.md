# boxbrowse（给 agent 用的文本模式浏览器）

**Tags:** browser, cli, playwright, mcp, skill
**Source:** [@Awesemo](https://x.com/Awesemo/status/2129388242890109066) · 2026-12-06 09:31（Asia/Shanghai）
**Engagement:** 介绍帖 1 赞；仓库 [osimodev/boxbrowse](https://github.com/osimodev/boxbrowse) 本窗 0★，MIT，2026-12-06 当日建仓。

## When to use
编码 agent 需要操作网页（读页面、填表、点流程），却不愿靠截图和像素坐标猜测时用。它把页面收成带编号的文本列表，用 CLI 下达命令，比看图更快也更便宜。

## What it does
基于 Playwright 的无头文本浏览器：页面以编号控件列表返回，可按可见标签或编号点击、输入；重复步骤可学成宏并导出为 Python flow。发送、支付、删除等操作默认硬停止（exit code 3），必须显式 `--confirm`，宏也不会替你带上确认标志。同时提供 localhost HTTP/JSON API 和 stdio MCP，并带可加载的 `boxbrowse-text-browser` 技能。作者强调这是用 Grok 做的独立开源项目，不是 xAI / Grok 官方产品；目前没有 PyPI 包，需从 GitHub 安装。

## Recipe / links
- Repo: https://github.com/osimodev/boxbrowse（MIT；本窗 0★）
- 站点：https://osimodev.github.io/boxbrowse/
- 技能：https://github.com/osimodev/boxbrowse/blob/main/SKILL.md
- 安装：
  ```bash
  pipx install git+https://github.com/osimodev/boxbrowse
  playwright install chromium   # 若未指定已有 Chrome
  boxbrowse start --launch --user-data-dir ~/bb-profile
  boxbrowse open https://example.com
  ```
- 示例请求：「Use boxbrowse to open this page as text, click by label, and stop before any submit or pay step unless I confirm.」

## Why it made the cut
使用场景清楚，有可运行的 CLI / MCP 和硬停止护栏，也有 SKILL.md。仓库当日新建、尚无星标，按可验证配方收录，后续需观察维护情况。
