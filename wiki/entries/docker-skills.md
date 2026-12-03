# Docker Skills（官方）

**Tags:** official, docker, containers, compose, skill-pack
**Source:** [@fgchiu](https://x.com/fgchiu/status/2128096806093615223) · 2026-12-02 19:59（Asia/Shanghai）
**Engagement:** 来自盘点帖 4 赞；仓库 [docker/skills](https://github.com/docker/skills) 现 662★，Apache-2.0。2026-03-27 建仓，2026-12-02 仍有推送。有 CI 与 OpenSSF Scorecard。

## When to use
让编码 agent 写/加固 Dockerfile、维护 Compose、在 Docker Sandboxes 里跑 agent，或编写 Docker Agent 的 `agent.yaml` 时用。技能按 Docker 产品分组，任务匹配描述后直接加载。

## What it does
官方知识技能，目录由 `catalog.yaml` 生成，覆盖：

- Dockerfile & Build：容器化、优化与加固镜像
- Docker Compose：多容器编排
- Docker Sandboxes：用 `sbx` CLI 在隔离微 VM 里跑编码 agent
- Docker Agent：从 `agent.yaml` 编写、运行到发布
- Cross-Product：`docker-docs`（实验性，查 Docker 文档）

部分技能标了 experimental，schema 可能还会变。官方文档为各客户端写了安装入口。

## Recipe / links
- Repo: https://github.com/docker/skills（662★，Apache-2.0）
- 文档：https://docs.docker.com/ai/skills/install/
- 安装：
  ```bash
  npx skills add docker/skills
  ```
  Claude Code：`/plugin marketplace add docker/skills`，再 `/plugin install docker-skills@docker`。也可用 `npx skills add docker/skills --list` 先浏览。

## Why it made the cut
Docker 官方包，有目录、CI 和跨客户端安装说明。本窗由盘点帖带出，属于此前漏收的官方技能包。
