# Create Paper-World Videos（真人实拍 × 复古剪纸互动短片）

**Tags:** video, animation, papercraft, live-action, short-form, chinese, skill
**Source:** [@HaileyAILabs](https://x.com/HaileyAILabs/status/2127377432504418690) · 2026-11-30 20:21（Asia/Shanghai）；仓库链接在作者第一条回复；风格参考短片见 [@HaileyAILabs](https://x.com/HaileyAILabs/status/2126887400656007302)
**Engagement:** 开源技能帖 93 赞 / 7 转发 / 85 收藏；参考短片《偷太阳的女孩》540 赞 / 65 转发 / 425 收藏。仓库 [lhlGitHub/create-paper-world-videos](https://github.com/lhlGitHub/create-paper-world-videos) 现 29★ / 7 forks，本窗新建。根目录尚未放 `LICENSE` 文件，README 写明拟采用 MIT。

## When to use
想做「真人的手、铅笔或画笔走进画面，和纸上的角色互相影响」的复古欧洲剪纸风互动短片时用：先一起打磨剧本和分镜，再按每 15 秒一段交出画面提示词、视频提示词和带制作提示词的分镜图，交给你选的视频模型去动起来。和已收录的 [Papermorph](papermorph.md)（书/课文做成剪纸片或纪录片）、[paper-vinyl](paper-vinyl.md)（黑胶纸剧场）不是同一条流水线——这边强调纸面与实拍互扰的互动语法。

## What it does
中英双语 `SKILL.md` / `SKILL.en.md`，按多轮协作而不是一次倒出全套：

1. 首次启用先用两三句话介绍风格和交付物
2. 没有主题时给出 3–4 个可选方向；已有脑洞则沿着你的想法展开
3. 逐轮打磨剧本和分镜图
4. 定稿后按每 15 秒分段交付：各镜首帧的画面提示词、视频提示词、带制作提示词的最终分镜图

推荐在 Codex 的 skills 目录使用（也会生成关键帧图）；Cursor 等支持 skill 文件夹的 agent 同样可用。出片要另接视频生成模型。仓库带预览图和参考短片 MP4。

## Recipe / links
- Repo: https://github.com/lhlGitHub/create-paper-world-videos（29★；README 拟采用 MIT，尚未加入 `LICENSE` 文件）
- 参考短片：https://x.com/HaileyAILabs/status/2126887400656007302
- 安装（任选其一）：

```bash
# Codex
cp -R create-paper-world-videos ~/.codex/skills/create-paper-world-videos

# Cursor 项目内
cp -R create-paper-world-videos .cursor/skills/create-paper-world-videos
```

然后说要用这个技能，或直接描述一支真人的手 × 剪纸短片。

## Why it made the cut
有可加载的中英技能、分阶段配方和参考成片，使用场景清楚。介绍帖和原片都有不低的社区信号。收录时需注明：许可证文件还没加上，目前只在 README 里声明拟用 MIT；出片依赖你自备的视频模型。
