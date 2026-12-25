# CMU Engineering Design Skills（卡内基梅隆 DRC 工程产品开发 16 技能库）

**Tags:** official, academic, cmu, engineering, product-design, manufacturing, skill-pack
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2134679843002560732) · 2026-12-20 23:58（Asia/Shanghai）
**Engagement:** ❤️31 🔁6 🔖29。仓库 [cmudrc/engineering-design-skills](https://github.com/cmudrc/engineering-design-skills)（Carnegie Mellon University Design Research Collective）。

## When to use
做硬件/机械/机电产品研发，想让 Claude Code 或 Codex 按经典工程设计方法论（Ulrich & Eppinger 产品开发 0–5 阶段）从需求定义、技术对标、概念生成一路推进到制造落地，而不是泛泛给点子。

## What it does
- 由卡内基梅隆大学 Design Research Collective 维护的开源工程设计技能库，已实现 16 个覆盖产品开发 0–5 阶段的专项技能（如 `technical-benchmarking` 等）
- 每个技能把工程方法打包为可复用指令，显式约定输入材料、工程产物与结构化质量检查，并附完整示例对话
- 提供 GitHub Pages 交互式演示目录，支持 Claude Code 一键安装与 Codex 目录打开

## Recipe / links
- 仓库：https://github.com/cmudrc/engineering-design-skills
- 示例站：https://cmudrc.github.io/engineering-design-skills/
- Claude Code 安装示例（需 Node.js >= 22.20）：`npx skills add cmudrc/engineering-design-skills --skill technical-benchmarking -a claude-code`

## Why included
高校工程设计实验室出品的系统化方法论技能库（与同校 Barati Lab 的机械分析 33 技能互补，侧重 Ulrich & Eppinger 产品开发全流程），输入/产物/质检清晰且带完整 worked examples。
