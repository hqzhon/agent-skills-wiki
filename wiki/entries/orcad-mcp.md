# orcad-mcp（直接操作 OrCAD / PSpice 画图仿真）

**Tags:** eda, orcad, pspice, electronics, mcp, skill, windows
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2128853485974323591) · 2026-12-04 22:06（Asia/Shanghai）
**Engagement:** 介绍帖 59 赞 / 54 收藏；仓库 [wbz2006/orcad-mcp](https://github.com/wbz2006/orcad-mcp) 现 6★，MIT。作者已验证 OrCAD 16.6 Lite。

## When to use
在 **Windows** 上已安装 OrCAD Capture CIS 16.x 与 PSpice，希望编码 agent 按实验手册或自然语言画原理图、改元件属性、跑直流工作点/瞬态/交流仿真，并从软件自身导出原理图和波形时用。它走官方 Tcl/Tk 与 COM 自动化，不需要破解软件。

## What it does
仓库同时提供 MCP 服务器和可加载技能 [`skills/orcad-automate/SKILL.md`](https://github.com/wbz2006/orcad-mcp/blob/main/skills/orcad-automate/SKILL.md)。MCP 可启动/关闭 Capture、执行 Tcl、列出设计与元件、读写属性、打开/保存 `.dsn`。技能固化了安静模式（尽量不抢焦点和鼠标）、用软件自身 Print to PDF 导出，以及崩溃恢复等实操流程。仓库带三极管共射极放大电路案例。

## Recipe / links
- Repo: https://github.com/wbz2006/orcad-mcp（6★，MIT）
- 技能：https://github.com/wbz2006/orcad-mcp/blob/main/skills/orcad-automate/SKILL.md
- 安装示例（需 Python 3.10+）：
  ```
  git clone https://github.com/wbz2006/orcad-mcp.git
  cd orcad-mcp
  pip install -r requirements.txt
  python install_agent.py
  xcopy /E /I skills\orcad-automate %USERPROFILE%\.agents\skills\orcad-automate
  ```
  再按 README 把 `orcad-capture` MCP 注册到客户端。
- 懒人安装提示：https://x.com/CommunismHaruh1/status/2128853531562238421

## Why it made the cut
有具体 MCP + `SKILL.md`、官方自动化接口和可导出的案例，介绍帖互动也不错。星标仍少，按可验证配方收录；需要本机正版/Lite OrCAD。
