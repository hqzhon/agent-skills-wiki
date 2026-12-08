# Freeze Anything（做对一次就冻成可重复跑的代码）

**Tags:** automation, workflow, productivity, skill-pack
**Source:** [@GitTrend0x](https://x.com/GitTrend0x/status/2128814216928706654) · 2026-12-04 19:30（Asia/Shanghai）
**Engagement:** 本窗来自盘点帖 3 赞，不是作者第一方发帖；仓库 [sahilthakur92/freeze-anything](https://github.com/sahilthakur92/freeze-anything) 现 8★，MIT，带 GitHub Actions 测试。

## When to use
agent 刚刚成功做完一件你会重复做的事（拉数、汇总、写报告、同步文件、运维检查等），你想说一句「freeze this」，把它写成以后不调模型也能跑的 `workflow.py` 时用。真正需要判断的步骤（摘要、分类）可标成模型步骤保留；会发送、删除或改生产的步骤默认不跑，需 `--live`。

## What it does
一组技能：`freeze-anything` 把刚才成功的步骤写成 `workflow.py` + `FROZEN.md` 并对照原结果；`freeze-run` 先 dry-run 再执行；`freeze-heal` 在退出码 3 时只修变化的那一步；`freeze-scout` 找出你反复在做、值得冻结的工作。技能要求只冻结已经成功并经你确认的运行，密钥走环境变量，不用硬编码。

## Recipe / links
- 仓库：https://github.com/sahilthakur92/freeze-anything（8★，MIT）
- 技能：https://github.com/sahilthakur92/freeze-anything/blob/main/skills/freeze-anything/SKILL.md
- 安装：`npx skills add sahilthakur92/freeze-anything`，或把 `skills/` 下各目录复制到 agent 的 skills 目录。

## Why it made the cut
配方完整、有测试和四个配套技能，使用场景清楚。星很少、本窗不是第一方发帖，按可验证配方收录，不单凭热度。
