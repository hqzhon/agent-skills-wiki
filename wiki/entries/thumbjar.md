# thumbjar（Sanity 开源：用真实 iOS/Android 手机键盘测富文本编辑器的框架 + Skill）

**Tags:** testing, mobile, keyboard, ime, vitest, rich-text, ci, sanity, skill
**Source:** [@sanity_io](https://x.com/sanity_io/status/2135084414807978242) · 2026-12-22 02:46（Asia/Shanghai）
**Engagement:** ❤️7 🔁2 🔖2。仓库 [portabletext/thumbjar](https://github.com/portabletext/thumbjar)（1★，MIT）。

## When to use
维护 Web 端富文本编辑器、输入法（IME）组合输入或移动端表单，Playwright/jsdom 合成事件漏测真实 Gboard / iOS 键盘自动纠错、候选词与 DOM 变更冲突，想在 Vitest 与 GitHub Actions 中自动化复现并由 Agent 编写测试用例时加载。

## What it does
- **真实手机键盘驱动**：在 Android Emulator 里敲击真实 Gboard，或在 iOS Simulator 里敲击真实 iOS 键盘（"Nothing is simulated except the finger"），通过普通 Vitest 测试驱动，例如 `jar(context).thumb.keys('kyou').pick('今日').run()`。
- **完整事件回传**：返回最终文本、选区状态以及字段收到的每一次 `keydown` / `keyup` / `input` / `composition` 事件，专治移动端输入法组合态 Bug。
- **CI 就绪 + 配套 Agent Skill**：支持 GitHub Actions（Android 跑 `ubuntu-latest`，iOS 跑 `macos-15`），并通过 `npx skills add portabletext/thumbjar` 教会编程 Agent 按规范编写移动端键盘测试。

## Recipe / links
- Repo: https://github.com/portabletext/thumbjar（MIT）
- Install Skill: `npx skills add portabletext/thumbjar`

## Why it made the cut
由 Sanity 团队针对 Portable Text Editor 实战痛点打造，填补桌面端浏览器测试无法覆盖移动端真实 IME 的空白，且直接提供标准 `npx skills add` 技能包。
