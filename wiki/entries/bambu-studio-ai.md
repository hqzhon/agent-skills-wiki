# Bambu Studio AI（Bambu Lab 打印：找模型、建模、可打印检查）

**Tags:** 3d-printing, bambu-lab, cad, makerworld, skill
**Source:** [@hsianghui](https://x.com/hsianghui/status/2128061459393618293) · 2026-12-02 17:39（Asia/Shanghai）
**Engagement:** 介绍帖 0 赞 / 1 收藏 · [heyixuan2/bambu-studio-ai](https://github.com/heyixuan2/bambu-studio-ai) · MIT · 300★ · 根目录 SKILL.md · 有 CI；仓库徽章写明曾出现在 Bambu Lab Skill Showcase 2026

## When to use
要用已有编码 agent 在 Bambu Lab 打印机上找模型、按尺寸做参数化零件、做可打印性检查，或把纹理转成 AMS 多色文件的时候。按 Print 的是你自己；agent 只做只读状态查询。

## What it does
端到端 3D 打印技能：从 MakerWorld / Printables 搜索，或用文本/图片生成、参数化 CAD 建模，再分析修复可打印性、转 AMS 多色、预览，并在 Bambu Studio 里交给用户切片和打印。也可查询打印机与 AMS 耗材、打印进度（需同一网络下的 IP、序列号和 LAN 访问码）。脚本在 `scripts/`，输出默认写入 `./bambu-output/`。需要 Python 3.10+；Bambu Studio、Blender 4+ 和生成用 API key 为可选项。

## Recipe / links
- 仓库：https://github.com/heyixuan2/bambu-studio-ai （MIT，300★；2026-11-30 仍有推送）
- 安装：
  ```bash
  npx skills add heyixuan2/bambu-studio-ai
  cd <skill folder>    # 例如 ~/.claude/skills/bambu-studio-ai
  python3 -m pip install -r requirements.txt
  python3 scripts/doctor.py
  ```
- 技能正文：[SKILL.md](https://github.com/heyixuan2/bambu-studio-ai/blob/main/SKILL.md) · [中文说明](https://github.com/heyixuan2/bambu-studio-ai/blob/main/README.zh-CN.md)

## Why it made the cut
根目录有完整 SKILL.md 和脚本、MIT、CI，使用场景和「用户自己按 Print」的边界清楚，仓库有 300★。介绍帖几乎无互动，但材料可复核；生成模型和连接打印机需要你自己的密钥与局域网权限。
