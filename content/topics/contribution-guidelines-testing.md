+++
title = "Testing Drycc"
description = "Each Drycc component is one among an ecosystem of such components - many of which integrate with one another - which makes testing each component thoroughly a matter of paramount importance."
+++

Each Drycc component includes its own suite of style checks, [unit tests][], and black-box functional tests.

The assembled platform is verified on a disposable kind cluster by the [drycc/workflow][workflow] platform E2E suite (`_tests/platform-e2e.sh`). Components that change cluster behavior also provide a `make test-e2e` target.

GitHub pull requests for all Drycc components are tested automatically by [Woodpecker CI][woodpecker]. Contributors should run the same checks locally before proposing any changes to the Drycc codebase.

## Set Up the Environment

Successfully executing the unit and functional tests for any Drycc component requires that the [Development Environment][dev-environment] is set up first.

## Run the Tests

Components expose shared Make targets for the checks that CI runs:

```
$ make test-style
$ make test-unit
$ make test
```

`make test` runs the repository's full test suite. Where a repository documents a kind-based E2E suite, run `make test-e2e` as well when the change affects real cluster behavior. Component builds and tests usually run inside the shared `go-dev` or `python-dev` container image; set `DEV_REGISTRY` and `CODENAME` as described in the component's `AGENTS.md` when a target requires them.

To execute the platform integration tests, refer to the [drycc/workflow][workflow] repository's `_tests/README.md`.

[unit tests]: http://en.wikipedia.org/wiki/Unit_testing
[functional tests]: http://en.wikipedia.org/wiki/Functional_testing
[integration tests]: http://en.wikipedia.org/wiki/Integration_testing
[workflow]: https://github.com/drycc/workflow
[woodpecker]: https://woodpecker.drycc.dev
[continuous integration]: http://en.wikipedia.org/wiki/Continuous_integration
[dev-environment]: /topics/contribution-guidelines-development-environment/
