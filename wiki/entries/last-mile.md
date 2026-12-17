# last-mile（外观已定的界面：渲染、测量、六轮检查，补齐缺失状态并交付前打磨）

**Tags:** design, ui, states, qa, polish, skill
**Source:** [@unpaidalpha](https://x.com/unpaidalpha/status/2133502923908747484) · 2026-12-17 18:01（Asia/Shanghai）（串推 3/7）
**Engagement:** 串推互动很少。仓库 [AnimaEcho/last-mile](https://github.com/AnimaEcho/last-mile)，99★，CC-BY-4.0。

## When to use
界面视觉已经定稿，但还没达到可上线产品的行为质量时：布局跳动、点击区域太小、嵌套圆角、表单回车提交等静态截图里看不出的问题。

## What it does
- 渲染页面并测量，逐轮走六遍检查，每轮修一处，改前改后都记录
- 示例是结账页：布局跳动、点击目标、嵌套圆角、回车支付

## Recipe / links
- Claude 插件：`claude plugin install last-mile --marketplace AnimaEcho/last-mile`
- 或复制 `skills/last-mile` 到 `~/.agents/skills` 等技能目录

## Why it made the cut
满足 ①②③：有 SKILL.md，场景清楚，仓库 99★ 可验证。
