# open-robotics-plugin（把 DeepMind 机器人技能装到你正在用的编码代理）

**Tags:** robotics, mujoco, sim2real, skill-pack
**Source:** [@GitTrend0x](https://x.com/GitTrend0x/status/2127002159921160197) · 2026-11-29 19:30（Asia/Shanghai）
**Engagement:** 本窗来自盘点帖（1 赞 / 3 书签）。仓库 [eust-w/open-robotics-plugin](https://github.com/eust-w/open-robotics-plugin) 现 144★，Apache-2.0。社区项目，**不是 Google / DeepMind 官方**；技能内容改编自 [google-deepmind/robotics-antigravity-plugin](https://github.com/google-deepmind/robotics-antigravity-plugin)（Apache-2.0），见仓库 NOTICE。

## When to use
已经在用 Claude Code、Codex、Gemini CLI、Cursor、Windsurf、Cline、Copilot、Antigravity 等编码代理，想给它装上 MuJoCo 仿真、感知、运动规划、仿真到真机检查和机器人上电调试技能。适合先在仿真里跑；标了 ⚠ 的技能会指挥真实硬件，安装时会带上真机安全规则。

## What it does
用一个 `orp.py` 安装器，把同一套 19 个技能写入 10 种代理的目录，卸载只去掉它加过的文件。技能分组：感知（含 ⚠ visual-servoing / workspace-calibration）、规划与操作、仿真与 sim2real、真机 bring-up（⚠）、资产审计、分享示例。README 的展示是 MuJoCo 仿真（YAM / SO-101 手臂），作者写明那些镜头没有在真机上跑。需要 Python 3.9+，安装器只用标准库。

## Recipe / links
- Repo: https://github.com/eust-w/open-robotics-plugin（144★，Apache-2.0）
- 上游：https://github.com/google-deepmind/robotics-antigravity-plugin
- 安装：
  ```bash
  git clone https://github.com/eust-w/open-robotics-plugin
  cd open-robotics-plugin
  python3 tools/orp.py list
  python3 tools/orp.py install --target claude --scope user --dry-run
  python3 tools/orp.py install --target claude --scope user
  ```
  `--target` 可换成 `codex`、`antigravity`、`gemini` 等（见 README 表格）。`--scope` 为 `user` 或 `project`（默认 project）。卸载用同样参数加 `uninstall`。装完请开新会话。

## Why it made the cut
把官方 Antigravity 机器人技能适配到多种编码代理，安装 / 卸载和真机安全规则写得清楚，有仿真展示和 CI。不是官方仓，真机技能有风险，用前要自己读 NOTICE 和安全说明。
