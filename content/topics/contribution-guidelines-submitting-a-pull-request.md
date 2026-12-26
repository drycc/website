+++
title = "Submitting a Pull Request"
description = "Proposed changes to Drycc projects are made as GitHub pull requests."
+++

## Design Document

Before opening a pull request, ensure your change also references a design document if the contribution is substantial. For more information, see [Design Documents](/topics/contribution-guidelines-design-documents/).

## Single Issue

It's hard to reach agreement on the merit of a PR when it isn't focused. When fixing an issue or implementing a new feature, resist the temptation to refactor nearby code or to fix that potential bug you noticed. Instead, open a separate issue or pull request. Keeping concerns separated allows pull requests to be tested, reviewed, and merged more quickly.

Squash and rebase the commit or commits in your pull request into logical units of work with `git`. Include tests and documentation changes in the same commit, so that a revert would remove all traces of the feature or fix.

Most pull requests will reference a GitHub issue. In the PR description - not in the commit itself - include a line such as "closes #1234". The issue referenced will automatically be closed when your PR is merged.

## Include Tests

Add or update tests at the layer your change affects. Unit tests are required for new logic, and a component's kind-based E2E suite must cover changes to real cluster behavior or chart wiring. See [testing](/topics/contribution-guidelines-testing/) for local commands.

## Include Docs

Changes to any Drycc Workflow component that could affect a user's experience also require a change or addition to the relevant documentation. User-facing documentation lives in [drycc/website][website]; update both the English and Chinese pages and keep code examples in sync with the current CLI and Controller API.

## Cross-repo changes

When a change spans repositories, update every downstream consumer in the same delivery. Canonical cases are changes to `controller-sdk-go` that must be pinned and verified in `builder` and `workflow-cli`, and changes to `pkg` that follow the same rule. Run each affected repository's test and E2E suites before claiming the change complete.

## Code Standards

Drycc components are implemented in [Go][] and [Python][]. For both languages, we agree with [The Zen of Python][zen], which emphasizes simple over clever. Readability counts.

Go code should always be run through `gofmt` on the default settings. Documentation strings and tests are required for all exported functions. Third-party Go dependencies are managed with Go modules and kept minimal.

Python code should follow [PEP 8][pep8]. Docstrings and tests are required for all public methods; components use [flake8][] for style checks.

## Commit Style

We follow a convention for commit messages borrowed from CoreOS, who borrowed theirs from AngularJS. This is an example of a commit:

```
feat(scripts/test-cluster): add a cluster test command

this uses tmux to setup a test cluster that you can easily kill and
start for debugging.
```

To make it more formal, it looks something like this:

```
{type}({scope}): {subject}
<BLANK LINE>
{body}
<BLANK LINE>
{footer}
```

The allowed `{types}` are as follows:

* `feat` -> feature
* `fix` -> bug fix
* `docs` -> documentation
* `style` -> formatting
* `ref` -> refactoring code
* `test` -> adding missing tests
* `chore` -> maintenance

The `{scope}` can be anything specifying the location(s) of the commit change(s).

The `{subject}` needs to be an imperative, present tense verb: “change”, not “changed” nor “changes”. The first letter should not be capitalized, and there is no dot (.) at the end.

Just like the `{subject}`, the message `{body}` needs to be in the present tense, and includes the motivation for the change, as well as a contrast with the previous behavior. The first letter in a paragraph must be capitalized.

All breaking changes need to be mentioned in the `{footer}` with the description of the change, the justification behind the change and any migration notes required.

Any line of the commit message cannot be longer than 72 characters, with the subject line limited to 50 characters. This allows the message to be easier to read on GitHub as well as in various git tools.

## Merge Approval

Any code change - other than a simple typo fix or one-line documentation change - requires at least two [Drycc maintainers][maintainers] to accept it. Maintainers tag pull requests with "**LGTM1**" and "**LGTM2**" (Looks Good To Me) labels to indicate acceptance.

No pull requests can be merged until at least one core maintainer signs off with an LGTM. The other LGTM can come from either a core maintainer or contributing maintainer.

If the PR is from a Drycc maintainer, then he or she should be the one to close it. This keeps the commit stream clean and gives the maintainer the benefit of revisiting the PR before deciding whether or not to merge the changes.

An exception to this is when an errant commit needs to be reverted urgently. If necessary, a PR that only reverts a previous commit can be merged without waiting for LGTM approval.

[go]: http://golang.org/
[flake8]: https://pypi.org/project/flake8/
[maintainers]: /topics/contribution-guidelines-maintainers/
[pep8]: https://peps.python.org/pep-0008/
[python]: https://www.python.org/
[zen]: https://peps.python.org/pep-0020/
[website]: https://github.com/drycc/website
