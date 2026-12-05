#!/bin/bash
# Run on the verification host. Only final checkpoints and router metrics cross hosts.
set -euo pipefail
host=$1
kit=$2
joblog=$3
dest=$4
script=$(dirname "$(readlink -f "$0")")
case "$host" in epyc7|epyc10|epyc13) ;; *) exit 2;; esac
while :; do
    marker=$(ssh "$host" "if compgen -G '$kit/run/logs/asap7/*/base/6_report.json' >/dev/null && compgen -G '$kit/run/results/asap7/*/base/6_final.odb' >/dev/null; then echo ready; elif grep -qE 'ot-run: (RAN|NOT COMPLETED|NOT RUN)' '$joblog'; then echo ended; fi")
    case "$marker" in ready) break;; ended) exit 1;; esac
    sleep 60
done
python3 - "$dest" <<'PY'
import sys,shutil
from pathlib import Path
for path in (Path(sys.argv[1]).parent,Path("/var/lib/docker")):
    u=shutil.disk_usage(path)
    assert u.used/(u.used+u.free)<0.9, path
PY
mkdir -p "$dest/kit" "$dest/audit"
ssh "$host" "cd '$kit' && tar cf - run/results/asap7/*/base/6_final.odb run/logs/asap7/*/base/5_2_route.json" | tar -C "$dest/kit" -xf -
ssh "$host" "cd '$kit' && sha256sum run/results/asap7/*/base/6_final.odb run/logs/asap7/*/base/5_2_route.json" > "$dest/source.sha256"
(cd "$dest/kit" && sha256sum -c "$dest/source.sha256")
cd "$dest/audit"
env OT_LANE=CODEX-C ~/.local/bin/ot-run --hosts intel2 --mem 32 --threads 8 --dir "$PWD" -- bash "$script/physical_check.sh" "$dest/kit" "$PWD" 6_final > fresh.otrun.log 2>&1
