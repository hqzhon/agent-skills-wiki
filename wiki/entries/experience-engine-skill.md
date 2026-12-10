# Experience Engine Skill（把《体验引擎 / Designing Games》整理成给编码 agent 的游戏设计「宪法」）

**Tags:** game-design, games, critique, balance, narrative, playtesting, methodology, skill
**Source:** [@KOF97AI](https://x.com/KOF97AI/status/2130822944586858922) · 2026-12-10 08:32（Asia/Shanghai）
**Engagement:** 介绍帖 2 赞；仓库 [Justin-sky/experience-engine-skill](https://github.com/Justin-sky/experience-engine-skill) 187★ / 18 forks，MIT。

## When to use
让编码 agent 设计游戏 / 玩法、评审 GDD 或原型、诊断无聊、难度、平衡、节奏问题，设计叙事与玩家代理权、多人博弈（Yomi）、留存与商业化伦理、UI / 手感、市场定位价值曲线，或规划灰盒测试与迭代时。针对的毛病是：agent 听到「加什么功能」就往上堆。

## What it does
- 把 Tynan Sylvester《Designing Games: A Guide to Engineering Experiences》（《体验引擎》）三部分 17 章整理成可执行的设计 / 评审 / 系统架构 / 团队决策体系。
- 核心公理：游戏是产生人类情绪的「体验引擎」，分析要沿因果链追到玩家心里的情绪。
- 渐进披露路由表：按问题领域只加载 10 份实战手册中需要的那份（情绪体验与核心循环、机制优雅度审计、范围与定位、PvP 平衡、叙事等）。
- 介绍帖概括为 10 套实战手册 + 5 条工程铁律；仓库声明是作者原创的规则框架，没有直接搬运原书文本，也不是官方授权版本。

## Recipe / links
- Repo: https://github.com/Justin-sky/experience-engine-skill
- 技能：`skills/experience-engine/SKILL.md`
- 安装：
  ```bash
  npx skills add Justin-sky/experience-engine-skill -g --all
  ```

## Why it made the cut
把一本经典游戏设计方法论变成「先做减法与权衡审计」的评审技能，路由表清楚、中英双语；187★、MIT。与 [Game-Anything](game-anything.md)（把学习主题做成游戏）不同：这条管的是设计判断，不负责生成游戏。
