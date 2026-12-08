# FEMis（有限元 / CAE 结果可信度把关的 Agent Skill）

**Tags:** engineering, fem, fea, cae, simulation, verification, vv, mesh-convergence, ansys, abaqus, comsol, openfoam, science, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2130337684409418059) · 2026-12-09 00:24（Asia/Shanghai）（介绍帖；安装命令在同作者[回复](https://x.com/CommunismHaruh1/status/2130337778596766130)）
**Engagement:** 介绍帖 62 赞 / 76 收藏；仓库 [test1card/femis-skill](https://github.com/test1card/femis-skill) 14★，Apache-2.0，12-08 仍有推送。

## When to use
让 agent 做或审查有限元 / CAE 分析（结构、热、CFD、电磁、NVH、多物理场等），又不想它把一张好看的应力云图直接当成工程结论时用。覆盖 Ansys、Abaqus、Nastran、LS-DYNA、COMSOL、OpenFOAM、Simcenter、Thermal Desktop 等。它是治理 / 判断层，本身不驱动求解器；纯 CAD 建模和闭式手算不在范围内。

## What it does
- 把结果分成两种状态：**DIAGNOSTIC**（搭模型、查网格、定位问题，不能引用为设计结论）和 **VERIFIED**（可用于决策，必须过下面 5 条硬规则）。
- 5 条硬规则：① 单位与密度已核（附 `scripts/units_check.py`）；② 力 / 热 / 质量平衡闭合，收敛看残差历史而不是退出码 0；③ 关注量不落在应力奇异点上；④ 离散误差（网格 + 时间步）要量化，最终结论至少 3 套系统加密网格做 GCI（附 `scripts/gci.py`）；⑤ 不悄悄假设物理条件，接触类型、载荷基准、许用标准等交给人工工程判断。
- 与求解器驱动 / MCP 配对时要求 fail-closed：不对模型或用户输入做 `exec()` / `eval()` 或裸 shell 透传。
- `SKILL.md` 是路由入口，按主题再读 `references/`（网格收敛、CFD、疲劳、断裂、复合材料、各求解器坑等）。

## Recipe / links
- Repo: https://github.com/test1card/femis-skill
- Claude Code：`git clone https://github.com/test1card/femis-skill ~/.claude/skills/femis`（项目级放 `.claude/skills/femis`）
- Codex：克隆后让 Codex 连同 `references/` 和 Python 校验脚本一起读 `SKILL.md`
- 数值仿真仍需要真正的求解器或执行器；建议固定 tag / commit 以保证可复现。
- 仓内有 `examples/`（GCI 已知值、单网格结论拒收、单位密度错误）和 `evals/`。

## Why it made the cut
专门解决「AI 跑出仿真 ≠ 结果可信」的问题：状态模型、5 条硬规则、GCI 与 V&V 流程都写成了可执行的检查，并附零依赖校验脚本、示例和评测。介绍帖收藏明显高于点赞。与已收的 Abaqus / COMSOL 等求解器操作类技能互补——那些教 agent 怎么跑，这一条管 agent 敢不敢下结论。
