# kicad-pcb-workflow（用 AI agent + KiCad MCP 做 PCB：从规格到 Gerber 的 8 个技能）

**Tags:** pcb, kicad, hardware, electronics, mcp, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2133411871503913046) · 2026-12-17 12:00（Asia/Shanghai）
**Engagement:** 推荐帖 ♥2。仓库 [hminhphi/kicad-pcb-workflow](https://github.com/hminhphi/kicad-pcb-workflow)，47★，MIT，8 个 SKILL.md。

## When to use
要用编码 agent 配合 KiCad 和 KiCad MCP server 设计电路板，从需求规格、原理图、布局布线到出 Gerber 时。

## What it does
- 8 个技能：kicad-mcp、pcb-design-workflow（主流程）、pcb-schematic、pcb-placement、pcb-routing、pcb-verify、pcb-current-check、pcb-fab-export
- 验证门：ERC、网表、DRC、一致性、GND 连通、电源铜皮载流
- 约 40 个脚本，并记录在一块真实板上踩过的 72 个错误及对应规则
- 示例板：95×60 mm 双层机器人控制器（ESP32-S3），重新布局并手工规划走线后 DRC 0 错误、过孔从 102 降到 80

## Recipe / links
- 仓库：https://github.com/hminhphi/kicad-pcb-workflow
- 按 README 运行 `install.py` 安装全部 8 个技能，并配置 KiCad MCP server

## Why it made the cut
满足 ①②③：流程、验证门和脚本具体，场景明确，仓库 MIT、47★，有真实板卡案例可验证。
