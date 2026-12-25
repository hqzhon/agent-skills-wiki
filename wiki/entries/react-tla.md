# react-tla（基于 TLA+ 有界模型与契约的 React 状态逻辑形式化验证 Skill）

**Tags:** react, formal-verification, tla-plus, testing, hooks, suspense, rsc, frontend, skill
**Source:** [@_philpl](https://x.com/_philpl/status/2135028016782705037) · 2026-12-21 23:02（Asia/Shanghai）
**Engagement:** ❤️23 🔁0 🔖18。仓库 [kitten/react-tla](https://github.com/kitten/react-tla)（62★，MIT）。

## When to use
开发复杂的 React 状态库、自定义 Hooks、Suspense/Activity、RSC/Flight、Hydration/Fizz 或 React Native 组件，仅靠常规单测难以发现并发与竞态 Bug，希望让 Agent 用形式化模型系统性证明与排错时加载。

## What it does
- **内置 `skills/react-tla/SKILL.md`**：一句话提示即可引导编程 Agent 安装 `@0no-co/react-tla`，读取技能说明并针对最棘手的有状态 Hook 或组件执行形式化验证。
- **TLA+ 有界模型 + 公共消费契约**：提供 React reconciler、hooks、Suspense、Activity、RSC/Flight、hydration/Fizz、React Native 等行为的完整契约目录与一致性测试框架（conformance harness）。
- **示例驱动**：仓库附带多份工作示例（如 `two subscribers to a settings store`），帮助 Agent 对照建模并定位边界条件缺陷。

## Recipe / links
- Repo: https://github.com/kitten/react-tla（62★，MIT）
- Skill: `skills/react-tla/SKILL.md`
- npm: `pnpm add -D @0no-co/react-tla`（CLI 为 `react-tla`）
- Quick prompt: `Use @0no-co/react-tla from npm, read its skills/react-tla/SKILL.md, then pick the trickiest stateful hook or component and prove & verify that it's implemented correctly.`

## Why it made the cut
把高门槛的 TLA+ 形式化验证封装为编码 Agent 可直接执行的 `SKILL.md` + npm CLI，面向 React 生态疑难并发 Bug 极具工程含金量。
