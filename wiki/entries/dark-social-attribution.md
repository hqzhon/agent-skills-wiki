# Dark Social Attribution（还原 UTM 漏掉的社交带来的流量）

**Tags:** marketing, analytics, attribution, growth, python, skill
**Source:** [@benou_irl](https://x.com/benou_irl/status/2129938986743243071) · 2026-12-07 22:00（Asia/Shanghai）
**Engagement:** 源帖为「本周 10 个仓库」盘点（2 赞 / 1 收藏）；仓库 [sarwarner/dark-social-attribution](https://github.com/sarwarner/dark-social-attribution) 172★，LICENSE 为公有领域（Unlicense 文本）。

## When to use
分析社交内容的真实效果时用：X、Discord、Telegram、私域群、播客等渠道链接常被去掉或在 App 内打开，UTM 统计偏低。想估算某条帖子、线程、newsletter 或播客到底带来多少 Direct 流量、品牌搜索提升和转化时用。

## What it does
- 必需输入：内容事件日志（`post_id`、`timestamp`）和流量 / 转化时间序列（`timestamp`、`direct_sessions`）；可选品牌搜索量和外部事件（Product Hunt、PR、投放）作干扰项。
- 把带时间戳的内容事件和按小时 / 天的基线异常做关联，估计 dark lift、响应滞后和归因置信度，不过度宣称因果。
- 脚本只用 Python 标准库：`correlate_spikes.py`、`lag_estimator.py`、`confidence_score.py`；附示例 CSV 和报告模板。

## Recipe / links
- Repo: https://github.com/sarwarner/dark-social-attribution
- 安装：`cp -r .claude/skills/dark-social-attribution /path/to/project/.claude/skills/`，或把含 SKILL.md 的目录复制到 agent 技能目录。

## Why it made the cut
SKILL.md 写清输入列、脚本和置信度口径；增长 / 运营场景明确；仓库 172★ 可验证。源帖是盘点帖，按仓库质量收录。
