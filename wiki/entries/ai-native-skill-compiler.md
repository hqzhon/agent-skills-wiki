# AI-Native Skill Compiler（TeleAgent：将自然语言 SKILL.md 编译为低 Token 伪代码 Skill）

**Tags:** compiler, optimization, token-efficiency, pseudocode, go, cli, teleagent, meta-skill
**Source:** [@Niwatori_2233](https://x.com/Niwatori_2233/status/2135561446906015920)（补充命令帖 [2135561450991108314](https://x.com/Niwatori_2233/status/2135561450991108314)）· 2026-12-23 10:21（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [TeleAI-TeleAgent/ai-native-skill-compiler](https://github.com/TeleAI-TeleAgent/ai-native-skill-compiler)。

## When to use
维护体积较大、自然语言散文过多导致每轮消耗大量上下文 Token 且关键规则被埋没的 `SKILL.md` 技能目录，希望将其编译压缩为面向 Agent 的伪代码技能时使用。

## What it does
- **自然语言 → 伪代码编译**：通过免费开源 Go CLI（`asc`，支持自带 API Key）将人类可读的 `SKILL.md` 编译为结构化 AI-Native 伪代码技能。
- **降低上下文税**：保留核心条件分支与执行规则，减少自然语言冗余对每轮对话 Token 的持续占用。
- **工程化流水线**：可直接对整个技能目录运行编译，适合维护重型 Agent Skills 仓库的团队纳入构建流程。

## Recipe / links
- Repo: https://github.com/TeleAI-TeleAgent/ai-native-skill-compiler
- 构建与运行（Go 1.24+，BYO API Key）：
  ```bash
  go build -o asc ./cmd/asc
  cp asc.example.json asc.json
  asc compile <skill-dir> --engine llm --config asc.json
  ```

## Why it made the cut
直击重型 `SKILL.md` 的上下文 Token 膨胀痛点，提供可落地的开源 Go 编译 CLI，把“人读的文档”与“Agent 执行的伪代码技能”解耦。
