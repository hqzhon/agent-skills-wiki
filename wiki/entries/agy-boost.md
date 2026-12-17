# AGY BOOST（10 个带测试的省额度技能：精简用量、交接文档、本地脚本零 token 检查）

**Tags:** quota, token-saving, handoff, antigravity, gemini-cli, secret-scan, skill-pack
**Source:** [@sayandeep0212](https://x.com/sayandeep0212/status/2132936428522996205) · 2026-12-16 04:30（Asia/Shanghai）
**Engagement:** 作者回复帖 0 赞（作者在多条回复里求 review）。仓库 [sayandeep0212/AGY-BOOST](https://github.com/sayandeep0212/AGY-BOOST)，MIT；Star 数本轮未取到（GitHub API 限流）。

## When to use
用 Antigravity、Gemini CLI、Claude Code、Cursor 等编码 agent 时额度紧张，想少花 token 多干活；或者想在换新会话前留一份结构化交接。

## What it does
10 个短技能，按需加载，带脚本的部分在本地跑、不耗模型 token，且都有测试：
- `quota-saver`：预检快照、窄范围修改、只验证一次、简短回答
- `model-router`：先判断能否不用 LLM，再选轻/中/重档；额度耗尽时的恢复清单
- `session-handover`：读写结构化 `HANDOFF.md`（含试过失败的做法、验收标准、约束）
- `quota-guardian`：本地额度日志、日预算、消耗速度预测
- `gemini-offload`：用你自己的 Gemini API key 写提交信息、解释 diff
- `context-audit`：找出撑大上下文的文件，建议 ignore 规则
- `secret-guard`：扫描暂存改动里泄露的密钥（不打印值）
- `debug-loop-breaker` / `test-first-fix` / `pr-reviewer`：止住反复失败的修复、先写失败测试、只看 diff 按严重度审查
- README 写明了不能做的事：不能绕过或重置服务端额度，也不能解锁套餐外的模型。

## Recipe / links
- `git clone https://github.com/sayandeep0212/agy-boost.git && cd agy-boost`
- `python install.py --doctor`（只读检查）→ `python install.py --list` → `python install.py`（装到 `./.agents/skills`）或 `--preset strict-quota`
- 需 Python 3.8+（仅标准库）和 git

## Why it made the cut
满足 ①②③：配方具体、场景清晰、有脚本和测试，边界也写得诚实。社区信号很弱，按配方质量收录。
