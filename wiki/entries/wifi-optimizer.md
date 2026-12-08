# wifi-optimizer（像网络工程师一样排查 Wi-Fi）

**Tags:** network, wifi, troubleshooting, macos, windows, diagnostics, skill
**Source:** [@benou_irl](https://x.com/benou_irl/status/2129938986743243071) · 2026-12-07 22:00（Asia/Shanghai）
**Engagement:** 源帖为盘点帖；仓库 [zemul/wifi-optimizer](https://github.com/zemul/wifi-optimizer) 138★，MIT，中英 README。

## When to use
游戏 / 视频会议延迟尖峰、远程桌面卡顿、信号满格却慢、偶发掉线，或不知道路由器该设哪个信道和频宽时，让 agent 在 macOS / Windows 上排查。

## What it does
- 铁律：先只读采集，任何改配置的操作要说明做什么、为什么、副作用、怎么回滚并得到同意；分段排查（先看设备 ↔ 网关的无线最后一跳，再看宽带 / VPN / DNS）；看长尾（max、stddev、p95、>30ms 尖峰）而不是均值；一次只改一个变量再复测；报告默认打码 SSID / MAC / IP。
- 常见根因交叉检查：AirDrop / Nearby Share / 投屏导致的离频跳频、邻居 160MHz 占用 36–64、DFS 雷达信道、路由器 auto 模式、网卡 80MHz 限制、VPN/TUN 接管路由等。
- 没有路由器权限（校园、合租、公司）也能给建议。

## Recipe / links
- Repo: https://github.com/zemul/wifi-optimizer（MIT）
- 用法：让 agent「Follow https://raw.githubusercontent.com/zemul/wifi-optimizer/main/SKILL.md to troubleshoot and optimize my Wi-Fi」，或保存到 `~/.claude/skills/wifi-optimizer/SKILL.md`。

## Why it made the cut
单 SKILL.md 流程完整、有安全边界（只读优先、同意后改动）和中文触发词；138★。
