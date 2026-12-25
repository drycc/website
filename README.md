# Working on Website

[![Build Status](https://woodpecker.drycc.cc/api/badges/drycc/website/status.svg)](https://woodpecker.drycc.cc/drycc/website)

The Drycc project welcomes contributions from all developers. Fork this
repository, make your changes, and submit a pull request with focused tests.

## Requirements

- Node.js 22 and npm
- Hugo Extended v0.151.0 installed on your `PATH`
- Python 3
- Chromium for Playwright browser checks (`npx playwright install chromium`)
- Podman for the container build and test targets

Node dependencies are locked in `package-lock.json`. Install them with `npm ci`;
Hugo is installed separately so an npm-provided binary cannot shadow the
declared version.

## Build and serve

```bash
npm ci
npm run build:production  # Hugo, Pagefind, and release verification
npm run serve             # local preview at http://localhost:1313
```

## Verification

```bash
npm test        # formatting, static/unit checks, and browser checks
make test       # the same gate in the Linux amd64 test image
make build      # canonical production build in the browser-free image
```

The container targets mount only the repository at `/src` and install locked
dependencies into `/opt/drycc/website` while building the image. They do not
install packages when a container starts.

## Continuous integration

`.woodpecker/verify.yml` runs the complete non-tag verification gate.
`.woodpecker/publish-docs.yml` retains the tag-only release flow, verifies the
generated site and required release assets, and publishes `public/` to the
existing `drycc/www.drycc.cc` destination.
