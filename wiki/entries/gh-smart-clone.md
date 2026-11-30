# gh-smart-clone（按身份整理 agent 的本地仓库）

**Tags:** cli, github, workspace, git, skill
**Source:** [@trevin](https://x.com/trevin/status/2127466187890319669) · 2026-12-01 02:14（Asia/Shanghai）
**Engagement:** 0.5.0 更新帖 6 赞 / 12 收藏；仓库 [tmchow/gh-smart-clone](https://github.com/tmchow/gh-smart-clone) 现 13★ / 1 fork，MIT。2026-06 建仓，本窗前夕仍有推送，带测试工作流。

## When to use
编码 agent 或你自己需要克隆 GitHub 仓库，而且希望检出路径能分清「自己的项目 / 上游身份 / 只读查看 / 准备提 PR 的贡献克隆」，不必每次再告诉 agent 仓库放哪时用。它是 GitHub CLI 扩展，仓库里附带 agent skill，让 agent 知道何时用普通克隆、`--oss`、`--contribute` 或 `--group`。不要把它当成又一个 `gh repo clone` 的简单包装——重点是用 GitHub 元数据编码工作区关系。

## What it does
`gh` 扩展会按规范布局放置检出：第一方仓库在你的账号目录下，fork 放在上游项目身份下，外部只读查看进 `oss/`，相关多仓可用 `--group` 收进同一文件夹。0.5.0 起增加：

- `locate`、`list`、`doctor`：离线查找和检查已有检出
- 各命令的 `--json` 输出，方便 agent 解析
- `gh smart-clone init zsh|bash|fish`：提供 `gsc` 克隆并切目录的辅助函数
- 更稳的 `--contribute`：保护上游不被误推、设置默认上游、尊重 SSH/HTTPS 和 GitHub Enterprise
- 可直接粘贴 PR、issue、tree 或 SSH URL，并对归档 / 只读仓库做护栏

装上附带的 agent skill 后，agent 克隆仓库时应自动走这套布局。

## Recipe / links
- Repo: https://github.com/tmchow/gh-smart-clone（13★，MIT）
- 安装扩展（需已安装 [GitHub CLI](https://cli.github.com/)）：

```bash
gh extension install tmchow/gh-smart-clone
```

把仓库里的 `skills/gh-smart-clone` 拷到你的 agent skills 目录，或按 README 的 Agent Skill 一节安装。之后让 agent 克隆仓库即可，不必再指定本地路径。

## Why it made the cut
场景清楚：解决「agent 把仓库克隆到乱七八糟的目录」这件事，有可安装的 `gh` 扩展、测试和附带 SKILL。仓库已存在数月，不是当天新建的空壳。本窗帖热度一般、星数也不高，按完整工具 + 技能收录。
