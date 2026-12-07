# QA Skills（50 个测试与 QA 自动化技能）

**Tags:** testing, qa, playwright, cypress, ci, skill-pack
**Source:** [@tranngocthuycom](https://x.com/tranngocthuycom/status/2129738913401151521) · 2026-12-07 08:45（Asia/Shanghai）
**Engagement:** 源帖为 Argusic 自动安装实测转述，互动很少（1 赞 / 1 收藏 / 2 回复）；仓库 [petrkindlmann/qa-skills](https://github.com/petrkindlmann/qa-skills) 327★ / 55 forks，MIT。2026-03-23 建仓，最近推送 2026-11-16。

## When to use
要让编码 agent 在项目里**写、补或整理测试**时用：Playwright / Cypress 端到端、API / 单元 / 移动端测试，基于风险的测试策略，CI 接入与测试环境，无障碍、视觉回归、性能，以及邮件、支付、埋点这类容易漏测的流程。只需要其中几项时按名单独装，不必整包装。

## What it does
50 个遵循 Agent Skills Standard 的独立技能，覆盖从测试策略、用例管理、回归集整理，到 AI 辅助生成用例、缺陷分诊、agent 驱动浏览器测试和 QA 看板。README 称基于 6+ 个生产站点的 QA 自动化经验，Playwright 优先。适用 Claude Code、Codex、Cursor、Gemini CLI、VS Code 等支持该标准的 agent。

## Recipe / links
- Repo: https://github.com/petrkindlmann/qa-skills（MIT，327★）· 网站 https://qa-skills.com
- 全部安装：
  ```bash
  npx skills add petrkindlmann/qa-skills
  ```
- 只装需要的（推荐）：
  ```bash
  npx skills add petrkindlmann/qa-skills playwright-automation test-strategy
  ```
- 也可 `git clone` 或 `git submodule add` 到 `.skills/qa-skills`，或单独下载技能文件夹。

## Why it made the cut
有完整仓库和可按名安装的技能清单（①），使用场景明确（②），仓库与第三方安装实测可查（③）；327★ / 55 forks 的社区信号尚可。源帖本身是自动化测评账号的转述，热度不作依据。目录里另有 naodeng/awesome-qa-skills（335★，PolyForm Noncommercial，非商用许可）未收录，商用项目优先看本条的 MIT 包。
