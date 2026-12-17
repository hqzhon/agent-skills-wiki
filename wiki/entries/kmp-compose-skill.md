# KMP Compose Skill（Kotlin Multiplatform + Compose Multiplatform 跨端开发的踩坑经验技能）

**Tags:** kotlin, compose-multiplatform, kmp, android, ios, desktop, web, skill
**Source:** [@mugumya_ali](https://x.com/mugumya_ali/status/2133242916243968308) · 2026-12-17 00:48（Asia/Shanghai）
**Engagement:** 作者帖互动低。仓库 [Alidon256/kmp-compose-skill](https://github.com/Alidon256/kmp-compose-skill)，0★，MIT，`skills/kmp-compose/SKILL.md`。

## When to use
用 KMP / Compose Multiplatform 开发或发布 Android、iOS、桌面和 Web 应用，想让 agent 避开常见的跨端坑时。

## What it does
- AGP 9 项目布局、代码放在 `commonMain` 还是 `expect`/`actual`、按需求选库并核对平台支持
- 跨平台音视频播放、Web 目标（Kotlin/JS 或 Wasm、CORS、COEP、包体积、部署）、桌面打包与持久登录
- 安全与发布：防止密钥进入客户端、服务端代理、产物扫描、签名；以及「Android 正常、其他端坏」的调试清单
- 规则来自作者实际发布一个跨端应用到 Android、桌面和 Web 的经历

## Recipe / links
- `git clone --depth 1 https://github.com/Alidon256/kmp-compose-skill.git && cp -r kmp-compose-skill/skills/kmp-compose ~/.claude/skills/`

## Why it made the cut
满足 ①②③：覆盖面和安装方式具体，跨端场景明确，仓库可验证。社区信号弱。
