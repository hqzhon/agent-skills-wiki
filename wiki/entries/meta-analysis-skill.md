# meta-analysis-skill（系统综述与 Meta 分析，R 计算 + 七道人工签字）

**Tags:** research, science, meta-analysis, statistics, r, academic, skill-pack
**Source:** [@lovethelife2333](https://x.com/lovethelife2333/status/2129868484565663899) · 2026-12-07 17:19（Asia/Shanghai）
**Engagement:** 源帖 11 赞 / 17 收藏；仓库 [O0000-code/meta-analysis-skill](https://github.com/O0000-code/meta-analysis-skill) 约 15★，许可证 GitHub 未识别（使用前看 LICENSE）。

## When to use
要让 agent 做发表级的系统综述或 Meta 分析（含三水平模型、调节变量），又希望统计结论由真引擎算、关键节点由人拍板时用。

## What it does
5 个互相依赖的技能：`systematic-review`、`meta-analysis`、`review-methodology-foundations`、`academic-ref-check`、`manuscript-typeset`。流程覆盖研究方案、PRISMA-S 检索导入、双盲筛选（Cohen's κ）、双人提取、本地 R（`metafor` 等）统计、森林图 / 漏斗图，以及 APA / PRISMA 2020 初稿。红灯（I² > 90%、单研究权重 > 30%、漏斗不对称等）由 `audit_parse.R` 从拟合对象直接算出，不靠模型读输出；七个不可逆节点的签字写进 `decisions/`，`signoff_preflight.py` 未签字就以非零码阻断下一步。

## Recipe / links
- Repo: https://github.com/O0000-code/meta-analysis-skill
- 安装：`git clone` 后 `./setup.sh`（R 包、node_modules、Python 依赖）→ `./install.sh`（默认链到 `~/.claude/skills`，可传 `~/.codex/skills` 或 `~/.agents/skills`）→ `python3 doctor.py` 自检。
- 示例：「Do a three-level meta-analysis of empathy on emotion recognition, with intervention type as the key moderator.」

## Why it made the cut
有完整 SKILL.md 套组、脚本化的人工闸门和统计审计，可验证材料扎实；源帖收藏数相对高。星标仍少，作者也明说不是一键出论文。
