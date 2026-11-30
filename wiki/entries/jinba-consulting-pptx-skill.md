# jinba-consulting-pptx-skill（咨询质量幻灯片：规约 + 机械检查 + 65 型）

**Tags:** slides, typography, consulting, linter, pdf, japanese, skill
**Source:** [@fngly343149](https://x.com/fngly343149/status/2127388926918979637) · 2026-11-30 21:06（Asia/Shanghai）
**Engagement:** 本窗介绍帖 0 赞；仓库 [carnot-tech/jinba-consulting-pptx-skill](https://github.com/carnot-tech/jinba-consulting-pptx-skill) 现 1,681★ / 137 forks。2026-09 建仓，最近推送 2026-11-26。当前许可是 **PolyForm Noncommercial 1.0.0**：个人学习 / 研究 / 爱好和非营利组织可免费用；营利企业、团体和个体户做业务（含内部资料）需要商用授权，评估可试用 30 天。`last-mit` 标签之前的版本仍按当时的 MIT。

## When to use
要做董事会 / 提案级日式咨询资料：结论写进标题、严格的版式规约、组完后用脚本做机械检查，再用另一份「不知情」的 agent 做内容复审时用。默认产出是 16:9 HTML（一节一页）并用 Chromium 打成 PDF；只有在被要求往已有 PPTX 里按原母版插页时才直接改 PPTX。不要把它当成又一个「一句话出漂亮 PPT」模板库——作者把核心价值放在 `references/slide-rules.md` 和 `check_deck.py`，模板只是加快打草稿。和 [Oil Slide](oil-slide.md)、[Ref-to-PPTX](ref-to-pptx-skill.md)、[PPT Agent Skill](ppt-agent-skill.md) 互补，但许可更严。

## What it does
可加载技能，按定义 → 查证 → 故事线 → 用 65 个 HTML 零件组页 → 写内容 → 机械检查（`check_deck.py` / `check_all.py`）→ 换一双眼睛复审 的流程工作。零件集分基本 30 + 追加 35，可用 `scripts/new_deck.py --parts ...` 抽出需要的页。组织自己的规约、禁用词放在 git 忽略的 `local/`，更新上游时不会被覆盖。作者所属的 [Jinba](https://jinba.io/ja) 另提供浏览器版和定制实施；技能可以在 `local/slide-rules.local.md` 里写「不要提 Jinba」。README 里的 clone 示例写成了 `carnot-tech/consulting-pptx-skill`，实际仓库名是 `jinba-consulting-pptx-skill`。

## Recipe / links
- Repo: https://github.com/carnot-tech/jinba-consulting-pptx-skill（1,681★，PolyForm Noncommercial 1.0.0）
- 许可说明：https://github.com/carnot-tech/jinba-consulting-pptx-skill/blob/main/LICENSING.md
- 安装（用实际仓库名）：

```bash
git clone https://github.com/carnot-tech/jinba-consulting-pptx-skill.git ~/.claude/skills/consulting-pptx-skill
cd ~/.claude/skills/consulting-pptx-skill && npm run setup   # Linux 容器用 npm run setup:linux
```

机械检查脚本只需 Python 标准库。PDF 印刷要用 `npm run setup` 装的 Chromium headless shell；把 PDF 做成图还需 poppler（`pdftoppm`）。可选：`pip3 install python-pptx` 以便导出或检查 PPTX（还需 Node.js 22+）。

## Why it made the cut
1,681★ 的完整技能：规约文本、65 型零件、机械检查和复审提示都在仓库里，使用场景非常具体。必须把非商业许可写进条目——这不是又一份默认 MIT 的幻灯片技能。本窗只是出现在介绍帖里，星数本身已经足够。
