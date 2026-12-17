# dev-disk-cleanup-pro（先只读审计、批准后才移入废纸篓的开发机磁盘清理技能）

**Tags:** macos, disk-cleanup, xcode, android, node-modules, safety, audit-first, skill
**Source:** [@FurkanVijapura](https://x.com/FurkanVijapura/status/2132891012771336562) · 2026-12-16 01:30（Asia/Shanghai）
**Engagement:** 作者回复帖 0 赞。仓库 [furkanvijapura/dev-disk-cleanup-pro](https://github.com/furkanvijapura/dev-disk-cleanup-pro) v1.4.2，MIT，有测试 CI；Star 数本轮未取到（GitHub API 限流）。作者写了 [DEV 长文](https://dev.to/furkanvijapura/i-built-an-audit-first-disk-cleaner-for-developer-macs-50f1)。

## When to use
开发用的 Mac 磁盘被 Xcode DerivedData、模拟器、Gradle、node_modules、各种包缓存撑满，想让 agent 帮你清理，但不想它乱删。

## What it does
1. 说「清理我的电脑」只会启动只读审计，列出各区域（Xcode、Android、Flutter/RN、Web/JS 缓存与 node_modules、Docker、Homebrew 等）的占用。
2. 你从清单里批准哪些，才动哪些；批准的文件移入废纸篓，不用 `rm -rf`。只有 `brew cleanup`、`docker system prune` 这类厂商命令例外，执行前也会先给你看命令。
3. 每项动手前再检查一次：审计后有变化，或被 Xcode、Gradle 等进程占用，就跳过并报告。
4. 永不提供清理：git 跟踪的文件、Docker 卷、描述文件、lockfile、缓存旁的凭据、项目钉住的 SDK 版本。
5. AI 工具历史（`~/.claude`、`~/.cursor`、`~/.codex`）和本地模型权重只报大小，不清理。

## Recipe / links
- 仓库：https://github.com/furkanvijapura/dev-disk-cleanup-pro（README 有 Claude 插件安装、其他 agent 用法和不依赖 Claude 的脚本运行方式）

## Why it made the cut
满足 ①②③：安全规则写得非常具体（先审计、移入废纸篓、动手前复查、黑名单），可以直接照搬到其他「会删文件」的技能。社区信号很弱。
