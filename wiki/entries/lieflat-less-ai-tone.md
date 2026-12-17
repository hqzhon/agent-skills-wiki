# lieflat-less-ai-tone（基于语料研究的中文成稿去 AI 味技能）

**Tags:** writing, chinese, editing, ai-tone, detection, style, skill
**Source:** [@0xKillCoin](https://x.com/0xKillCoin/status/2132264555967660136) · 2026-12-14 08:01（Asia/Shanghai）
**Engagement:** 介绍帖 3 赞；仓库 [larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) 10,711★，CC BY-NC 4.0（商业使用需另购授权）。2026-08-20 建仓。

## When to use
中文成稿（公众号、X 长文、博客等）已经写完，想先查出 AI 写作痕迹，再按用户确认的范围做最小改写时用。它不负责从零写文章。与已收录的 [公文写作 DNA（lieflat-gongwen）](lieflat-gongwen.md) 是同一作者体系的另一个技能。

## What it does
- 三层分工：脚本 `scripts/detect.py` 统计可量化指标并出分级报告（A 机械改 / B 建议改 / C 只报告 / X 已否决 / F 指纹）；语义层由模型按封闭判据判断同义重命名、衔接连环、结论冒号、同构三连等；比喻贴切度等交给人审。
- 先交付改前报告（本篇指标、研究显著性、原文例句、具体改法），等用户回复后才按白名单规则改写。
- 改完复测，生成前后对比报告。
- 规则来自两轮实测：629 篇对照 + 270 对同题同事实配对复测。

## Recipe / links
- Repo: https://github.com/larashero3-dotcom/lieflat-less-ai-tone
- 技能文件：[`SKILL.md`](https://github.com/larashero3-dotcom/lieflat-less-ai-tone/blob/main/SKILL.md)，检测说明见 `DETECT.md`。
- 安装：`npx skills add larashero3-dotcom/lieflat-less-ai-tone`

## Why it made the cut
流程清楚（检测 → 报告 → 人工确认 → 白名单改写 → 复测），有语料研究和可运行脚本，仓库 1 万+ 星。注意许可证是 CC BY-NC 4.0，商用受限。
