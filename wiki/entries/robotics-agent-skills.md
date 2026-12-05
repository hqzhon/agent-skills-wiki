# Robotics Agent Skills（ROS / 仿真 / 学习，外加实验性闭环 harness）

**Tags:** robotics, ros, mujoco, isaac-sim, lerobot, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2129052582903771192) · 2026-12-05 11:17（Asia/Shanghai）
**Engagement:** 第三方介绍 5 赞 / 2 转 / 2 回复 / 5 收藏；仓库 [arpitg1304/robotics-agent-skills](https://github.com/arpitg1304/robotics-agent-skills) 现 441★ / 56 forks，Apache-2.0。2026-02 建仓，最近推送 2026-11-19。

## When to use
要让编码 agent 写更接近生产习惯的机器人软件时用：ROS1 / ROS2 节点与 QoS、生命周期、感知、bring-up、测试、Docker，以及 MuJoCo、Isaac Sim、LeRobot、模仿学习与强化学习。适合在仿真里先把应用写对；实验性 harness 还可以让 agent 写代码、跑仿真、读评估报告再迭代。

它和已收录的 [open-robotics-plugin](open-robotics-plugin.md)（把 DeepMind 技能适配到多种编码代理）不是同一套包。标了真机 bring-up / 部署的技能仍要你自己把安全规则看完再接到硬件。

## What it does
仓库里有 **17** 个带 `SKILL.md` 的技能，稳定部分在 `skills/`。覆盖软件原则与设计模式、ROS1/ROS2、感知、测试、Docker、Web 集成、LeRobot、数据质量、模仿学习、强化学习、MuJoCo、Isaac Sim，以及实验性的 `robot-app-harness`（写应用 → 仿真 → 评估 → 迭代）。`evals/` 用同一提示对比「有/无技能」的 ROS2 包设计差异；作者写明这是单次自评估示例，不是基准测试。

## Recipe / links
- Repo: https://github.com/arpitg1304/robotics-agent-skills（441★，Apache-2.0）
- 技能目录：https://github.com/arpitg1304/robotics-agent-skills/tree/main/skills
- 安装选定技能：
  ```bash
  git clone https://github.com/arpitg1304/robotics-agent-skills.git
  cd robotics-agent-skills
  ./install.sh --target /path/to/your/robot/.claude/skills --skills ros2 robotics-testing robot-bringup
  # 或 --skills all
  ```
  省略 `--skills` 时默认安装 ROS2 应用包：`ros2`、`robotics-software-principles`、`robotics-testing`、`robot-bringup`。也可直接把 `skills/<name>` 拷进项目的 `.claude/skills/`。
- 实验性 harness 需要另克隆 [arpitg1304/armature](https://github.com/arpitg1304/armature)，步骤见仓库 README。

## Why it made the cut
可安装的 17 个 `SKILL.md`、安装脚本、评测对照和（可选）仿真闭环都在公开仓库里，使用场景比空喊「机器人 Copilot」具体。与已收的 DeepMind 适配插件互补；介绍帖互动一般，按仓库完整度和 441★ 收录。
