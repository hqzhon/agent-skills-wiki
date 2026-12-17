# Unitree RobotSkills（宇树官方：机器人技能库，SKILL.md + 工具，接 Claude Code / Codex）

**Tags:** official, robotics, unitree, embodied-ai, manipulation, navigation, skill-pack
**Source:** [@shshajs85](https://x.com/shshajs85/status/2131722716453491073) · 2026-12-12 20:07（Asia/Shanghai）
**Engagement:** 介绍帖 3 赞 / 1 收藏；本窗约 10 条相关帖。仓库 [unitreerobotics/unitree_robotskills](https://github.com/unitreerobotics/unitree_robotskills) 202★，Apache-2.0。2026-10 建仓，2026-12-12 仍有推送。

## When to use
手上有宇树机器人（R1-D、R1-7a、G1-D 等），想让 Claude Code、Codex 等 agent 直接驱动它完成具体任务时用：画画、下五子棋或象棋、导航、叠衣服、整理桌面、开关窗帘等。适合上手试用和具身智能研究，不需要采数据或训练模型。

## What it does
- 每个技能由 `SKILL.md` 和代码工具组成；agent 从 SKILL.md 开始，读取相机画面，调用受限工具，检查结果后再走下一步。
- `skills/` 下 18 个技能目录，例如 `r1d-draw`、`r1d-chess`、`g1d-gomoku`、`g1d-r1d-navigation`、`r17a-marker-sort`、`r1d-fold-clothes`。README 写 18 个技能、15 类任务。
- README 注明：6 个 R1-D 家务技能的端到端真机验证尚未完成。介绍帖也提醒演示经过加速剪辑。

## Recipe / links
- Repo: https://github.com/unitreerobotics/unitree_robotskills
  ```bash
  git clone https://github.com/unitreerobotics/unitree_robotskills.git
  # 或只取一个技能
  git clone --depth 1 --filter=blob:none --sparse https://github.com/unitreerobotics/unitree_robotskills.git
  git sparse-checkout set skills/r17a-marker-sort
  ```
- 每个技能目录附面向人的 README（安装、标定和用法）。

## Why it made the cut
厂商官方机器人技能库，技能目录和安装方式可在仓库核对，Apache-2.0。家务技能真机验证未完成，使用前需自行确认。
