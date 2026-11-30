# Nyxera Anatomy（把一个动作做成可测量的解剖影片和互动页）

**Tags:** anatomy, education, video, visualization, animation, skill
**Source:** [@Nyxera0x](https://x.com/Nyxera0x/status/2127469515252588785) · 2026-12-01 02:27（Asia/Shanghai）；仓库链接亦见于 [@masamunecode](https://x.com/masamunecode/status/2127488862578708493)
**Engagement:** 作者打包帖 134 赞 / 9 转发 / 158 收藏；仓库 [Nyxera0x/anatomy](https://github.com/Nyxera0x/anatomy) 现 3★，MIT。本窗新建。与已收录的 [Anatomy](anatomy.md)（把技术概念画成等轴仪器）不是同一条；也与观察中的 annnguyentt/anatomy-reveal-skill（实物/产品揭示片）不是同一仓库。

## When to use
想把深蹲、俯卧撑、弯举这类动作讲成「切开看、并从画面里量出来」的解剖时用：先生成标本在起止姿势之间的短片，再用 OpenCV 逐帧追踪骨骼，读出关节角、力臂和肌肉缩短，最后得到一条 30 秒竖屏讲解片和一个可拖动关节、点选肌肉的互动页。不要把它当成医学建议或替代教科书测量——技能强调「量画面，而不是只抄教材」。出片需要自备图像模型和视频模型，作者估计每个动作大约 $3 生成费用。

## What it does
完整的可加载技能，带三个已做好的例子（弯举、俯卧撑、提踵）：

- 用图像模型画出湿标本的起止姿势，再用视频模型补中间运动
- `track.py` 等脚本从生成片段读角度；俯卧撑 / 提踵还会算力臂和缩短量
- 输出 1080×1350、约 30 秒、分章节带标签和音效的影片，以及可在手机上打开的本地网页

需要 Python 3、Node 18+（`npm run setup` 会装 Playwright Chromium 和字体）、PATH 上的 ffmpeg。可选 `ELEVENLABS_API_KEY` 生成配乐，没有则用自带 lo-fi 底床。

## Recipe / links
- Repo: https://github.com/Nyxera0x/anatomy（3★，MIT）
- 安装依赖并先跑一个例子：

```bash
npm run setup
pip install -r requirements.txt
python kit/make.py push-up
```

然后把新动作交给 Claude Code，例如：「按俯卧撑那个例子，把深蹲切开。先写两张图的提示词。」生成视频后再说：「追踪它，并做出影片和页面。」把 `anatomy-out/<model>/web/` 放到 http 服务下即可打开互动页。

## Why it made the cut
配方非常具体：有 SKILL.md、三个可复现例子，以及「从生成画面里测量」这条和其他解剖可视化技能不同的做法。作者介绍帖收藏过百。仓库当天新建、只有 3★，按材料完整度收录，并在条目里与已收的等轴 Anatomy 以及 anatomy-reveal-skill 区分开。
