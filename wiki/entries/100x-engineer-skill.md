# 100x Engineer Skill（形式化验证再交差审的交付技能包）

**Tags:** workflow, formal-verification, review, testing, skill-pack
**Source:** [@BonoDJblack](https://x.com/BonoDJblack/status/2126871864756904047) · 2026-11-29 10:52（Asia/Shanghai）；更细的拆解见 [@HybridMindAGENT](https://x.com/HybridMindAGENT/status/2126904656714666217)
**Engagement:** 本窗介绍帖互动低（1 赞 / 1 书签）；仓库 [DeadInternetStudios/100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill) 现 1,889★ / 258 forks，MIT，标为 beta。作者自称前 Cursor 工程师，并用它单月合并 1,000+ PR、回滚率低于 2%——这是仓库 README 里的自我陈述，本窗未独立核实。

## When to use
编码代理经常交出「看着能跑、其实差最后 10%」的改动，你希望**先把活拆成可验证的小块，再让第二个模型审一遍，最后拿到带证据的报告**时用。面向 Claude Code、Cursor、Codex，需要 Node.js 22+。不适合只想随手改一行、或不想额外烧掉模型额度的任务；小额度套餐可在 `/100x-setup` 里打开 lite 预设。

## What it does
技能包（`skills/100x`、`100x-setup`、`100x-judge`、`100x-overnight` 等，仓库内 20+ 个 `SKILL.md`）把交付焊成闭环：

1. 把需求拆成小模块，强制写清状态、转换、前置/后置条件、不变量和活性这 6 条，并用状态机模型检查模块及接缝。规则要先在故意埋的缺陷上失败一次才算数，证明写入 `verify/ledger.tsv` 并绑定代码哈希；代码一改，原证明会标 stale。
2. 写完不让原模型自夸，而是拉另一家模型交叉审查，还可按多种屏幕尺寸检查 UI，输出带裁决的 `.100x/REPORT.html`。
3. `/100x-overnight` 可在时限内多版本试错，无改进就回滚；碰到额度上限就把进度写入 `.100x/STATE.md`，之后 `/100x-continue`。

另有 `/100x-mockup` 做短时出图试水。仓库带 CI。作者强调：工具从打过 SHA-256 的 pinned release 安装，README 本身不内嵌下载命令。

## Recipe / links
- Repo: https://github.com/DeadInternetStudios/100x-engineer-skill（1,889★，MIT，beta）
- 安装说明（含校验和）：[docs/install.md](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/main/docs/install.md)
- 也可先按文档装好 `100x` 工具，再拉技能并链接：
  ```bash
  npx skills add DeadInternetStudios/100x-engineer-skill --skill '*' -g
  100x install
  ```
  然后在 agent 里运行 `/100x-setup`（会按套餐选择构建模型和审查模型）。
- 主技能：[skills/100x/SKILL.md](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/main/skills/100x/SKILL.md)

## Why it made the cut
场景清楚，技能包和验证账本都能打开核对，和已收的 [gstack](gstack.md) / [Superpowers](superpowers.md) 互补：这边强调形式化小块验证 + 第二模型监工，而不是只靠提示词或人工 review。仓还在 beta，安装走 pinned release；作者的产能数字按自我陈述记下。
