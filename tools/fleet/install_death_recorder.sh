#!/bin/bash
# TOOLFIX 12-23: install tools/fleet/ot-death-recorder as ~/.local/bin/ot-death-recorder and its systemd user unit (the unit that exists on every host,
# FLEET 12-08).  Copies the file atomically; it does NOT restart a running recorder unless called with --restart (a restart is COORD's call: the old
# process keeps its open script and the new text takes effect at the next start).  Usage: install_death_recorder.sh [--src FILE] [--restart]
set -eu
SRC=$(dirname "$(readlink -f "$0")")/ot-death-recorder; RESTART=0
while [ $# -gt 0 ]; do case "$1" in --src) SRC=$2; shift 2;; --restart) RESTART=1; shift;; *) echo "usage: $0 [--src FILE] [--restart]" >&2; exit 2;; esac; done
[ -f "$SRC" ] || { echo "no such file: $SRC" >&2; exit 1; }
BIN=$HOME/.local/bin; U=$HOME/.config/systemd/user
mkdir -p "$BIN" "$U/ot-death-recorder.service.d" "$HOME/.local/state"
cp "$SRC" "$BIN/.ot-death-recorder.new" && chmod 755 "$BIN/.ot-death-recorder.new" && mv "$BIN/.ot-death-recorder.new" "$BIN/ot-death-recorder"
[ -f "$U/ot-death-recorder.service" ] || printf '[Unit]\nDescription=records container kill/oom/die events and free memory (FLEET 12-08)\n[Service]\nExecStart=%%h/.local/bin/ot-death-recorder\nRestart=always\n[Install]\nWantedBy=default.target\n' > "$U/ot-death-recorder.service"
[ -f "$U/ot-death-recorder.service.d/restart.conf" ] || printf '[Unit]\nStartLimitIntervalSec=0\n[Service]\nRestartSec=10\n' > "$U/ot-death-recorder.service.d/restart.conf"
echo "installed $BIN/ot-death-recorder sha256 $(sha256sum "$BIN/ot-death-recorder" | cut -c1-12)"
if [ "$RESTART" = 1 ]; then systemctl --user daemon-reload && systemctl --user restart ot-death-recorder.service && echo restarted; else echo "not restarted (running recorder keeps the old text; --restart to apply)"; fi
