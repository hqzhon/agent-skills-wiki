# douyin-open-cli（抖音开放平台官方 CLI 与配套 Skill）

**Tags:** official, douyin, social, cli, chinese, skill
**Source:** [@xiaomovps](https://x.com/xiaomovps/status/2128747290336854293) · 2026-12-04 15:04（Asia/Shanghai）
**Engagement:** 源帖 5 赞 / 7 收藏；作者称已在云电脑用官方安装指南装到 1.0.3，扫码授权跑通，并确认安装器会把配套说明写入 `~/.agents/skills/douyin-open-cli/`。官方安装脚本会校验归档内必须包含 `skills/douyin-open-cli/SKILL.md`。无公开 GitHub 仓库，技能随官方安装包分发。

## When to use
要用编码 agent 连接自己的抖音账号，做作品查看与复盘、搜索（含以图搜内容）、评论互动、草稿/投稿，或管理官方「AI 分身」和音色时用。这是抖音开放平台官方 CLI，不是第三方自动化脚本。写入类操作应先预览、经你确认再执行；不要一上来全自动发帖或回评。部分介绍帖称扫码登录有效期约 1 天，以官方说明为准。

## What it does
安装器同时放入 CLI（默认 `~/.local/bin/douyin-open-cli`）和可加载 Skill（默认 `~/.agents/skills/douyin-open-cli/`）。支持 macOS、Linux 和 Windows（Intel/AMD 与 ARM64）。授权走 `douyin-open-cli auth login`，用抖音 App 扫码。介绍帖与实测提到的能力包括：作品列表/详情与文案提取、上传与投稿、评论查看与回复、综合搜索与以图搜、账号喜欢/收藏/关注与观看历史，以及创建或配置 AI 分身和音色。能用哪些命令还取决于账号开通的接口权限。

## Recipe / links
- 官方安装指南：https://lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/douyin-open-cli-installation-guide.md
- macOS / Linux：
  ```sh
  tmp_dir="$(mktemp -d)"
  curl --fail --location --proto '=https' --proto-redir '=https' \
    'https://lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/install.sh' \
    --output "$tmp_dir/install.sh" &&
  sh "$tmp_dir/install.sh"
  ```
  若命令找不到，把 `export PATH="$HOME/.local/bin:$PATH"` 写入 shell 配置。自定义目录可用 `--bin-dir`、`--skills-dir`。
- 登录：`douyin-open-cli auth login`（抖音 App 扫码）。不用时在抖音「授权管理」里撤回。
- 和已收录的 [bilibili-douyin-notes](bilibili-douyin-notes.md) 不是同一项目：那边是给视频做课堂笔记，这边是官方账号操作 CLI + Skill。

## Why it made the cut
上一窗只看到官方 CLI 和安装指南、未见可加载 `SKILL.md`，当时记下待官方放出 skill 再单列。本窗官方安装指南和安装脚本都写明会安装配套 Skill，源帖也做了本机/云电脑验证。官方来源、使用场景清楚，写入操作有确认边界。
