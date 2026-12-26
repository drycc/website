#!/usr/bin/env bash
set -euo pipefail
root_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
cd "$root_dir"
tools_dir=${TOOLS_DIR:-$root_dir/tools}
zola_bin=${ZOLA_BIN:-$tools_dir/zola}
pagefind_bin=${PAGEFIND_BIN:-$tools_dir/pagefind_extended}

[[ -x $zola_bin ]] || { echo "build: missing $zola_bin; run scripts/install-tools.sh" >&2; exit 1; }
[[ -x $pagefind_bin ]] || { echo "build: missing $pagefind_bin; run scripts/install-tools.sh" >&2; exit 1; }

rm -rf public
"$zola_bin" build
"$pagefind_bin" --site public
python3 build/check_links.py
python3 build/check_baseline.py
python3 build/check_site.py
bash scripts/verify-release.sh --skip-tools public
