# LTspice Agent Skill（读写与构建 LTspice 原理图）

**Tags:** eda, ltspice, electronics, simulation, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2128834922014282069) · 2026-12-04 20:52（Asia/Shanghai）
**Engagement:** 介绍帖 38 赞 / 28 收藏；仓库 [muhammad345ishar/ltspice-agent-skill](https://github.com/muhammad345ishar/ltspice-agent-skill) 现 2★，MIT。

## When to use
需要编码 agent 阅读、修改或从零构建 LTspice 的 `.asc` 原理图 / `.asy` 符号，提取 netlist、解析 `.raw` / `.log` 波形，或在没有 LTspice 时走 ngspice 备用路线时用。它处理的是工程文件本身，不是只生成一张示意图。

## What it does
根目录 [`SKILL.md`](https://github.com/muhammad345ishar/ltspice-agent-skill/blob/main/SKILL.md)（name: `ltspice`）加上纯 Python 脚本，读取并语义化修改原理图，同时做编码识别和原始字节保留，避免把 `µ` 等微符号写坏。作者称用 4,013 份真实文件做了往返与修改门禁测试。也覆盖瞬态/交流、直流工作点、参数扫描和 CSV 导出。没有 LTspice 时可研究 ngspice 备用方案；真要跑 LTspice 仿真仍需安装该软件。

## Recipe / links
- Repo: https://github.com/muhammad345ishar/ltspice-agent-skill（2★，MIT）
- 技能：https://github.com/muhammad345ishar/ltspice-agent-skill/blob/main/SKILL.md
- 安装：
  ```
  npx skills add muhammad345ishar/ltspice-agent-skill --skill ltspice
  ```
  可加 `--global` 或 `--agent codex`。装完后可用仓库自带 self-test 做原理图读取、改值和 netlist 验证。
- 懒人安装提示：https://x.com/CommunismHaruh1/status/2128834947507224650

## Why it made the cut
配方完整、有文件往返测试和明确的编码保护，介绍帖把单位后缀这类专业坑也写清楚了。仓库星标很少，按可验证材料收录，而不是按热度。
