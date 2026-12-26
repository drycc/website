+++
title = "Design Documents"
description = "Before submitting a pull request which will significantly alter the behavior of any Drycc component."
+++

Before submitting a pull request that will significantly alter the behavior of any Drycc component, such as a new feature or major refactoring, write a design document and open an issue or discussion to gather feedback. Authoritative design documents live in each component repository under `docs/specs/` as `YYYY-MM-DD-<topic>-design.md`; implementation plans live under `docs/plans/`. Cross-component designs belong in `drycc/workflow`.

## Goals

Design documents help ensure project contributors:

* Involve stakeholders as early as possible in a feature's development
* Ensure code changes accomplish the original motivations and design goals
* Establish clear acceptance criteria for a feature or change
* Enforce test-driven design methodology and automated test coverage

## Contents

Design documents should contain the following sections:

### Goal

This section should briefly describe the proposed change and the motivations behind it. Tests will be written to ensure this design goal is met by the change.

This section should also reference a separate GitHub issue tracking the feature or change, which will typically be assigned to a release milestone.

### Code Changes

This section should detail the code changes necessary to accomplish the change, as well as the proposed implementation. This should be as detailed as necessary to help reviewers understand the change.

### Tests

All changes should be covered by automated tests, either unit or integration tests (ideally both). This section should detail how tests will be written to validate that the change accomplishes the design goals and doesn't introduce any regressions.

If a change cannot be sufficiently covered by automated testing, the design should be reconsidered. If there is no test coverage whatsoever for an affected section of code, a separate issue should be filed to integrate automated testing with that section of the codebase.

The tests described here also form the acceptance criteria for the change, so that when it's completed maintainers can merge the pull request after confirming the tests pass CI.

### Approval

A design document follows the same [merge approval][approval] review process as final pull requests do, and maintainers will take extra care to ensure that any stakeholders for the change are included in the discussion and review of the design document.

Once the design is accepted, the author can complete the change and submit a pull request for review. The pull request should reference the design document and close any issues it resolves.

See [Submitting a Pull Request][standards] for more information on pull request and commit message formatting.


[approval]: /topics/contribution-guidelines-submitting-a-pull-request/#merge-approval
[standards]: /topics/contribution-guidelines-submitting-a-pull-request/
