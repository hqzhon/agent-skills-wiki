# translated-ticket-check（外语客服工单：对照原文核对翻译，避免回复错请求）

**Tags:** customer-support, translation, tickets, ecommerce, claude, skill
**Source:** [@robin_yan_ai](https://x.com/robin_yan_ai/status/2132455080465228148) · 2026-12-14 20:38（Asia/Shanghai）
**Engagement:** 介绍帖 0 赞，全文贴出 SKILL.md。未见独立仓库。

## When to use
客服工单是外语写的、已经有一份翻译，要起草回复之前用。风险不在翻译生硬，而在翻译通顺却把请求意思改了（例如把“换 M 码、不要退款”翻成“要退款”）。

## What it does
- 输入：客户原文、已有翻译、订单信息、店铺政策，只用这些材料。
- 逐行直译原文，判断原文请求类型（退款、换货、补发、取消或咨询）并引用依据。
- 列出原文中的所有否定词及其排除的意思。
- 对比已有翻译，标出请求、尺码、数量、商品被改或否定被漏掉的地方。
- 原文不清楚时改写澄清问题；否则用客户的语言起草回复并附英文对照，只承诺订单和政策支持的内容。

## Recipe / links
- 保存为 `~/.claude/skills/translated-ticket-check/SKILL.md` 或项目内 `.claude/skills/translated-ticket-check/SKILL.md`，运行 `/translated-ticket-check`。
- 全文见[介绍帖](https://x.com/robin_yan_ai/status/2132455080465228148)。

## Why it made the cut
帖内给出完整 SKILL.md，步骤可直接复用，场景具体。没有仓库，后续若作者发布可补链接。
