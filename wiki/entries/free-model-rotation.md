# free-model-rotation（免费大模型路由：钉死使用顺位 + 每周小基准 + 按证据轮换）

**Tags:** llm-routing, free-models, openrouter, gateway, operations, benchmark, cost-saving, japanese, skill
**Source:** [@Dejavufs](https://x.com/Dejavufs/status/2130483164422492548) · 2026-12-09 10:02（Asia/Shanghai）（介绍帖；仓库地址在同作者[回复](https://x.com/Dejavufs/status/2130483432149098853)）
**Engagement:** 介绍帖 0 赞 / 0 收藏；仓库 [tadshino/free-model-rotation-skill-for-ai-agents](https://github.com/tadshino/free-model-rotation-skill-for-ai-agents) 46★ / 6 forks，MIT，12-06 建库。

## When to use
用 OpenRouter、Groq、Google AI Studio、NVIDIA NIM 等免费渠道给 agent 供模型，但担心免费额度缩水、模型下线、质量漂移，或网关「自动路由」在任务中途悄悄换模型时用。适合需要长期稳定跑免费模型、又不想把大量 token 花在检查上的个人或小团队。

## What it does
- **使用顺序表是唯一正本**：按角色写死第 1 / 2 / 3 选择、候选池和更换日志；每个任务显式指定模型，禁止网关 auto 模式。
- **每周基准**：固定 3 个可客观判分的小任务（如从发票句子抽取金额、算术应用题、只输出 JSON 的摘要），每条候选路线 1–2 次、输出 ≤512 token，每周一次、全部候选合计约 ≤60 次小调用；记录通过数、延迟中位数、错误数并留历史。
- **更换规则**：连续两周全部失败或通过率明显下降 → 降级，下一个候选上位；模型下线（404 / 官方公告）→ 立即移除；生产日志里某路线错误占多数 → 先临时降级并报告；新模型必须经过目录核对 → 一次人工冒烟 → 基准跑两周 → 才晋升，不能直接当主力。
- **月度调查**：查新免费模型、新免费额度、下线和条款变化（限流、商用条款、身份验证），以官方目录 / API 等一手来源核实。

## Recipe / links
- Repo: https://github.com/tadshino/free-model-rotation-skill-for-ai-agents
- 主体：根目录 `SKILL.md`；README 有日文和英文（`README.en.md`）；顺位表模板 `templates/usage-order-template.md`；另有 `AGENTS.md`
- 用法：把仓库放进 agent 的技能目录，让 agent 读 SKILL.md，按模板建立自己的使用顺序表。

## Why it made the cut
SKILL.md 给出可执行的运营配方：钉死顺位、固定小基准、量化的升降级规则和月度调查，且检查本身省 token。场景清楚（免费模型运维），仓库 MIT、46★。介绍帖无互动，收录依据是仓库内容。
