# ReelCue（参考视频配乐：按参考片的音乐风格给自己的片子写原创配乐 + 对点音效，保留对白）

**Tags:** video, music, soundtrack, sound-design, audio, ffmpeg, python, skill
**Source:** [@samsom32450](https://x.com/samsom32450/status/2130895896267350224) · 2026-12-10 13:22（Asia/Shanghai）；安装帖 [@samsom32450](https://x.com/samsom32450/status/2130895956271104176)
**Engagement:** 介绍帖 6 赞；仓库 [bmz404/ReelCue](https://github.com/bmz404/ReelCue) 198★ / 29 forks，MIT（示例影片与第三方采样另有授权），v1.0.0-beta.1。

## When to use
给一段已剪好的视频配原创音乐和音效：手上有一条「喜欢它配乐」的参考视频，想让配乐贴着自己片子的节奏起伏，同时保住对白。适合 YouTube / 短视频创作者、独立剪辑、游戏预告片和小团队宣传片。它不调用音乐生成服务，也不要求选风格预设。

## What it does
- 分析参考视频的音乐风格，再按目标剪辑的时间点安排音乐的推进、转折和收尾；没有参考时只用目标素材和一句情绪描述。
- 在关键动作处放音效，混音时保留对白；默认不动画面、时长和帧率。
- 本地合成 / 采样 + Python 脚本 + FFmpeg；旧配乐可用 Demucs 分离，语音对点可用 faster-whisper（均为可选）。
- 产出：带音乐和音效的成片、纯音乐版、WAV 音频、作曲计划、cue sheet 和工程文件。

## Recipe / links
- Repo: https://github.com/bmz404/ReelCue
- 技能包：[Releases](https://github.com/bmz404/ReelCue/releases) 下载 ReelCue zip，把 `reelcue` 文件夹放进项目根目录
- 依赖：Python 3.10+、FFmpeg；在 `reelcue` 目录 `python -m pip install -r requirements.txt`
- 起始提示：
  ```
  Read reelcue/SKILL.md in this project and use ReelCue to score my video.
  ```
  有参考时：「The first video is my music reference. The second is my footage. Write an original score in that style for the second video, add sound effects and keep the dialogue.」

## Why it made the cut
「用参考片定风格、用自己剪辑定时点」的配乐流程写成了可加载技能，步骤和产物清单具体，本地运行、不依赖音乐生成账号。198★、MIT。注意：技能本身 MIT，但附带的采样索引和第三方音频库授权要单独核对，发布前自己完整听一遍。
