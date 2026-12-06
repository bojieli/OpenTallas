#!/bin/bash
set -euo pipefail
while [ ! -s local_extracted.sha256 ] || [ "$(wc -l < local_extracted.sha256)" -ne 10 ]; do
  if ! systemctl --user is-active --quiet codex3-headclk-clock-local7-e9.service; then
    echo 'Local clock route ended without its six complete extraction samples' >&2
    exit 1
  fi
  sleep 30
done
python3 -I -B summarize.py
