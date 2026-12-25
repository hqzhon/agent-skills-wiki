# google/skills（Google 官方 244 个产品与开发者 Agent Skills 总仓）

**Tags:** official, google, cloud, ads, analytics, developers, apache-2.0, skill-pack
**Source:** [@EarlChen001](https://x.com/EarlChen001/status/2135673339599544481) · 2026-12-23 17:46（Asia/Shanghai）
**Engagement:** ❤️12 🔁0 🔖3。仓库 [google/skills](https://github.com/google/skills)（帖文提及约 26.8k★，Apache-2.0）。

## When to use
开发或运维涉及 Google 生态产品（Google Cloud、Google Ads、Analytics、开发者工具、身份认证与平台设备），希望按需直接加载 Google 官方维护的标准化 `SKILL.md` 而不是手写过时文档提示词时使用。

## What it does
- **六大官方技能域**：收录约 244 个技能文件（总计约 29MB），按 Cloud（云）、Ads（广告）、Analytics（分析）、Developers（开发者）、Identity（身份）、Platform & Devices（平台与设备）六大类组织。
- **官方一等公民维护**：由 Google 官方仓库统一发布，可直接按单个子目录挑选安装（如此前已单独收录的 `migrate-to-rust`、Google Cloud HPC 等技能均源自此总仓）。
- **低门槛按需接入**：支持通过 `npx skills add` 或克隆后挑选所需子技能加载到 Claude Code、Codex、Gemini CLI 等主流 Agent。

## Recipe / links
- Repo: https://github.com/google/skills（Apache-2.0）
- 按需安装示例：
  ```bash
  npx skills add google/skills
  ```

## Why it made the cut
目前体量最大、覆盖面最全的大厂官方 Agent Skills 总仓之一（244 个技能、Apache-2.0），作为主索引入口方便开发者一站式检索 Google 全系官方技能。
