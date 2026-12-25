# Conceptual Smooth Rigging（让 AI Agent 在 Blender 里自动绑骨、修穿模与多视角质检的 Skill）

**Tags:** blender, 3d, rigging, animation, qa, character, claude-code, codex, skill
**Source:** [@wiwi_wangci](https://x.com/wiwi_wangci/status/2136596139403260131) · 2026-12-26 06:53（Asia/Shanghai）
**Engagement:** 仓库 [gokayfem/conceptual-smooth-rigging](https://github.com/gokayfem/conceptual-smooth-rigging)（23★，暂未声明 License）。

## When to use
在 Blender 中做 3D 角色动画与骨骼绑定时，经常遇到动作一跑就手穿岩壁、脚底浮空或关节蒙皮塌陷，想让编程 Agent 按自然语言指令自动巡检动作帧、修补接触约束并渲染多视角图复核时使用。

## What it does
- **场景感知的绑骨与动作修复**：引导 Agent 完成角色建模、参考动作转可编辑骨骼动画、手脚与场景接触约束修复，告别传统自动绑骨「看不懂场景」的穿模问题。
- **全动作帧多视角质检**：可用自然语言指定问题（如落地转身时腿部蒙皮塌陷），Agent 自动在本地 Blender 里排查并从多角度渲染校验图。
- **环境与授权注意点**：需本机安装 Blender 可执行程序及 Node.js 22.20+ / Git；仓库目前未附带开源 License，商用管线接入前需先向作者确认授权。

## Recipe / links
- Repo: https://github.com/gokayfem/conceptual-smooth-rigging
- Install:
  ```bash
  npx skills add gokayfem/conceptual-smooth-rigging
  ```

## Why it made the cut
直击 3D 角色动画绑骨与蒙皮穿模痛点，具备标准 `npx skills add` 封装、CI 校验与完整角色动画修复示例工程。
