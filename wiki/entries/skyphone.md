# skyphone（通过 CLI + Agent Skill/MCP 实时操控 Android 手机）

**Tags:** android, adb, mobile-automation, webrtc, mcp, rust, computer-use, codex, claude-code, skill
**Source:** [@zuohai](https://x.com/zuohai/status/2135944805939020130) · 2026-12-24 11:45（Asia/Shanghai）
**Engagement:** ❤️0 🔖0。仓库 [qybaihe/skyphone](https://github.com/qybaihe/skyphone)（v0.3.1）。

## When to use
需要让 Codex / Claude Code 等本地 Agent 通过 ADB 或实时屏幕流操控自己的 Android 手机（截屏、点击、滑动、启动 App，或接入 ChatGPT Skydive 实时语音/文本操控）时使用。

## What it does
- **一句话交由 Agent 自动部署**：提供标准化的 One-Sentence Setup 配方，让 Agent 自动安装 Rust 单二进制 CLI 及其 Agent Skill / MCP，检查 ADB 与手机连接并复用本机 Codex 登录态（`skyphone login --import-codex`）。
- **双模式设备操控**：实时 WebRTC 语音/文本操控接入 ChatGPT Skydive 引擎（需付费 ChatGPT 订阅）；直接 MCP 设备工具（`screenshot`、`tap`、`swipe`、`launch_app`）无需 Skydive 即可使用。
- **Android 13+ 独立端**：v0.3.1 起亦提供免电脑/免 USB/免 ADB 的独立 Android APK（需注意仅在本人授权设备上运行，无二次确认弹窗）。

## Recipe / links
- Repo: https://github.com/qybaihe/skyphone
- Website: https://skyphone.dev

## Why it made the cut
把 Android 手机自动化做成「单二进制 Rust CLI + Agent Skill/MCP + 一句话自动配置」的完整工具链，既能直接给 Coding Agent 当手机操控 MCP，也能走实时屏幕流语音控制。
