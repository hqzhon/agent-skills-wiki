# design:os 3D Blender（本机 Blender 5.2 出机械件）

**Tags:** blender, 3d, cad, mcp, skill, skill-pack
**Source:** [@hsianghui](https://x.com/hsianghui/status/2128644811091857472) · 2026-12-04 08:17（Asia/Shanghai）
**Engagement:** 介绍帖 16 赞 / 15 收藏 / 3 转 / 4 回复；仓库 [jangtrinh/design-os-3d-blender](https://github.com/jangtrinh/design-os-3d-blender) 现 126★ / 29 forks。2026-09-06 建仓，2026-11-16 仍有推送。许可证是 **PolyForm Shield 1.0.0**（源码可看，禁止用它做与本软件或作者产品竞争的产品/服务）。

## When to use
要用编码 agent 在本机 Blender 5.2 里按毫米规格生成、渲染并检查机械零件（齿轮、壳体、装配爆炸图等），再导出 STL / glTF，或做 3D 打印前的流形与壁厚检查时用。有机角色雕刻、钣金展开或 2D 动效不是它的主场。

## What it does
一套 MCP 服务器 + 可加载技能：四个工具、`AGENT_OK` 执行约定，以及 3D 打印质检门。主技能 `design-os-3d-blender` 是路由器，按需再加载 cookbook、自检脚本和伴侣技能（如 `blender-agent-core`、`blender-image-to-3d`、`img2threejs`）。README 称执行保持 100% 本机、无外部遥测。

## Recipe / links
- 仓库：https://github.com/jangtrinh/design-os-3d-blender（126★，PolyForm Shield 1.0.0）
- 文档：https://jangtrinh.github.io/design-os-3d-blender/
- 主技能：[skills/design-os-3d-blender/SKILL.md](https://github.com/jangtrinh/design-os-3d-blender/blob/main/skills/design-os-3d-blender/SKILL.md)
- Claude Code 插件：
  ```text
  /plugin marketplace add jangtrinh/design-os-3d-blender
  /plugin install design-os-3d-blender@design-os-3d-blender
  ```
- 其它 agent：clone 后运行 `python3 scripts/self_check.py` 与 `pip install .`，在 MCP 配置里把 `BLENDER_BIN` 指到本机 Blender 5.2 可执行文件。

## Why it made the cut
有完整 `SKILL.md`、MCP 和自检脚本，本机机械建模与 3D 打印质检的场景清楚。介绍帖互动一般，按仓库与配方收录。务必先读 LICENSE：PolyForm Shield 带非竞争条款，商用或二次分发前不要当成 MIT。
