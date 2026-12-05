# r2g Skills（OpenROAD：RTL 到签核版图与 EDA 数据集）

**Tags:** eda, asic, openroad, hardware, codex, skill-pack
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2129253664980377773) · 2026-12-06 00:36（Asia/Shanghai）
**Engagement:** 介绍帖 5 赞 / 9 收藏；仓库 [ShenShan123/r2g-skills](https://github.com/ShenShan123/r2g-skills) 现 57★ / 4 forks，MIT。2026-04 建仓，2026-12-05 仍有推送。

## When to use
做 ASIC 设计、EDA 自动化或 AI-for-EDA 数据集时，想让 Codex / Claude Code 在 Linux 上把 Verilog 跑完综合、布局布线、DRC/LVS 签核，并在失败时进入修复循环；或要批量把 RTL 做成可训练的图/图像数据集。需要 x86_64 Linux（glibc ≥ 2.35）、Python 3.10+，三平台全装约 80 GB 磁盘。

## What it does
仓库主体是基于 OpenROAD 的自主 EDA agent；其引擎同时以 4 个标准 `SKILL.md` 技能提供：
- `eda-install`：探测机器并安装、校验工具链（默认免 sudo）
- `rtl-acquire`：按语料规模发现和筛选 RTL，生成综合级网表图，挑选进入全流程的设计
- `signoff-loop`：RTL → GDS 全签核，并带自我修复循环
- `def-graph`：从签核后的 DEF/LEF/SPEF 生成 PyG 图与图像数据集

支持 Nangate45 / SKY130 / GF180 PDK；工具链与 PDK 版本固定并做 sha256 校验。

## Recipe / links
- Repo: https://github.com/ShenShan123/r2g-skills（57★，MIT）
- 技能目录：https://github.com/ShenShan123/r2g-skills/tree/main/r2g-skills
- 只装技能：
  ```bash
  git clone https://github.com/ShenShan123/r2g-skills.git
  cd r2g-skills
  bash r2g-skills/install.sh --codex --user   # 装到 ~/.codex/skills/
  bash r2g-skills/install.sh --user           # Claude Code：装到 ~/.claude/skills/
  ```
  另有 `--project .`、`--link`、`--uninstall`。完整工具链用根目录 `bash install.sh`（会问模型与 API key，仅本地保存；可加 `--selftest` 跑 counter8 自测）。
- 起手：在新会话里说「set up the EDA tools」，再「synthesize this UART at 100 MHz on nangate45」。

## Why it made the cut
有完整安装脚本、四个分工清楚的技能和自测流程，README 写明信任依据与平台限制；介绍帖收藏多于点赞。与已收的 [COMSOL Skills](comsol-skills.md)、[Aspice](aspice.md) 等工程仿真技能互补。安装成功不代表整批语料都能过签核，结果需人复核。
