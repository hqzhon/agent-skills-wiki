# Agentic Robot: dual-arm-control（单 SKILL.md 闭环控制双臂机器人）

**Tags:** robotics, bimanual, dual-arm, embodied-ai, vision-loop, hardware, mit, skill
**Source:** [@huxiao93612565](https://x.com/huxiao93612565/status/2135922642209390907) · 2026-12-24 10:16（Asia/Shanghai）
**Engagement:** ❤️0 🔖0。仓库 [Hu-xiao-max/agentic_robot](https://github.com/Hu-xiao-max/agentic_robot)（MIT）。

## When to use
需要让 Claude 等多模态 Agent 在无专用训练策略（policy）和无遥操作（teleop）的前提下，直接控制真实或仿真双臂机器人完成抓取放置、双手交接、递物、开盖、倾倒、堆叠等慢速操作任务时使用。

## What it does
- **单步视觉闭环（look → one small move → look again）**：严格约束 Agent 每次只做小步微调并重新拍照确认，示例用 27 个校验步骤完成「抓起易拉罐并放到绿色方块」。
- **安全与权限门控**：涵盖控制器发现、动作权限与安全检查、相机对齐、抓取状态复核以及双臂防碰撞间隔控制。
- **异常恢复流程**：内置动作偏离或抓取失败时的回退与恢复策略，同时兼容双臂机器人的单手任务。

## Recipe / links
- Repo: https://github.com/Hu-xiao-max/agentic_robot
- SKILL.md: https://github.com/Hu-xiao-max/agentic_robot/blob/main/skills/dual-arm-control/SKILL.md

## Why it made the cut
极具代表性的具身智能 Agent Skill 范式——不依赖端到端策略训练，仅靠单个结构化 `SKILL.md` 就能把多模态模型约束成可安全落地的真实双臂机器人闭环控制器。
