#!/usr/bin/env bash
set -euo pipefail

release_assets=0
skip_tools=0
while (($#)); do
  case "$1" in
    --release-assets)
      release_assets=1
      shift
      ;;
    --skip-tools)
      skip_tools=1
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

root_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
public_dir=${1:-$root_dir/public}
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
[[ $(cat "$public_dir/CNAME") == "drycc.dev" ]] ||
  fail "public/CNAME must contain exactly drycc.dev"

[[ -f $public_dir/index.html ]] || fail "missing public/index.html"
[[ -f $public_dir/zh-cn/index.html ]] || fail "missing public/zh-cn/index.html"
[[ -f $public_dir/topics/index.html ]] || fail "missing public/topics/index.html"
[[ -f $public_dir/topics/zh-cn/index.html ]] || fail "missing public/topics/zh-cn/index.html"
[[ -s $public_dir/pagefind/pagefind.js ]] || fail "missing public/pagefind/pagefind.js"

for rel in docs/security/1d6a97d0.txt zh-cn/docs/security/1d6a97d0.txt; do
  [[ -s $public_dir/$rel ]] || fail "missing public/$rel"
done
cmp -s "$root_dir/static/docs/security/1d6a97d0.txt" "$public_dir/docs/security/1d6a97d0.txt" ||
  fail "public/docs/security/1d6a97d0.txt differs from its tracked source"
cmp -s "$root_dir/static/zh-cn/docs/security/1d6a97d0.txt" "$public_dir/zh-cn/docs/security/1d6a97d0.txt" ||
  fail "public/zh-cn/docs/security/1d6a97d0.txt differs from its tracked source"

if ((release_assets)); then
  for asset in install.sh install-cli.sh uninstall.sh workflow-cli.txt; do
    [[ -s $public_dir/$asset ]] || fail "missing required release asset: public/$asset"
  done
fi

if ((skip_tools)); then
  exit 0
fi

tools_dir=${TOOLS_DIR:-$root_dir/tools}
zola_bin=${ZOLA_BIN:-$tools_dir/zola}
pagefind_bin=${PAGEFIND_BIN:-$tools_dir/pagefind_extended}

[[ -x $zola_bin ]] || fail "Zola executable not found: $zola_bin"
[[ $($zola_bin --version) == "zola 0.23.6" ]] || fail "expected Zola 0.23.6"
[[ -x $pagefind_bin ]] || fail "Pagefind Extended executable not found: $pagefind_bin"
[[ $($pagefind_bin --version) == "pagefind 1.6.0" ]] || fail "expected Pagefind 1.6.0"
$pagefind_bin --help 2>&1 | grep -q 'pagefind_extended' ||
  fail "the extended Pagefind binary is required for Chinese segmentation"
