# kicad-happy（KiCad 电路板设计审查）

**Tags:** hardware, electronics, kicad, pcb, emc, spice, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2129844644553109916) · 2026-12-07 15:45（Asia/Shanghai）
**Engagement:** 源帖为安装提示，互动很少（1 赞）；仓库 [aklofas/kicad-happy](https://github.com/aklofas/kicad-happy) 约 1.9k★，MIT，带 CI，被 Awesome KiCad 收录。

## When to use
做 KiCad 原理图 / PCB，想在打样前让 agent 查出真实设计错误、对照数据手册核元件、做 EMC 预检或 SPICE 仿真、整理 BOM 和下单（JLCPCB / PCBWay）时用。

## What it does
11 个技能：`kicad`、`bom`、`datasheets`、`emc`、`spice`，以及 DigiKey / Mouser / LCSC / element14 选型和 JLCPCB / PCBWay 制板准备。agent 把原理图和 PCB 解析成结构化数据，追网络、按反馈分压算各路电压、建电源树、识别子电路，并报出问题。也可作为 GitHub Action 做 PR 自动审查，或单独跑 Python 脚本。

## Recipe / links
- Repo: https://github.com/aklofas/kicad-happy（MIT）
- Claude Code：`/plugin marketplace add aklofas/kicad-happy` 然后 `/plugin install kicad-happy@kicad-happy`
- Codex：让 `$skill-installer` 从仓库安装，或手动放进 `~/.codex/skills/`
- Antigravity：`agy plugin install https://github.com/aklofas/kicad-happy.git`
- 示例请求：「Analyze my KiCad project at `hardware/rev2/`」
- 安装疑难看仓库里的 `install-guidance.md`。

## Why it made the cut
配方具体（11 个 SKILL.md + 脚本 + Action），场景清楚，仓库星标和 CI 可验证。源帖热度低，按仓库质量收录。
