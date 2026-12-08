# GROMACS Everything Skill（分子动力学实操知识库）

**Tags:** science, chemistry, molecular-dynamics, gromacs, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2128779106523484586) · 2026-12-04 17:11（Asia/Shanghai）
**Engagement:** 介绍帖 3 赞 / 2 收藏 / 2 转；仓库 [MaybeBio/Gromacs-Everything-Skill](https://github.com/MaybeBio/Gromacs-Everything-Skill) 现 27★，LGPL-2.1+。这是社区把官方手册蒸馏成的技能，不是 GROMACS 项目官方包。

## When to use
要用 agent 协助做 GROMACS 分子动力学时用：体系准备、力场与水模型选择、配体参数化、`.mdp` 调参、能量最小化与 NVT/NPT、生产 MD、轨迹分析、自由能（炼金术 / 伞形采样）、膜蛋白、虚拟位点与排错。真正跑数值计算需要本机已安装 GROMACS；技能本身是结构化技术参考，不替代官方文档，也不能当实验安全或发表结论的依据。

## What it does
把 GROMACS 2026.2 参考手册（953 页）、Justin Lemkul 实操教程和 2019.6 中文教程组织成 40 章知识库，配套根目录 `SKILL.md`、速查表、术语表和工作流模式。查询可路由到具体章节或 `.mdp` 参数表。仓库体积很大（cdn 完整打包会超限）；作者说明用 `npx skills add` 可能只装到 `SKILL.md`、不含其余 reference，推荐 `git clone` 到技能目录以保留章节。

## Recipe / links
- 仓库：https://github.com/MaybeBio/Gromacs-Everything-Skill（27★，LGPL-2.1+）
- 技能：https://github.com/MaybeBio/Gromacs-Everything-Skill/blob/main/SKILL.md
- 推荐安装（保留章节）：
  ```bash
  git clone https://github.com/MaybeBio/Gromacs-Everything-Skill ~/.claude/skills/gromacs
  ```
  仅装技能文件（可能缺少 chapters）：`npx skills add MaybeBio/Gromacs-Everything-Skill -a claude-code`
- 实际模拟需自行安装 GROMACS。介绍帖给的验证用法：让 agent 读该仓 README 与 `SKILL.md`，检测本机环境，并用公开教程中的溶菌酶案例做基础验证。

## Why it made the cut
有完整 `SKILL.md`、可溯源的手册/教程结构和明确的 MD 实操场景。星不多，按可验证配方收录。注意体积和许可证（LGPL-2.1+），并保留章节文件再使用。
