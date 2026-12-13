#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
version=$(bin/CipherGBA --version)
[[ "$version" =~ ^CipherGBA\ v([0-9]+\.[0-9]+\.[0-9]+)$ ]]
tag="v${BASH_REMATCH[1]}"
name="CipherGBA-${tag}-linux-x86_64"
[[ $(uname -m) == x86_64 ]]
mkdir -p dist
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
mkdir -p "$stage/$name/docs/licenses"
install -m755 bin/CipherGBA "$stage/$name/"
install -m755 bin/libCipherGBA_Core.so.1 "$stage/$name/libCipherGBA_Core.so.1"
cp README.md CHANGELOG.md RELEASE_NOTES.md THIRD_PARTY_NOTICES.md "$stage/$name/"
cp docs/USER_DATA.md "$stage/$name/docs/"
cp docs/licenses/MPL-2.0.txt "$stage/$name/docs/licenses/"
# Include corresponding MPL-covered source with the binary.
mkdir -p "$stage/$name/source/CipherGBA_Frontend/src"
cp CipherGBA_Frontend/src/CheatSeedTables.hpp "$stage/$name/source/CipherGBA_Frontend/src/"
tar -C "$stage" -czf "dist/$name.tar.gz" "$name"
(cd dist && sha256sum "$name.tar.gz" > SHA256SUMS.txt)
