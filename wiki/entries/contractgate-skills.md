# contractgate-skills（纯 Markdown 零脚本的数据契约与 LLM 输出校验 Skills）

**Tags:** data-contract, json-schema, validation, security, pure-markdown, mcp, claude-code, cursor, skill
**Source:** [@__nightmoose__](https://x.com/__nightmoose__/status/2135790636661895203) · 2026-12-24 01:32（Asia/Shanghai）
**Engagement:** ❤️0。仓库 [nightmoose/contractgate-skills](https://github.com/nightmoose/contractgate-skills)。

## When to use
需要让 Agent 在数据入仓前按 YAML 数据契约校验 Webhook/事件流，或在 Agent 工作流中对 LLM 结构化 JSON 输出做严格 Schema 校验与有限次自动修复；同时对 Skill 供应链安全要求高（只接受纯 Markdown、拒绝任何本地安装脚本）时使用。

## What it does
- **`datacontractgate` 技能**：按 YAML 数据契约校验入站事件、Webhook 与管道记录（字段类型、正则、枚举、区间、必填项），决定放行、隔离或拒绝。
- **`aischemagate` 技能**：校验模型或 Agent 输出的结构化 JSON，并将具体违规项回传模型驱动客户端有限次修复循环，超限后清晰报告残留错误。
- **零门槛沙盒 + 远程 MCP**：无需人工注册表单即可免凭证试用或一键申领限时沙盒密钥，同引擎还提供免鉴权 Streamable HTTP MCP（`validate_payload`、`infer_contract`、`lint_contract`、`list_contract_templates`、`mint_sandbox_key`）。
- **供应链安全门禁**：仓库在 CI 中强制执行纯 Markdown 规则，一旦出现任何脚本或可执行文件即构建失败。

## Recipe / links
- Repo: https://github.com/nightmoose/contractgate-skills
- Remote MCP endpoint: https://www.datacontractgate.com/api/mcp
- Products: https://www.datacontractgate.com · https://www.aischemagate.com

## Why it made the cut
兼具实用数据契约/LLM 输出修复配方与「纯 Markdown + CI 禁脚本」的供应链安全实践，在近期恶意 Skill 投毒背景下具有很好的工程示范意义。
