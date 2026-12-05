# COMSOL Skills（经 mphserver 驱动 COMSOL 建模与仿真）

**Tags:** science, comsol, simulation, engineering, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2129124677062914054) · 2026-12-05 16:04（Asia/Shanghai）
**Engagement:** 第三方介绍 14 赞 / 3 转 / 9 收藏；仓库 [2p1c/comsol-skills](https://github.com/2p1c/comsol-skills) 现 57★ / 6 forks，MIT。2026-05 建仓，2026-12-04 仍有推送（v2.1.0）。

## When to use
要让编码 agent **直接操作**本机或远程的 COMSOL Multiphysics（经 `mphserver` 与官方 Java API）时用：查看或改已有模型、设参数、建几何、跑研究并导出可视化。需要 COMSOL Multiphysics 6.2+ 和有效许可证。不需要额外的 Python 包或第三方 Java 库。

第一次在本机启动 `mphserver` 时，COMSOL 会要求交互式登录一次以保存凭据；之后可用 `-login never`。

## What it does
[`skills/comsol/SKILL.md`](https://github.com/2p1c/comsol-skills/blob/master/skills/comsol/SKILL.md) 把一次交互定为一份 Java 文件：连接、读模型 tag、改模型、断开。几何走 model card；`scripts/ensure-server.sh` 在本地端口空闲时自动拉起 `mphserver`（可用 `COMSOL_AUTO_START_SERVER=0` 关闭）。技能会做通知式更新检查，未经允许不覆盖已安装副本。

v2.0.0 起从原来的 mph Python 技能改成无第三方包的 Java 客户端-服务器路径。

## Recipe / links
- Repo: https://github.com/2p1c/comsol-skills（57★，MIT）
- 技能：https://github.com/2p1c/comsol-skills/blob/master/skills/comsol/SKILL.md
- 安装（需本机或远程 COMSOL）：
  ```bash
  git clone https://github.com/2p1c/comsol-skills.git
  cd comsol-skills
  node scripts/install-skill.js
  # 或：npx skills add 2p1c/comsol-skills -g
  # 或：npm install @2p1c/comsol-ai
  # Claude Code：/plugin marketplace add 2p1c/comsol-skills && /plugin install comsol@comsol-skills
  # Codex：$skill-installer install https://github.com/2p1c/comsol-skills/tree/master/skills/comsol
  ```

## Why it made the cut
可安装的仿真技能，有 `SKILL.md`、安装器、自动拉起服务器的脚本和近期 v2.1.0 更新；与已收的 CST、LTspice、orcad-mcp、Abaqus、Zemax 等路径互补，对准的是 COMSOL。运行前必须自备商业许可证。
