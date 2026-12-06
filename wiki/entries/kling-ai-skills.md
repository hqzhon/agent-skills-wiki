# Kling AI Skills（可灵官方 CLI 技能）

**Tags:** official, video, image-generation, kling, cli, skill
**Source:** [@william99048294](https://x.com/william99048294/status/2129434640490676591) · 2026-12-06 12:35（Asia/Shanghai）
**Engagement:** 回复帖 0 赞；仓库 [klingai-tech/skills](https://github.com/klingai-tech/skills) 2★ / 2 forks，根目录未见 LICENSE。最近推送 2026-12-03。

## When to use
要让 Claude Code、Codex、Copilot 等通过官方 CLI / MCP 调用可灵（Kling）做文生图、图生图、文生视频、图生视频、Omni 参考或动作控制时用。中国站（klingai.com）与国际站（kling.ai）账号、积分和任务是分开的，先确认自己的区域再装对应插件。

## What it does
可灵官方技能 `kling-cli`：经 MCP 调用 `text_to_image` / `image_to_image` / `text_to_video` / `image_to_video` / `omni_ref_video` / `motion_control` 等，拿到 `generationId` 后用 `query_tasks` 轮询，完成后取出 `works[].url`。技能本身区域中立，真正执行依赖对应区域的官方 CLI 或插件（`@klingai/cli-global` / `@klingai/cli-cn`，以及 `klingai-tech/claude-plugin` / `claude-plugin-cn`）。

## Recipe / links
- Repo: https://github.com/klingai-tech/skills（2★；根目录未见 LICENSE）
- 安装技能：`npx skills add klingai-tech/skills`
- 国际站 CLI：`npm i -g @klingai/cli-global@latest`；MCP：https://kling.ai/mcp/plugin
- 中国站 CLI：`npm i -g @klingai/cli-cn@latest`；MCP：https://klingai.com/mcp/plugin
- npm 插件包带安装脚本，需显式 `--allow-scripts`。
- 示例请求：「Use the Kling CLI skill to generate a 5-second image-to-video from this still. Use my China-region account and show the result URL when the task finishes.」

## Why it made the cut
官方技能，有明确的区域说明、安装命令和可验证的 SKILL.md。星标很少且未声明许可证，按官方材料收录；装插件前看清安装脚本权限，并分开两个区域的额度。
