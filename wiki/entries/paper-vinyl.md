# paper-vinyl（唱片折纸）

**Tags:** animation, blender, papercraft, music-video, skill
**Source:** [@dextune](https://x.com/dextune/status/2127145583349829660) · 2026-11-30 05:00（Asia/Shanghai）
**Engagement:** 介绍帖 12 赞 / 20 书签；仓库 [Rain-dust/paper-vinyl](https://github.com/Rain-dust/paper-vinyl) 现 70★，MIT。

## When to use
要用 Codex 或 Claude Code，按一首歌的音色、节奏和乐句，做「唱针落下、纸街道从唱片沟槽旁展开」的立体纸剧场，并渲染成始终能看见整台唱机的成片。不是普通三维片，也不是没有唱机框架的剪纸动画。

## What it does
可加载的 paper-vinyl skill。先从实际录音设计世界和盘面硬件，再规划开场动作与重拍应答，把鼓点攻击对准输出帧；仓库带空白唱针底稿、街角开舞 / 控制室两套示例，以及 Blender 转盘绑定。渲染依赖 Blender、Python 和 FFmpeg，安装技能本身只需要 Git 和技能安装方式。

## Recipe / links
- SKILL.md: https://github.com/Rain-dust/paper-vinyl/blob/main/skills/paper-vinyl/SKILL.md
- 安装到 Codex（需 Git、Node.js 22.20+）：

```bash
npx --yes skills add Rain-dust/paper-vinyl --skill paper-vinyl --agent codex --copy --yes
```

  Claude Code 把 `codex` 换成 `claude-code`。也可把 `skills/paper-vinyl/` 整个目录拷进宿主技能目录。装完确认能读到 SKILL.md、Blender 模板和 `scripts/render.py`。
- 仓库另有 24 秒示例 MP4 和制作拆解。

## Why it made the cut
作者原帖把使用场景写得很具体，技能含可渲染模板和节拍对照，MIT 可核。
