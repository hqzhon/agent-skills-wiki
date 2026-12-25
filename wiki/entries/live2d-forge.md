# Live2D Forge（单张插画转可交互 WebGPU Live2D 角色全流程 Skill）

**Tags:** live2d, webgpu, animation, image, creative, cli, skill
**Source:** [@dextune](https://x.com/dextune/status/2134876526445273154) · 2026-12-21 12:59（Asia/Shanghai）
**Engagement:** ❤️8 🔁2 🔖5。仓库 [pengx17/live2d-forge](https://github.com/pengx17/live2d-forge) 现 648★ / 71 forks（MIT）。

## When to use
手里只有一张单张角色立绘/插画，想通过 Agent 自动完成部件拆层、绑定、质量校验并发布为可在浏览器直接交互的 `K2D2` WebGPU Live2D 角色时使用。

## What it does
采用「`SKILL.md` 负责判断与盲审 + 确定性 CLI 负责图像与骨骼运算」的混合架构：
- `SKILL.md` 负责蓝图编写、语义分层拆解，以及最后的 1:1 原图对比与零历史盲审（Zero-History Blind Review）
- 配套 6 条原子 Pion CLI 命令完成图像手术、补全生成、纹理打包、谐波绑定、7 项自动化校验（7-check verifier）与静态 WebGPU 舞台发布
- 提供在线交互式流程拆解与 WebGPU 演示舞台可直接验收效果

## Recipe / links
- 仓库：https://github.com/pengx17/live2d-forge
- 流程说明与演示舞台：https://live2d-forge.pages.dev/ （Stage: https://live2d-forge.pages.dev/stage/）
- 使用：克隆仓库并加载根目录 `SKILL.md`，配合仓库内 Pion CLI 工作流执行。

## Why included
648★ MIT 开源，「语义决策放进 `SKILL.md` + 确定性重活交给 6 条原子 CLI + 7 项校验与盲审闭环」的范式本身极具参考价值，且成品可直接 WebGPU 运行。
