#!/usr/bin/env bash
set -euo pipefail

root_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
tools_dir=${TOOLS_DIR:-$root_dir/tools}

zola_version=0.23.6
zola_url="https://github.com/getzola/zola/releases/download/v${zola_version}/zola-v${zola_version}-x86_64-unknown-linux-gnu.tar.gz"
zola_sha256=8f5132b3522412d04e395e0b25f6d68613ad272a873e54a2b3ebf664873024a4

pagefind_version=v1.6.0
pagefind_url="https://github.com/Pagefind/pagefind/releases/download/${pagefind_version}/pagefind_extended-${pagefind_version}-x86_64-unknown-linux-musl.tar.gz"
pagefind_sha256=20a992fd64af2ee4fbf39b99245a1135303b6813f79af7ac72a5e27247919b07

mkdir -p "$tools_dir"

tmp_dir=$(mktemp -d)
trap 'rm -rf "$tmp_dir"' EXIT

fetch_and_verify() {
  local url=$1 expected=$2 archive=$3
  curl -fsSL --retry 3 "$url" -o "$archive"
  echo "${expected}  ${archive}" | sha256sum -c -
}

if [[ ! -x $tools_dir/zola ]]; then
  zola_archive="$tmp_dir/zola.tar.gz"
  fetch_and_verify "$zola_url" "$zola_sha256" "$zola_archive"
  tar -xzf "$zola_archive" -C "$tools_dir" zola
fi

if [[ ! -x $tools_dir/pagefind_extended ]]; then
  pagefind_archive="$tmp_dir/pagefind.tar.gz"
  fetch_and_verify "$pagefind_url" "$pagefind_sha256" "$pagefind_archive"
  tar -xzf "$pagefind_archive" -C "$tools_dir" pagefind_extended
fi

"$tools_dir/zola" --version
"$tools_dir/pagefind_extended" --version
