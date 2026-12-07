# Quantum Skills（量子算法与编程，52 个指南）

**Tags:** quantum, science, qiskit, pennylane, education, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2129793841054335308) · 2026-12-07 12:23（Asia/Shanghai）
**Engagement:** 源帖为「让 agent 自动安装」的提示帖，互动很少（2 赞）；仓库 [unitarylab/quantum-skills](https://github.com/unitarylab/quantum-skills) 48★ / 3 forks。GitHub 未识别出标准许可证（NOASSERTION），使用前请看仓内许可说明。2026-04-16 建仓，最近推送 2026-11-06。

## When to use
要让 agent **讲解量子计算概念、写量子线路代码并跑示例**时用：Grover、QPE、HHL、Shor、VQE / QAOA、哈密顿量模拟、态制备、梯度、纠错码等。默认模拟器是 UnitaryLab；需要噪声模型或 IBM 硬件时走 Qiskit，需要可微混合优化时走 PennyLane。

## What it does
根目录 `SKILL.md` 做渐进加载与路由：按请求跳到 13 个类别、52 个算法 / 工作流指南之一，或模拟器指南。每个指南覆盖概念、线路构造、实现参考、调试与验证。README 中英双语。

## Recipe / links
- Repo: https://github.com/unitarylab/quantum-skills（48★）
- 安装：
  ```bash
  npx skills add https://github.com/unitarylab/quantum-skills
  # 或手动（Claude Code 项目级示例）：
  git clone https://github.com/unitarylab/quantum-skills .claude/skills/quantum-skills
  ```
- Codex 项目级路径为 `.agents/skills/quantum-skills/`。必须保留根目录 `SKILL.md`、`references/`、`scripts/` 在一起，相对引用才可用。
- Python 环境按需装 UnitaryLab、Qiskit 或 PennyLane。

## Why it made the cut
有结构化 SKILL.md 和完整仓库（①③），使用场景清晰（②），填补目录里量子算法编程的空白（已收 quantum-safe / migrate-post-quantum 都是后量子密码迁移，不是同一方向）。社区信号偏弱、许可证未标准化，条目里写明。
