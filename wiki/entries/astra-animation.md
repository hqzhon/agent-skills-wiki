# astra-animation（跨镜连续运镜与逐帧质检的电影级 3D 产品片 Agent Skill）

**Tags:** video, 3d, animation, product-film, camera, audio-sync, claude-code, codex, antigravity, skill
**Source:** [@dextune](https://x.com/dextune/status/2135223810211360926) · 2026-12-22 12:00（Asia/Shanghai）
**Engagement:** ❤️2 🔁1 🔖3。仓库 [systoai-design/astra-animation](https://github.com/systoai-design/astra-animation)（260★ / 20 forks，MIT）。

## When to use
需要用 Claude Code、Codex、Antigravity 或任何支持 `SKILL.md` 的 Agent 制作电影级 3D 产品发布片、SaaS 品牌宣传片，希望解决镜头割裂、节拍对不上、渲染瑕疵没人查等问题时加载。

## What it does
- **跨镜连续运镜与实体衔接**：在场景切换间保持物体、手势与运动轨迹的连续性，自动对齐位置、尺寸、速度与镜头焦段。
- **卡点动效与原声制作**：配合 `scripts/motion.mjs` 实现音乐节拍锁定（beat-synced motion）、富有表现力的角色/吉祥物演出、物理 UI 交接以及配乐/旁白/音效混音。
- **逐帧成片验收**：内置 `scripts/check_film.py` 电影质检脚本，在交付前逐帧检查渲染质量；作者团队已用该 Skill 实际产出 97.5 秒品牌片《Everyone Gets a Team》。

## Recipe / links
- Repo: https://github.com/systoai-design/astra-animation（260★ / 20 forks，MIT，根目录含 `SKILL.md`）
- 安装（Claude Code 全局或项目级）：
  ```bash
  git clone https://github.com/systoai-design/astra-animation ~/.claude/skills/astra-animation
  # 或单项目安装：
  git clone https://github.com/systoai-design/astra-animation .claude/skills/astra-animation
  ```

## Why it made the cut
260★、MIT 开源，自带完整 `SKILL.md`、动效辅助脚本与逐帧验收脚本，并附带真实落地的 97.5 秒品牌片与音轨素材可验证效果。
