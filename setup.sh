#!/usr/bin/env bash
# Run from this folder. Downloads + verifies figcraft CLI (sha256 + GPG), clones the app repo (read-only source of truth).
set -euo pipefail
cd "$(dirname "$0")"
# GitHub API may 403: resolve latest tag through the release page redirect
TAG=$(curl -sIL -o /dev/null -w '%{url_effective}' https://github.com/storytold/figcraft/releases/latest | sed 's#.*/tag/##')
V=${TAG#v}; B=https://github.com/storytold/figcraft/releases/download/$TAG
echo "figcraft $TAG"
for f in figcraft-$V-linux-x86_64.tar.gz figcraft-$V-linux-x86_64.tar.gz.asc SHA256SUMS.txt SHA256SUMS.txt.asc release-signing-key.asc; do [ -f "$f" ] || curl -sLO "$B/$f"; done
grep " figcraft-$V-linux-x86_64.tar.gz\$" SHA256SUMS.txt | sha256sum -c -
export GNUPGHOME=$(mktemp -d); gpg --import release-signing-key.asc >/dev/null 2>&1
gpg --verify SHA256SUMS.txt.asc SHA256SUMS.txt 2>&1 | grep -i "good signature"
gpg --verify figcraft-$V-linux-x86_64.tar.gz.asc figcraft-$V-linux-x86_64.tar.gz 2>&1 | grep -i "good signature"
mkdir -p fc && tar xzf figcraft-$V-linux-x86_64.tar.gz -C fc
BIN=$(ls -d $PWD/fc/figcraft-*/bin/figcraft-cli); echo "CLI: $BIN"; "$BIN" --version
# run2.py expects fc/figcraft-0.20.0-linux-x86_64/bin/figcraft-cli ; if the version differs, edit C= in run2.py
[ -d repo ] || git clone -q --depth 1 https://github.com/LilYoopug/pylearn-prototype repo
[ -d refs ] || { mkdir refs && unzip -oq pylearn_screens_all.zip -d refs; }
echo "setup ok"
