#!/usr/bin/env bash
set -euo pipefail

export DISPLAY="${DISPLAY:-:1}"
export SDL_AUDIODRIVER=dummy

processes=()
cleanup() {
    for pid in "${processes[@]}"; do
        kill "$pid" 2>/dev/null || true
    done
}
trap cleanup EXIT

Xvfb "$DISPLAY" -screen 0 1024x768x24 -nolisten tcp -noreset -ac &
processes+=("$!")
sleep 1

fluxbox >/tmp/snake-fluxbox.log 2>&1 &
processes+=("$!")
x11vnc -display "$DISPLAY" -rfbport 5900 -forever -shared -localhost -nopw \
    >/tmp/snake-x11vnc.log 2>&1 &
processes+=("$!")
websockify --web=/usr/share/novnc 127.0.0.1:6080 127.0.0.1:5900 \
    >/tmp/snake-websockify.log 2>&1 &
processes+=("$!")
sleep 2

./.venv/bin/python main.py
