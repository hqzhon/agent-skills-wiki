# unspin（Ruby Unfile + vsock 轻量 Alpine Linux 虚拟机与内置 Agent Skill）

**Tags:** vm, alpine-linux, sandbox, vsock, macos, homebrew, ruby, cli, skill
**Source:** [@udzura](https://x.com/udzura/status/2135756959089590723) · 2026-12-23 23:18（Asia/Shanghai）
**Engagement:** ❤️3。仓库 [udzura/unspin](https://github.com/udzura/unspin)。

## When to use
需要在 macOS（arm64）上快速拉起隔离的 Alpine Linux 轻量客机环境，无需配置 SSH 或客机网络即可通过 vsock 串口执行命令与初始化配置，并让 AI 编程助手自主管理沙盒环境时使用。

## What it does
- **单可执行文件封装**：基于 Fluxpinel 与 Wardite/unkernel 将 VM 与 Ruby 控制器编译进原生可执行文件，通过项目目录下的 Ruby `Unfile` 声明式定义客机。
- **vsock 免 SSH 运维**：使用 `kwtty` 经 vsock 1022 端口直连客机执行命令与配置，不依赖 SSH 密钥或客机网卡。
- **内置一键安装 Skill**：`bin/unspin` 直接内嵌配套 Agent Skill，执行 `unspin install-skill` 即可写入本地供 AI Agent 调用。

## Recipe / links
- Repo: https://github.com/udzura/unspin
- Release v0.2.0: https://github.com/udzura/unspin/releases/tag/v0.2.0
- 安装命令（macOS Homebrew）：
  ```bash
  brew install udzura/tap/unspin
  unspin install-skill
  ```

## Why it made the cut
将轻量 Linux 沙盒 CLI 与 `install-skill` 原生打包在一起的范式案例，给本地 Agent 隔离执行提供了免 SSH 的新选择。
