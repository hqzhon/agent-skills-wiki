# WhatsApp Skill for Claude（只读读取 Mac 本地 WhatsApp 会话数据的 Claude 技能，免扫码/免 API）

**Tags:** whatsapp, macos, messaging, personal-assistant, claude-code, skill
**Source:** [@arttukai](https://x.com/arttukai/status/2133538760575029394) · 2026-12-17 20:24（Asia/Shanghai）
**Engagement:** ❤️2。仓库 [kaitila/whatsapp-skill](https://github.com/kaitila/whatsapp-skill)。

## When to use
在 macOS 上用 Claude Code 快速查询某个 WhatsApp 群聊或私聊里近期商定的内容，且不想额外配 WhatsApp API、绑定新设备或扫二维码时。

## What it does
- 直接只读读取 Mac 上已安装的 WhatsApp 桌面端本地数据，一次仅读取指定的一个会话，不额外保存数据，也不能发送消息
- 内置引导式安装：在 Claude Code 里让它从仓库安装并检查缺失的系统权限（通常仅需系统设置里开一个权限开关）

## Recipe / links
- 仓库：https://github.com/kaitila/whatsapp-skill
- Claude Code 插件安装：`claude plugin install whatsapp --marketplace kaitila/whatsapp-skill`（或直接让 Claude Code 读取仓库安装指引）

## Why it made the cut
满足 ①②③：权限边界克制（只读、单会话、不发消息、不落盘），解决高频个人消息检索需求，仓库与 `SKILL.md` 可验证。
