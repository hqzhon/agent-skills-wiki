# Wadebot（将 AI Agent 改造为自主虚拟主播的开源 VTuber Agent Skills 工具包）

**Tags:** vtuber, livestream, tts, obs, avatar, entertainment, agent-skills, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2135684346975854730) · 2026-12-23 18:30（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [WadeWagmi/wadebot](https://github.com/WadeWagmi/wadebot)。

## When to use
希望基于免费、可本地运行的组件，让 AI Agent 拥有独立人格、语音合成、二次元虚拟形象驱动与 OBS 直播间弹幕实时互动能力，搭建全自动 AI 虚拟主播（VTuber）时使用。

## What it does
- **模块化 VTuber 技能包**：提供 `vtuber-core` 与 `vtuber-social` 等核心 Agent Skills，覆盖 TTS、虚拟形象控制、直播画面叠加、游戏自动化与社交平台联动。
- **本地免费工具链集成**：可对接 Piper TTS 等本地语音合成引擎、VTube Studio / Veadotube Mini 虚拟皮套，以及 OBS 直播场景、字幕和音频路由。
- **完整本地联调闭环**：支持先执行本地模拟直播测试（语音、口型/形象、弹幕读取与回复）并输出依赖检查与运行日志，确认无误后再接入正式开播。

## Recipe / links
- Repo: https://github.com/WadeWagmi/wadebot
- 推荐安装与自检步骤：
  1. 审查仓库 `README.md`、`SKILL.md` 与安装脚本；
  2. 安装 `vtuber-core` 与 `vtuber-social`；
  3. 配置 Piper TTS、VTube Studio（或 Veadotube Mini）与 OBS 音频/字幕路由；
  4. 执行本地模拟直播联调（不自动对外开播或发社媒）。

## Why it made the cut
把“TTS + 虚拟皮套驱动 + OBS 路由 + 弹幕互动”整条 AI VTuber 链路封装成可复用的开源 Agent Skills，架构完整且支持纯本地免费工具链跑通。
