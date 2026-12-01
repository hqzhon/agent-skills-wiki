# Storybook Skills（官方）

**Tags:** official, storybook, frontend, ui, testing, skill-pack
**Source:** [@storybookjs](https://x.com/storybookjs/status/2127823947135959460) · 2026-12-02 01:55（Asia/Shanghai）
**Engagement:** 官方账号发 Storybook 11 发布帖，191 赞 / 59 收藏 / 34 转；仓库 [storybookjs/skills](https://github.com/storybookjs/skills) 现 5★ / 0 forks，未在仓库内声明许可证。星数偏低是因为推荐安装路径是项目内的官方 CLI，而不是给这个仓点星。2026-09-13 建仓，2026-12-01 仍有推送。

## When to use
要让编码 agent 基于你现有的 Storybook 组件、文档和 stories 来改 UI，并自己跑组件测试、再交给人做可视化审阅时用。适合「用设计系统里的组件做一个登录表单 / 给新组件补 stories / 跑 component tests / 只审这一次改到的 UI 状态」。

## What it does
官方 7 个技能，安装后同时写入 Claude Code（`.claude/skills/`）和其他 agent（`.agents/skills/`），并由 `AGENTS.md` 里的 Storybook 段规定调用顺序：

- `component-docs`：先查项目里已有组件的 props、API 和 stories 示例，避免 agent 另起一套更差的组件
- `write-stories`：为新 UI 写下 stories（含 play function）
- `test-stories`：在真实浏览器里跑组件测试和无障碍检查，失败则修复再跑
- `ui-review`：把本轮改到的 UI 状态汇总成审阅页
- 另外还有 `storybook-init`、`storybook-setup`、`storybook-upgrade`

技能正文很短，完整步骤从当前安装的 Storybook 版本读取，并用 `skills-lock.json` 锁版本；`storybook upgrade` 时会一起更新技能，保证和项目版本对齐。官方也提供 Claude Code / Codex 插件（装在本机所有项目），但文档更推荐把技能提交进仓库，让全员和版本一致。

## Recipe / links
- 官方仓：https://github.com/storybookjs/skills（5★，仓库未声明许可证）
- 推荐安装（在项目根目录，与当前 Storybook 版本对齐）：`npx storybook automigrate skills`
- `storybook init` 默认会询问是否安装；从 Storybook 10 升级时，skills automigration 也只会问一次
- 文档：[Connect your agent](https://storybook.js.org/docs/11/ai/connect)
- 发布说明：[Storybook 11](https://storybook.js.org/blog/storybook-11/)

## Why it made the cut
Storybook 官方第一方技能包，发布帖互动高，官方文档写清了工作流、安装命令和版本锁定。仓库星数不多、也没有 LICENSE 文件，但材料和场景都可复核；不要只凭星数判断。和已收录的 [ui-diff](ui-diff.md)、[Vercel Agent Skills](vercel-agent-skills.md) 互补：这条连的是项目里的 Storybook 组件与 stories，而不是通用的视觉 diff 或 Next.js 性能规则。
