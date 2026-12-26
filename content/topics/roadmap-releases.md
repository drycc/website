+++
title = "Releases"
description = "Drycc's release model allows applications to record and roll back to previous versions."
+++

Drycc uses a [continuous delivery][] approach for creating releases. Every merged commit that passes
testing results in a deliverable that can be given a [semantic version][] tag and shipped.

The `main` branch of a project should always work. Only changes considered ready to be
released publicly are merged.

## Components Release as Needed

Drycc components release new versions as often as needed. Fixing a high priority bug requires the
project maintainer to create a new patch release. Merging a backward-compatible feature implies
a minor release.

By releasing often, each component release becomes a safe and routine event. This makes it faster
and easier for users to obtain specific fixes. Continuous delivery also reduces the work
necessary to release a product such as Drycc Workflow, which integrates several components.

"Components" applies not just to Drycc Workflow projects, but also to development and release
tools, to Container base images, and to other Drycc projects that do [semantic version][] releases.

## Workflow Releases

Drycc Workflow is released by tagging the integration repository, which assembles the released
component chart versions into the umbrella chart and publishes the installer scripts. Releases
are scheduled as needed; planning is coordinated through GitHub milestones and
[GitHub Discussions][discussions].

## Semantic Versioning

Drycc releases comply with [semantic versioning][semantic version], with the "public API" broadly
defined as:

- REST, gRPC, or other API that is network-accessible
- Library or framework API intended for public use
- "Pluggable" socket-level protocols users can redirect
- CLI commands and output formats

In general, changes to anything a user might reasonably link to, customize, or integrate with
should be backward-compatible, or else require a major release. Drycc users can be confident that
upgrading to a patch or to a minor release will not break anything.

## How to Release a Component

The authoritative, executable procedure is the
[Workflow release runbook](https://github.com/drycc/workflow/blob/main/docs/release.md).
This section summarizes it.

### Step 1: Derive the version matrix

For each component in the Workflow chart dependency list, determine the previous version and the
commits since it on `main`:

```bash
# Previous version: GitHub release, falling back to the highest tag,
# falling back to v0.0.0 for repositories with no releases at all.
gh api repos/drycc/{repo}/releases/latest --jq .tag_name
git ls-remote --tags https://github.com/drycc/{repo}.git

# Commits since the previous version on main.
gh api 'repos/drycc/{repo}/compare/{pre_version}...main' --jq '.commits[]'
```

Version numbering rules:

1. Only commits whose subject starts with a conventional prefix are counted: `feat`, `fix`,
   `docs`, `style`, `ref`, `test`, `chore`.
2. If any counted commit is a `feat`, the next version is a **minor** bump; otherwise it is a
   **patch** bump.
3. An item with no counted commits since its previous version is skipped entirely.
4. The changelog subject is the commit subject with the conventional prefix stripped; link commits
   as `github.com/drycc/{repo}/commit/{sha}`.

### Step 2: Approval gate

Present the version matrix, the proposed workflow version, and the changelog draft to the
maintainer for approval before creating any release.

### Step 3: Publish component releases

Create each component release on `main` with the GitHub release API. This creates the tag and
triggers the component's Woodpecker tag pipeline:

```bash
gh release create vX.Y.Z --target main \
  --title "Drycc {Name} Release vX.Y.Z" \
  --notes-file /tmp/opencode/{repo}-notes.md
```

Release `filer` first among components consumed downstream: the Controller chart pins the latest
filer release during its tag build. Do not push component tags with `git tag` directly; the
release API keeps tag and release atomic.

### Step 4: Wait for component CI

For every tagged component, verify both conditions:

1. The Woodpecker tag pipeline succeeded:

   ```bash
   curl -s https://woodpecker.drycc.dev/api/repos/lookup/drycc/{repo} | jq .id
   curl -s "https://woodpecker.drycc.dev/api/repos/{id}/pipelines?per_page=50" \
     | jq -r '.[] | select(.event == "tag") | "\(.number) \(.ref) \(.status)"'
   ```

2. The chart exists in the registry:

   ```bash
   helm show chart oci://registry.drycc.dev/drycc/charts/{name} --version X.Y.Z
   ```

   Component charts are published under the `drycc` Harbor project (`charts` for releases,
   `charts-testing` for non-tag builds). Infrastructure charts such as Cilium, MetalLB, and
   cert-manager are consumed from their upstream OCI registries at install time.

### Step 5: Publish the Workflow release

Push the workflow tag; the Woodpecker `publish` pipeline creates the GitHub release and uploads
the installer scripts as release assets:

```bash
git tag vX.Y.Z
git push origin vX.Y.Z
```

Wait for the platform E2E and publish pipelines to succeed, then verify the umbrella chart lock
pins the versions from Step 1:

```bash
helm pull oci://registry.drycc.dev/drycc/charts/workflow --version X.Y.Z \
  --destination /tmp/opencode/umbrella
tar xzf /tmp/opencode/umbrella/workflow-X.Y.Z.tgz -C /tmp/opencode/umbrella
grep -E '^- name|^  version' /tmp/opencode/umbrella/workflow/Chart.lock
```

Also verify the GitHub release exists and carries the `*.sh` assets, and backfill the release body
with the changelog.

### Step 6: Website release notes

Add the release note at `content/topics/release-vX-Y-Z.md` and the matching Chinese file at
`content/topics/zh-cn-release-vX-Y-Z.md`, add both topic slugs to the `releases` section in
`_data/nav.yml`, and update the homepage release cards when this is the latest release. The
`.github/workflows/deploy.yml` workflow builds the site with Zola and Pagefind Extended, downloads
the workflow and workflow-cli release assets into `public/`, verifies them with
`scripts/verify-release.sh --release-assets`, and deploys the built site to GitHub Pages at
`drycc.dev`.

### Step 7: Announce the release

Post the release notes to the Announcements category of
[drycc/workflow GitHub Discussions](https://github.com/orgs/drycc/discussions).

## Rollback

Rollback is only meaningful before downstream consumption: per component, within the release
session and before the workflow tag is pushed, delete the GitHub release and tag. Once the workflow
chart is published, published OCI charts are the public contract; recover a bad release by
shipping a patch release instead of deleting history.

[continuous delivery]: https://en.wikipedia.org/wiki/Continuous_delivery
[semantic version]: https://semver.org/
[discussions]: https://github.com/orgs/drycc/discussions
