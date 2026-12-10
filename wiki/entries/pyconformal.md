# pyconformal Agent Skill（共形预测：按数据形态和保证选对方法，防止校准泄漏）

**Tags:** conformal-prediction, statistics, forecasting, uncertainty, time-series, python, science, skill
**Source:** [@predict_addict](https://x.com/predict_addict/status/2130643650287710525) · 2026-12-09 20:40（Asia/Shanghai）；补充帖 [@predict_addict](https://x.com/predict_addict/status/2130663759781748940)
**Engagement:** 介绍帖 16 赞 / 7 收藏；仓库 [valeman/pyconformal](https://github.com/valeman/pyconformal) 43★，MIT，最近推送 2026-12-10 06:28（Asia/Shanghai）。

## When to use
用 pyconformal 做预测区间、预测集合、概率校准（Venn-Abers）、时间序列 / 面板共形预测、共形风险控制、FDR 选择、LLM 事实性过滤、目标检测或校准解释，或者要判断该用哪种共形方法、哪种保证成立时。

## What it does
pyconformal 在统一接口下提供 80 个估计类（110+ 方法），核心只依赖 NumPy。技能是「方法选择 + 实现手册」：

- 顶层路由表：按数据形态、目标类型和覆盖要求，给出首选方法和对应的 reference（表格回归、条件覆盖 / 高维、小样本、分位数回归、多输出 / 生存 / 因果、分类预测集、校准概率、时间序列的多种情形等）。
- 渐进披露：SKILL.md + 4 份 reference，agent 只加载需要的那一族。
- 护栏：针对编码 agent 常见错误，例如在训练集上校准（破坏有限样本覆盖）、对漂移的时间序列用静态 split conformal、打开 `clip=True` 导致形式保证失效、在提升树上选 multiplicative CQR-r 导致区间爆炸。

## Recipe / links
- Repo: https://github.com/valeman/pyconformal
- 技能：`skills/pyconformal/SKILL.md`
- 安装（README）：
  ```bash
  npx skills add valeman/pyconformal
  ```

## Why it made the cut
库内自带的方法路由技能，路由表和护栏具体，能避免会破坏统计保证的常见错误。43★、MIT；介绍帖 16 赞 / 7 收藏，起因是用户提 issue 要求。与 scipy / 统计类技能不同：这条专注「选对共形方法并保住保证」。
