# Agent Toolkit for AWS（官方：在 AWS 上构建、部署和管理）

**Tags:** official, aws, cloud, mcp, skill-pack
**Source:** [@Kent60921_0x](https://x.com/Kent60921_0x/status/2127927007858045431) · 2026-12-02 08:45（Asia/Shanghai）
**Engagement:** 出现在 GitHub 早报盘点中（该帖 0 赞 / 0 收藏），不是 AWS 官方发帖 · [aws/agent-toolkit-for-aws](https://github.com/aws/agent-toolkit-for-aws) · Apache-2.0 · 3,715★

## When to use
要用 Claude Code、Codex、Cursor、Devin、Kiro 等编码 agent 在 AWS 上选服务、写 CDK/CloudFormation、做 serverless / 容器 / 存储 / 可观测性 / 账单，或基于 Bedrock / AgentCore 做 agent 的时候。

## What it does
AWS 官方维护的 Agent Toolkit：把 MCP server、技能和插件打包在一起，给已有编码 agent 提供工具、知识和护栏。Claude Code 可通过官方 Anthropic marketplace 安装 `aws-core`（服务选择、IaC、serverless、容器、存储、可观测性、账单、SDK 与部署）、`aws-agents`（Bedrock / AgentCore）、`aws-data-analytics`（Glue / Athena / S3 Tables 等），以及面向事件调查、代码审查和安全测试的 DevSecOps 插件。也可用 AWS CLI 的 `aws configure agent-toolkit` 接入。

## Recipe / links
- 官方仓：https://github.com/aws/agent-toolkit-for-aws （Apache-2.0，3,715★；2026-12-02 仍有推送）
- AWS CLI：`aws configure agent-toolkit`（见 [AWS CLI integration](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/aws-cli.html)）
- Claude Code 示例：`/plugin marketplace update claude-plugins-official`，再 `/plugin install aws-core@claude-plugins-official`（以及 `aws-agents`、`aws-data-analytics` 等）
- 入口：[README](https://github.com/aws/agent-toolkit-for-aws) · [文档](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/aws-cli.html)

## Why it made the cut
AWS 官方、许可证明确、文档和安装路径清楚，星数高且当天仍在更新。本窗只是出现在早报盘点里，不是官方发布帖，但材料和场景都可复核；与已收录的 [Microsoft Skills](microsoft-skills.md)、[Google Cloud Skills](google-cloud-skills.md)、[HashiCorp Agent Skills](hashicorp-agent-skills.md) 同类，属于此前漏掉的官方云厂商包。
