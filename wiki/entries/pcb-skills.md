# PCB Skills（PCB 布局、接地、走线与高速设计铁律审查技能）

**Tags:** pcb, hardware, kicad, easyeda, altium, drc, review, chinese, skill
**Source:** [@jiuzhan99](https://x.com/jiuzhan99/status/2132328123865661494) · 2026-12-14 12:13（Asia/Shanghai）
**Engagement:** 介绍帖 1 赞；仓库 [dennishuang85/pcb-skills](https://github.com/dennishuang85/pcb-skills) 24★，MIT。2026-12-11 建仓。

## When to use
PCB 画完后想按工程习惯审一遍布局、电源地、走线和高速差分，或开新板前要制定 DRC 规则时用。输入可以是 PCB 截图或 `.kicad_pcb` 等工程文件。

## What it does
- 把布局黄金原则、电感下方禁铺铜、电源地 / 数字地 / 信号地分开并单点汇接、铺铜策略、走线铁律（禁直角、防立碑、过孔不打在焊盘上）、电源线宽与过孔载流、差分对交叉与蛇形等长判据写成审查清单。
- 按四个阶段审：布局与封装 → 电源、磁屏蔽和分地 → 常规走线 → 高速信号；报告按必改 / 建议改 / 可选优化分级，写明位置或网络名。
- 可为 KiCad、立创EDA、Altium Designer 输出同一套基准的 DRC 规则。
- 红线：未经用户确认不得改默认铁律或工程里的默认布线规则。

## Recipe / links
- Repo: https://github.com/dennishuang85/pcb-skills
- 技能文件：[`SKILL.md`](https://github.com/dennishuang85/pcb-skills/blob/main/SKILL.md)
- 安装：`npx skills add dennishuang85/PCB-skills`，或把 `SKILL.md` 复制到 `~/.agents/skills/pcb-skills/`

## Why it made the cut
规则条目具体、审查流程和输出分级明确，介绍帖本身就是一份长操作说明，MIT。与已收录的 kicad-happy、easyeda-agent 不是同一仓。
