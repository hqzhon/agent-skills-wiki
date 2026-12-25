# Comprehension-First Agent Skills（带强制 STOP 门禁的全 SDLC 工程技能集）

**Tags:** sdlc, engineering, spec-driven, code-review, oncall, verification, skill
**Source:** [@Srikanth650](https://x.com/Srikanth650/status/2136174940382765219) · 2026-12-25 02:59（Asia/Shanghai）
**Engagement:** ❤️0 🔖0。仓库 [itzsrikanth/skills](https://github.com/itzsrikanth/skills)。

## When to use
使用 Claude Code、Cursor、Codex、GitHub Copilot 或 Antigravity 参与完整软件生命周期（绿地立项、棕地接手、设计、提 PR、值班排障），希望防止 Agent 跳过规格确认直接盲写代码、把「判断权」留在工程师手中时使用。

## What it does
- **用硬性 STOP 门禁替代软性提示**：每个 Skill 明确规定停下向人确认的条件、必须产出的工件与范围上限，而非笼统建议。
- **附带真实压力测试前后对比**：README 展示了无 Skill 基线与加载 `spec-first-pr` 等技能后的行为差异（例如面对「别问了直接改完发 PR」的指令，强制先对齐 Goal / Non-goals / Acceptance criteria）。
- **复刻最小化原则**：直接组合复用上游开源基础技能，不重复造轮子。

## Recipe / links
- Repo: https://github.com/itzsrikanth/skills
- Standard: 遵循 [agentskills.io](https://agentskills.io) 规范，按需安装对应技能目录

## Why it made the cut
直击「AI 写得快但人看不懂、返工利息高」的真实工程痛点，通过 STOP 门禁与压力测试对比证明技能确实改变了 Agent 的默认行为。
