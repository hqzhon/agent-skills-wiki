# NVIDIA PhysicsNeMo Skills（NVIDIA 官方物理 AI 框架内置 Agent Skills）

**Tags:** official, nvidia, physics-ai, pytorch, gpu, scientific-computing, claude-code, codex, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2135765723897287040) · 2026-12-23 23:53（Asia/Shanghai）
**Engagement:** ❤️3 🔖2。仓库 [NVIDIA/physicsnemo（skills/）](https://github.com/NVIDIA/physicsnemo/tree/main/skills)。

## When to use
需要使用 NVIDIA PhysicsNeMo（基于 PyTorch 的开源物理 AI 框架）研究、实现、训练或部署物理仿真与科学计算 AI 模型，希望 Claude Code 或 Codex 按官方规范完成环境配置与代码开发时使用。

## What it does
- **官方仓库原生随附**：PhysicsNeMo 主仓库内置 `skills/` 目录，包含面向编码代理的官方 `SKILL.md` 配置与工作流指引。
- **GPU/PyTorch 物理 AI 开发闭环**：帮助 Agent 对齐 `nvidia-physicsnemo` API、CUDA 环境要求与官方训练/部署最佳实践，减少科学计算框架 API 幻觉。

## Recipe / links
- Skills directory: https://github.com/NVIDIA/physicsnemo/tree/main/skills
- Main repo: https://github.com/NVIDIA/physicsnemo
- Official docs: https://docs.nvidia.com/physicsnemo/latest/
- 快速安装：
  ```bash
  pip install nvidia-physicsnemo
  git clone https://github.com/NVIDIA/physicsnemo.git
  ```
  将仓库中的 `skills/` 目录交给 Claude Code 或 Codex，按对应 `SKILL.md` 配置使用。

## Why it made the cut
NVIDIA 官方在主流科学计算框架主仓库内直接维护的 Agent Skills，填补了物理 AI / 科学仿真垂直领域的高可信官方技能空白。
