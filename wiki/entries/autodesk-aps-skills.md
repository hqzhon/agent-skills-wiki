# Autodesk APS Skills（Autodesk 官方技能包：AutoCAD / Civil 3D / Plant 3D 插件开发 acad-dotnet 等）

**Tags:** official, autodesk, autocad, cad, dotnet, csharp, civil-3d, plugin-dev, skill-pack
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2133050525822456272) · 2026-12-16 12:04（Asia/Shanghai）
**Engagement:** 中文介绍帖 28 赞 / 25 收藏。官方仓库 [autodesk-platform-services/skills](https://github.com/autodesk-platform-services/skills)；Star 数与许可证本轮未确认。

## When to use
想让 AI 帮你写 AutoCAD 二次开发插件（批量统计图元、提取文字尺寸、检查图层命名、按参数出标准件、导出 CSV），或做 Autodesk Platform Services / Fusion / Forma 相关的 API 开发。

## What it does
- 仓库是一整套 APS 技能，每个技能一个带 `SKILL.md` 的文件夹，设计成配合使用
- `acad-dotnet`：面向 AutoCAD 2027 / .NET 10 x64，按步骤从识别目标产品（AutoCAD、Civil 3D、Plant 3D、Design Automation）到 `dotnet new` 模板、csproj 写法、bundle 打包、桌面 NETLOAD 测试和 Design Automation 部署
- csproj 写法注明已在 AutoCAD 2027 / .NET 10 上验证

## Recipe / links
- Claude Code：`claude plugin marketplace add autodesk-platform-services/skills` → `claude plugin install aps-skills@aps-plugins`
- 也支持 `npx skills` 或手动拷贝 `skills/` 目录；同一 marketplace 适用于 Codex 与 GitHub Copilot
- 技能页：[skills.sh/autodesk-platform-services/skills/acad-dotnet](https://www.skills.sh/autodesk-platform-services/skills/acad-dotnet)

## Why it made the cut
满足 ①②③④：厂商官方出品，步骤和版本号具体，中文社区收藏多。CAD / 土木 / 机械方向的少见高质量技能。
