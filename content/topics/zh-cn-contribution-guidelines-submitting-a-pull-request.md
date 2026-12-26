+++
title = "提交拉取请求"
description = "对 Drycc 项目的提议更改通过 GitHub 拉取请求进行。"
+++

## 设计文档 {#design-document}

在打开拉取请求之前，如果贡献较大，请确保您的更改也引用了设计文档。有关更多信息，请参阅[设计文档](/topics/zh-cn-contribution-guidelines-design-documents/)。

## 单一问题 {#single-issue}

当 PR 不聚焦时，很难就其优点达成一致。修复问题或实现新功能时，请避免重构附近代码或修复您注意到的潜在 bug。相反，请打开单独的问题或拉取请求。保持关注点分离可以让拉取请求更快地被测试、审查和合并。

使用 `git` 将拉取请求中的提交压缩并变基为逻辑工作单元。将测试和文档更改包含在同一提交中，以便回滚时能移除该功能或修复的所有痕迹。

大多数拉取请求会引用 GitHub 问题。在 PR 描述中（而不是提交本身）包含 `closes #1234` 这样的行。被引用的问题将在 PR 合并时自动关闭。

## 包含测试 {#include-tests}

在更改影响的层级添加或更新测试。新逻辑必须有单元测试；更改真实集群行为或 chart 接线时，组件的基于 kind 的 E2E 套件也必须覆盖。本地命令请参阅[测试](/topics/zh-cn-contribution-guidelines-testing/)。

## 包含文档 {#include-docs}

任何可能影响用户体验的 Drycc Workflow 组件更改都需要更新或补充相关文档。用户文档位于 [drycc/website][website]；请同时更新英文和中文页面，并让代码示例与当前 CLI 和 Controller API 保持同步。

## 跨仓库更改 {#cross-repo-changes}

当更改跨越多个仓库时，请在同一个交付中更新所有下游消费者。典型情况包括：`controller-sdk-go` 的更改必须在 `builder` 和 `workflow-cli` 中固定并验证；`pkg` 的更改遵循相同规则。在声称更改完成之前，请运行每个受影响仓库的测试和 E2E 套件。

## 代码标准 {#code-standards}

Drycc 组件使用 [Go][] 和 [Python][] 实现。对于两种语言，我们同意 [The Zen of Python][zen]，它强调简单胜过聪明。可读性很重要。

Go 代码应该始终使用默认设置通过 `gofmt` 运行。所有导出的函数都需要文档字符串和测试。第三方 Go 依赖通过 Go modules 管理并保持精简。

Python 代码应遵守 [PEP 8][pep8]。所有公共方法都需要文档字符串和测试；组件使用 [flake8][] 进行风格检查。

## 提交风格 {#commit-style}

我们遵循从 CoreOS 借来的提交消息约定，他们从 AngularJS 借来的。这是提交的示例：

```
feat(scripts/test-cluster): add a cluster test command

this uses tmux to setup a test cluster that you can easily kill and
start for debugging.
```

要使其更正式，它看起来像这样：

```
{type}({scope}): {subject}
<BLANK LINE>
{body}
<BLANK LINE>
{footer}
```

允许的 `{types}` 如下：

* `feat` -> 功能
* `fix` -> bug 修复
* `docs` -> 文档
* `style` -> 格式化
* `ref` -> 重构代码
* `test` -> 添加缺失的测试
* `chore` -> 维护

`{scope}` 可以是指定提交更改位置的任何内容。

`{subject}` 需要是祈使式、现在时动词："change"，而不是 "changed" 也不是 "changes"。第一个字母不应大写，并且末尾没有点 (.)。

就像 `{subject}` 一样，消息 `{body}` 需要是现在时，包括更改的动机，以及与之前行为的对比。段落中的第一个字母必须大写。

所有破坏性更改需要在 `{footer}` 中提及，更改的描述、更改背后的理由以及所需的任何迁移说明。

提交消息的任何行都不能超过 72 个字符，主题行限制为 50 个字符。这允许消息在 GitHub 以及各种 git 工具中更容易阅读。

## 合并批准 {#merge-approval}

任何代码更改 - 除了简单的拼写错误修复或单行文档更改 - 需要至少两个 [Drycc 维护者][maintainers] 接受它。维护者使用 "**LGTM1**" 和 "**LGTM2**"（Looks Good To Me）标签标记拉取请求以表示接受。

在至少一个核心维护者以 LGTM 签字之前，不能合并任何拉取请求。另一个 LGTM 可以来自核心维护者或贡献维护者。

如果 PR 来自 Drycc 维护者，那么他或她应该是关闭它的人。这保持了提交流的清洁，并让维护者在决定是否合并更改之前重新审视 PR。

一个例外是当需要紧急恢复错误提交时。如果必要，仅恢复先前提交的 PR 可以不等待 LGTM 批准而合并。

[go]: http://golang.org/
[flake8]: https://pypi.org/project/flake8/
[maintainers]: /topics/zh-cn-contribution-guidelines-maintainers/
[pep8]: https://peps.python.org/pep-0008/
[python]: https://www.python.org/
[zen]: https://peps.python.org/pep-0020/
[website]: https://github.com/drycc/website
