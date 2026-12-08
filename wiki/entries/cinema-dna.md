# CINEMA DNA（电影感分镜与中文视频提示词）

**Tags:** video, storyboard, cinematography, prompt, image-generation, chinese, skill
**Source:** [@dextune](https://x.com/dextune/status/2130076136139092359) · 2026-12-08 07:05（Asia/Shanghai）
**Engagement:** 源帖互动很少（1 赞 / 2 收藏）；仓库 [dacnay816y62-hub/cinema-dna-21x9x3](https://github.com/dacnay816y62-hub/cinema-dna-21x9x3) 1,658★ / 151 forks，当前 v3.2.3，**仓库未附许可证**。

## When to use
要把剧情、人物、场景或参考图变成电影感静帧、三联 / 九镜分镜，或写出完整中文视频提示词（构图、机位、光、色彩、胶片质感、连续性、运镜）时用。适合图像 / 视频生成的前期导演工作。只做分镜和提示词时不需要生成后端；真正出图 / 出视频要有可用的图像或视频后端。

## What it does
- 先定交付物再开工：单张静帧、三联、九镜（3×3 拼版）、分镜视频提示词 / 运镜方案，静帧数、剪辑镜头数、生成片段数分开算，不擅自扩大任务。
- 剧情与参考角色：完整故事默认忠实分镜；一句开放命题可原创；每张输入标记用途（灵感 / 画风 / 人物 / 场景 / 产品 / 剧情锚帧）。
- 电影感来自机位、人物与空间关系、可见动作、实际光源和剪辑，而不是形容词或颗粒滤镜。
- 视频提示词默认用全中文固定模板填完九栏交付；默认横向 2.39:1（21:9 是 7:3，不混用）。
- 附离线 HTML 工作台、分镜预演台和赛车短片实战案例；`jimeng/` 下有即梦用的宽银幕分镜子技能。

## Recipe / links
- Repo: https://github.com/dacnay816y62-hub/cinema-dna-21x9x3（未标许可证）
- skills CLI：`npx skills add dacnay816y62-hub/cinema-dna-21x9x3 --skill cinema-dna-21x9x3`
- 手动：`git clone --depth 1 https://github.com/dacnay816y62-hub/cinema-dna-21x9x3.git ~/.agents/skills/cinema-dna-21x9x3`
- 调用：`$cinema-dna-21x9x3`，例如「用电影感 skill 做一组九镜，附中文视频运镜提示词」。

## Why it made the cut
SKILL.md 3.2 版规则具体（交付物表、参考角色标记、中文固定模板、比例规则），场景清楚，仓库 1.6k★ 且带案例与工作台可验证。注意未附许可证，商用前需确认。
