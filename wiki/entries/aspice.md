# Aspice（晶体管级 CMOS 与 Cadence 仿真）

**Tags:** science, analog, cmos, spice, cadence, research, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2128832682666914050) · 2026-12-04 20:43（Asia/Shanghai）
**Engagement:** 介绍帖 18 赞 / 11 收藏；仓库 [JonathanLiu1401/Aspice](https://github.com/JonathanLiu1401/Aspice) 现 24★，MIT。华盛顿大学 EMiT Lab 研究项目。

## When to use
要用编码 agent 辅助晶体管级模拟 CMOS 设计、SPICE / ngspice 仿真，或在有 Cadence 的机器上处理 ADE/Spectre 网表、做版图与 DRC/LVS 等签核步骤时用。它要求计算结果和仿真互相验证，不是一键出芯片。没有 Cadence 时仍可用 PySpice / ngspice 做部分分析。

## What it does
根目录 [`SKILL.md`](https://github.com/JonathanLiu1401/Aspice/blob/main/SKILL.md) 与 [`AGENTS.md`](https://github.com/JonathanLiu1401/Aspice/blob/main/AGENTS.md) 规定：手绘可读原理图、先用 `scripts/opcheck.py` 证明工作点，再进入版图和寄生提取。库代码检查网表体积、工作点和版图约束；版图方法遵循 LAYGO / BAG3++ 一类流程（由 `lib/laygrid.py` 实现）。也覆盖 MOSFET 偏置与 gm/ID、运放/差分对/电流镜、频率响应等。`student` 分支会拒绝直接代做拓扑和尺寸。

## Recipe / links
- Repo: https://github.com/JonathanLiu1401/Aspice（24★，MIT）
- 技能：https://github.com/JonathanLiu1401/Aspice/blob/main/SKILL.md
- 环境：Python 3、PySpice 1.4.3、ngspice ≥ 33。示例：
  ```
  git clone https://github.com/JonathanLiu1401/Aspice.git
  cd Aspice
  python -m venv .venv
  .venv/bin/python -m pip install "PySpice==1.4.3"
  python scripts/fetch_models.py
  python scripts/analog_selftest.py
  ```
  然后让 agent 阅读 `AGENTS.md`、`SKILL.md` 和 README 再开始设计。

## Why it made the cut
大学实验室开源、有完整 `SKILL.md` / `AGENTS.md` 和可跑的自检脚本，使用场景从分析到签核写得很具体。需要 Cadence 或 foundry PDK 的步骤要自备许可，PTM 模型卡片不能替代工艺库。
