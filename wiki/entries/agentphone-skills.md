# AgentPhone Skills（让 AI Agent 自助申请美加手机号、收发短信与语音通话）

**Tags:** telephony, phone, sms, voice, claude-code, plugin, communication, skill
**Source:** [@JHH9396](https://x.com/JHH9396/status/2135621917168349305)（补充细节 [@GreatSage2026](https://x.com/GreatSage2026/status/2135621499361059262)、[@ddsh2046](https://x.com/ddsh2046/status/2135646034105913739)）· 2026-12-23 14:21（Asia/Shanghai）
**Engagement:** ❤️30 🔁3 🔖35。仓库 [AgentPhone-AI/skills](https://github.com/AgentPhone-AI/skills)。

## When to use
需要为 AI Agent 配备独立的美加手机号，用于自动接听跨时区英文客户来电、整理中文留言摘要，或处理短信收发与语音交互时使用（注意：属网络电话号码，部分平台可能限制此类号码接收注册验证码）。

## What it does
- **自助开通与配号**：按仓库 `SKILL.md` 引导完成邮箱 6 位验证码验证、创建账户、分配美加号码及初始 Agent，并返回 API Key（新用户赠送 $5 体验额度，月租 $3，无需绑卡）。
- **短信与语音能力**：为 Claude Code / Codex 等 Agent 提供拨打电话、接听语音及收发短信的标准化调用流程。
- **防超额边界约束**：配合明确提示词可限制仅使用赠送额度、不绑卡、不开启自动续费，并在需要额外付费时立即停止。

## Recipe / links
- Repo: https://github.com/AgentPhone-AI/skills
- Official SKILL.md: https://raw.githubusercontent.com/AgentPhone-AI/skills/main/SKILL.md
- Pricing: https://agentphone.ai/pricing
- 典型触发提示词：
  > 读取仓库中的 `SKILL.md`，按照官方流程申请一个美国手机号。只使用赠送额度，不绑卡、不充值、不自动续费；需要邮箱验证码时提醒我提供，安全保存 API Key，完成后汇报手机号、剩余额度与到期时间。

## Why it made the cut
直接补齐 AI Agent 与现实电信网络（电话/短信）的连接能力，提供完整可执行的官方 `SKILL.md` 注册与调用闭环，社区实测热度高（❤️30 🔖35）。
