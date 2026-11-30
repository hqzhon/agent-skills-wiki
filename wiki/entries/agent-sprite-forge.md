# Agent Sprite Forge（一张原画做成游戏精灵与地图）

**Tags:** gamedev, sprites, pixel-art, animation, maps, skill-pack
**Source:** [@Xingeai](https://x.com/Xingeai/status/2127289759655440631) · 2026-11-30 15:41（Asia/Shanghai）
**Engagement:** 介绍帖 1 赞；仓库 [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) 现 6,178★ / 626 forks，MIT。2026-04-23 建仓，最近推送停在 2026-11-13。

## When to use
先核准一张角色原画，再为 walk / run / attack 等动作各生成一段图生视频，并用脚本抠图、对位、挑循环、重新计时，导出到 Godot、Aseprite 或网页游戏时用。也可以走 pixel looks（按参考精灵读回真实像素网格）或 hibit（先画平涂再像素化）。不要直接让图像模型「画一张像素风立绘」——仓库用例子说明，那种图看起来像像素，格子却对不齐、颜色极多。它和已收录的 [sprite-gen](sprite-gen.md)（静帧做成精灵表 / 透明循环）、[spritecast](spritecast.md)（按镜头角度出 8 向图）、[sprite-stacking](sprite-stacking.md)（四视图叠成伪 3D）不是同一条流水线。

## What it does
一组互相关联的 5 个技能（目录要放在一起，脚本按相对路径互相调用）：

- `generate2dsprite`：核准原画、角色/道具/特效，以及 pixel looks
- `video2dsprite`：从一张核准原画为每个动作生成、闸门、循环或重定时，再打包
- `generate2dmap`：俯视 / 横版地图、图块和视差，可导出 Tiled / Godot / LDtk（Godot 与 Aseprite 的引擎导入，官方写明尚未验证）
- `generate2dmedia`：统一排出图/出视频路线（先用你配置的 API key，再退到本机已登录的 Codex 或 Grok CLI，最后才是代码绘制兜底）
- `codeart2d`：代码绘制像素/矢量，作为无出图路线时的兜底

出图和图生视频会走你自己的 OpenAI / Gemini / xAI / BytePlus / fal.ai 额度，或本机 CLI 订阅；仓库不附带密钥。特效推荐另克隆独立 MIT 项目 [pixelfx](https://github.com/patch-gg/pixelfx)（官方要求留下 CREDITS.txt）；没装就走生图路径。

## Recipe / links
- Repo: https://github.com/0x0funky/agent-sprite-forge（6,178★，MIT）
- 技能目录：https://github.com/0x0funky/agent-sprite-forge/tree/main/skills
- Claude Code（plugin；`--sparse` 只拉取清单和技能，不含展示媒体）：

```bash
claude plugin marketplace add 0x0funky/agent-sprite-forge --sparse .claude-plugin skills
claude plugin install agent-sprite-forge@agent-sprite-forge
python -m pip install "numpy>=1.26" "Pillow>=10.1" "scipy>=1.11"
```

- Codex（从同一克隆也可 `--host grok` / `--host agents`）：

```bash
git clone https://github.com/0x0funky/agent-sprite-forge.git
cd agent-sprite-forge
python -m pip install -r requirements.txt
python tools/install_skills.py --apply --host codex
```

需要 Python 3.10+；做动作视频和打包还需要 PATH 里的 ffmpeg 5.1+。装完请新开一轮 agent 会话。可先说「用 $generate2dsprite 出三张侧视原画」，核准后再让 `$video2dsprite` 做成 idle / run / attack 并导出。

## Why it made the cut
可安装的完整技能包 + 可验证的 Python 工具链，场景和「不要直接让模型画像素风」的边界清楚；6.1k★，与目录里已有的 sprite-gen / spritecast / sprite-stacking 互补，不是换了个地址的同一仓库。出图要自备密钥或已登录 CLI；引擎导入尚未全部验证，条目里标明。
