# Motion MCP（感知现有代码库的 AI 原生跨端动画引擎与 Agent Skill）

**Tags:** animation, motion, svg, state-machine, react, react-native, flutter, unity, threejs, mcp, apache-2.0, skill
**Source:** [@Its_Soumyad](https://x.com/Its_Soumyad/status/2136393352123994342) · 2026-12-25 17:27（Asia/Shanghai）
**Engagement:** 仓库 [itsoumya-d/motion-mcp](https://github.com/itsoumya-d/motion-mcp)（Apache-2.0，v0.3.0）。

## When to use
想给现有 Web、移动端或游戏代码库（React / React Native / Flutter / Unity / Three.js / R3F）加入 Rive/Lottie 级状态机微交互与动画 SVG，且要求按现有项目结构生成可审查 Diff 而非重写整页时使用。

## What it does
- **代码库感知 + 开放场景编译**：通过 `scan_codebase` 扫描现有页面与交互流，生成类 Rive 的页面状态机体验规范，经开放格式 **SceneDoc** 编译为各框架原生动画代码，并同时支持 2D 矢量与 3D 骨骼动画。
- **审查修复闭环（v0.3.0）**：内置 verify-repair 评审修复循环、React Native 帧预算检查、Unity 相机质检与 SLO 遥测，所有改动以可审查 Diff 暂存，经人工确认后再落盘。
- **配套标准 Agent Skill**：仓库内提供 `skills/motion-mcp/SKILL.md`，明确从扫描、选 SVG 档位、规划微交互到 Diff 预览与应用的完整工作流，适配 Codex / Claude Code / Cursor。

## Recipe / links
- Repo: https://github.com/itsoumya-d/motion-mcp
- SKILL.md: https://github.com/itsoumya-d/motion-mcp/blob/main/skills/motion-mcp/SKILL.md
- Release v0.3.0: https://github.com/itsoumya-d/motion-mcp/releases/tag/v0.3.0

## Why it made the cut
Apache-2.0 开源、工程化程度高（带 CI、验证修复循环与帧预算质检），把「给真实业务代码库加高级微交互」封装为 MCP + `SKILL.md` 闭环，是 Rive 闭源管线的开放替代方案。
