+++
title = "测试 Drycc"
description = "每个 Drycc 组件都是这样一个生态系统中的一员 - 其中许多组件相互集成 - 这使得彻底测试每个组件成为至关重要的事情。"
+++

每个 Drycc 组件都包含自己的风格检查套件、[单元测试][] 和黑盒功能测试。

组装后的平台通过 [drycc/workflow][workflow] 平台 E2E 套件（`_tests/platform-e2e.sh`）在一次性 kind 集群上进行验证。改变集群行为的组件还提供 `make test-e2e` 目标。

所有 Drycc 组件的 GitHub 拉取请求都由 [Woodpecker CI][woodpecker] 自动测试。贡献者在提议对 Drycc 代码库进行任何更改之前，应该在本地运行相同的检查。

## 设置环境 {#set-up-the-environment}

成功执行任何 Drycc 组件的单元测试和功能测试需要首先设置 [开发环境][dev-environment]。

## 运行测试 {#run-the-tests}

组件为 CI 运行的检查提供共享的 Make 目标：

```
$ make test-style
$ make test-unit
$ make test
```

`make test` 运行仓库的完整测试套件。如果仓库记录了基于 kind 的 E2E 套件，在更改影响真实集群行为时还应运行 `make test-e2e`。组件构建和测试通常在共享的 `go-dev` 或 `python-dev` 容器镜像中运行；当目标需要时，请按照组件 `AGENTS.md` 设置 `DEV_REGISTRY` 和 `CODENAME`。

要执行平台集成测试，请参考 [drycc/workflow][workflow] 仓库的 `_tests/README.md`。

[单元测试]: http://en.wikipedia.org/wiki/Unit_testing
[功能测试]: http://en.wikipedia.org/wiki/Functional_testing
[集成测试]: http://en.wikipedia.org/wiki/Integration_testing
[workflow]: https://github.com/drycc/workflow
[woodpecker]: https://woodpecker.drycc.dev
[持续集成]: http://en.wikipedia.org/wiki/Continuous_integration
[dev-environment]: /topics/zh-cn-contribution-guidelines-development-environment/
