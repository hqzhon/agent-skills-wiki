# Blueprint（把平面图/草图建成会自己长出来的 Blender 房子）

**Tags:** architecture, blender, 3d, floorplan, film, skill
**Source:** [@Nyxera0x](https://x.com/Nyxera0x/status/2126703273755484551) · 2026-11-28 23:42（Asia/Shanghai）；同窗还有 [@0xKitsui 的长文实操](https://x.com/0xKitsui/status/2126692848183451959)（把三份日本传统住宅平面建成可走进的房子，并写下 6 处修正提示）
**Engagement:** 作者介绍帖约 46 赞 / 3 转发 / 9 回复 / 书签数十；仓库 [Nyxera0x/blueprint](https://github.com/Nyxera0x/blueprint) 现 171★ / 28 forks，MIT，2026-11-24 建仓。上一窗已在观察名单，本窗有第一方演示和第三方复现后单列。

## When to use
只有一张手绘草图、售楼平面或几张外观参考，想让编码 agent **按图纸把房子在 Blender 里一块块建成代码对象**，再拍出「零件落到图纸上、绕圈、走进去」的短片时用。需要本机 Blender 4.2+ 和 Python。它不是 CAD 装配（见 [OmniSolidWorks Skill](omnisolidworks-skill.md)），也不是通用 Three.js 逛场景（见 [3dviz-pro-max](3dviz-pro-max.md)）。

## What it does
技能让 agent 先把图纸读成以米为单位的墙、房间、开口和比例，再写一份 Blender 脚本：每个构件都是单独对象。对照参考渲静帧并修正差异，然后把房子在输入图纸上自行组装、配上落件音效，再走到室内。仓库自带三个示例房子（庭院宅等；庭院示例约 2,444 个零件），材料为 CC0，仓库里没有现成的房子 3D 文件——都是代码生成。第三方复现时用传统日式平面（纸墙、榻榻米、庭园比房子还大）也跑通了，但写明要 6 段修正提示。

## Recipe / links
- Repo: https://github.com/Nyxera0x/blueprint（171★，MIT）
- 安装：
  ```bash
  npx skills add Nyxera0x/blueprint -g -a claude-code
  ```
  还需要 Blender 4.2+，以及 Python 的 `pillow`（加上 `opencv-python` 等，以 README 为准）。示例资产需再跑仓库说明里的 `fetch_assets.py`。
- 技能正文：[SKILL.md](https://github.com/Nyxera0x/blueprint/blob/main/SKILL.md)
- 依赖 GPU 或租用 GPU 做成片；第三方长文写过单片成本大约一美元量级，以你自己的机器为准。

## Why it made the cut
可加载 `SKILL.md`、安装路径清楚，171★ 且本窗既有作者演示、也有他人拿更难的平面复现。从观察名单升级，和已有的 CAD / 通用 3D 场景技能分工不同。
