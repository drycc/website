#!/usr/bin/env bash
set -euo pipefail

skip_tools=0
release_assets=0
while (($#)); do
  case "$1" in
    --skip-tools)
      skip_tools=1
      shift
      ;;
    --release-assets)
      release_assets=1
      shift
      ;;
    --)
      shift
      break
      ;;
    -*)
      echo "verify-release: unknown option: $1" >&2
      exit 2
      ;;
    *)
      break
      ;;
  esac
done

public_dir=${1:-public}
if (($# > 1)); then
  echo "verify-release: expected at most one public directory" >&2
  exit 2
fi

fail() {
  echo "verify-release: $*" >&2
  exit 1
}

[[ -d $public_dir ]] || fail "missing generated site directory: $public_dir"
[[ -f $public_dir/CNAME ]] || fail "missing public/CNAME"
actual_cname=$(cat "$public_dir/CNAME")
[[ $actual_cname == "www.drycc.cc" ]] || fail "public/CNAME must contain exactly www.drycc.cc"

root_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
for language in en zh-cn; do
  prefix=
  if [[ $language == zh-cn ]]; then
    prefix=zh-cn/
  fi
  relative_path="${prefix}docs/security/1d6a97d0.txt"
  [[ -s $public_dir/$relative_path ]] || fail "missing public/$relative_path"
  cmp -s "$root_dir/content/$language/docs/security/1d6a97d0.txt" "$public_dir/$relative_path" ||
    fail "public/$relative_path differs from its tracked source"
done

[[ -s $public_dir/pagefind/pagefind.js ]] || fail "missing public/pagefind/pagefind.js"

if ((release_assets)); then
  for asset in install.sh install-cli.sh uninstall.sh workflow-cli.txt; do
    [[ -s $public_dir/$asset ]] || fail "missing required release asset: public/$asset"
  done
fi

if ((skip_tools)); then
  exit 0
fi

hugo_bin=${HUGO_BIN:-hugo}
command -v "$hugo_bin" >/dev/null 2>&1 || fail "Hugo executable not found: $hugo_bin"
hugo_version=$($hugo_bin version)
[[ $hugo_version == *v0.151.0* && $hugo_version == *+extended* ]] ||
  fail "expected Hugo Extended v0.151.0, got: $hugo_version"

command -v pagefind >/dev/null 2>&1 || fail "Pagefind executable not found"
[[ $(pagefind --version) == "pagefind 1.6.0" ]] || fail "expected Pagefind v1.6.0"
pagefind --help | grep -q 'pagefind_extended' || fail "Pagefind Extended binary is required"

node <<'NODE'
const fs = require('node:fs');
const path = require('node:path');

if (process.env.RELEASE_CONTAINER === '1' &&
    (process.platform !== 'linux' || process.arch !== 'x64')) {
  throw new Error(`release container must be linux/amd64, got ${process.platform}/${process.arch}`);
}
const platformPackage = `@pagefind/${process.platform}-${process.arch}`;
const lock = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'package-lock.json'), 'utf8'));
const locked = lock.packages[`node_modules/${platformPackage}`];
if (!locked || locked.version !== '1.6.0') {
  throw new Error(`${platformPackage} is not locked to 1.6.0`);
}
const binary = require.resolve(`${platformPackage}/bin/pagefind_extended`);
if (process.env.RELEASE_CONTAINER === '1' && binary.startsWith("/src/")) {
  throw new Error(`release binary resolved from the bind mount: ${binary}`);
}
fs.accessSync(binary, fs.constants.X_OK);
console.log(`verified ${platformPackage}: ${binary}`);
NODE

git rev-parse --is-inside-work-tree >/dev/null 2>&1 || fail "Git metadata is unavailable"
[[ $(git rev-parse --is-shallow-repository) == false ]] ||
  fail "Git history is shallow; fetch full history for accurate last-modified metadata"
git log -1 --format=%H | grep -Eq '^[0-9a-f]{40}$' || fail "Git commit metadata is unavailable"
grep -R -q 'data-doc-lastmod' "$public_dir/docs" || fail "generated documentation has no last-modified metadata"
if grep -R -q 'datetime="0001-01-01"' "$public_dir/docs"; then
  fail "generated documentation contains zero-value last-modified metadata"
fi
