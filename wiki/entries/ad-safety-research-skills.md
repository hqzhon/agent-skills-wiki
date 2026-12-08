# AD Safety Research Skills（自动驾驶安全研究的 10 个技能）

**Tags:** science, autonomous-driving, safety, research, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2128812259950657898) · 2026-12-04 19:22（Asia/Shanghai）
**Engagement:** 介绍帖 3 赞 / 1 转；仓库 [RoboSafe-Lab/ad-safety-research-skills](https://github.com/RoboSafe-Lab/ad-safety-research-skills) 现 30★，MIT。

## When to use
要用 Claude Code 做自动驾驶（AD）安全研究时用：文献综述、论文写作、场景与 STPA 分析、ISO 26262 / SOTIF 等标准、CARLA / SUMO 实验设计、事故与交通数据分析、世界模型 / 扩散 / 3DGS、VLA 与端到端驾驶、行为建模。不要把它当成实车或上路决策的替代。

## What it does
10 个 Claude Code 技能，由编排器 `ad-safety-research` 按任务路由到子技能（如 `ad-literature-review`、`ad-paper-writing`、`ad-scenario-analysis`、`ad-standards-navigator`、`ad-experiment-design`、`ad-dataset-analysis`、`ad-generative-models`、`ad-foundation-models`、`ad-behavior-modeling`）。每个子技能目录含自己的 `SKILL.md`。

## Recipe / links
- 仓库：https://github.com/RoboSafe-Lab/ad-safety-research-skills（30★，MIT）
- 编排器：https://github.com/RoboSafe-Lab/ad-safety-research-skills/blob/main/ad-safety-research/SKILL.md
- 安装：
  ```bash
  git clone https://github.com/RoboSafe-Lab/ad-safety-research-skills.git
  ```
  再把各技能目录加到 Claude Code 项目，或从 `ad-safety-research` 进入。仓库示例为 `/install-skill path/to/ad-safety-research-skills/ad-safety-research`。

## Why it made the cut
垂直科研技能包，有编排器、分技能 `SKILL.md` 和清楚的使用场景，MIT 开源。介绍帖互动一般、星不多，按可验证配方收录。
