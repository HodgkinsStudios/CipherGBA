#!/usr/bin/env bash
set -euo pipefail
home=$(mktemp -d)
HOME="$home" SDL_AUDIODRIVER=dummy "$1" --rom "$2" &
pid=$!
trap 'kill -KILL "$pid" 2>/dev/null || true; wait "$pid" 2>/dev/null || true; rm -rf "$home"' EXIT
for i in {1..20}; do
  kill -0 "$pid"
  if xwininfo -root -tree | grep -F 'CipherGBA' > /dev/null; then
    echo 'PASS: CipherGBA X11 window exists with synthetic ROM argument'
    exit 0
  fi
  sleep 0.25
done
exit 1
