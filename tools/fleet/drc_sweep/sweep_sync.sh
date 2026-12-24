#!/bin/bash
# SIGN-QC-HEAD-R2 (SIGNED-DRC-SWEEP2 owner since 12-17), brought into the repo 12-24 (COORD): copy ~/sweep2/results.tsv (the drivers' file) to the file the
# tally binds, intel2 ~/coord/lanes/evidence/SIGNED-DRC-SWEEP2/results.tsv, whenever it grew.  The write is harvest.py's push_append_only (the one function
# harvest.py's loop uses too): under flock on results.tsv.lock on the hub it checks that the hub bytes are a prefix of the local file and appends only
# the difference; a hub file that is not a prefix is never written (log line "NOT a prefix").  Then the rows are committed on the hub.
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
LOG=${SWEEP_SYNC_LOG:-$HOME/.local/state/sqh2/sweep_sync.log}
L=${SWEEP_SYNC_LOCAL:-$HOME/sweep2/results.tsv}
mkdir -p "$(dirname "$LOG")"
last=""
while :; do
  s=$(sha256sum "$L" | cut -c1-64)
  if [ "$s" != "$last" ]; then
    n=$(wc -l < "$L")
    hn=$(ssh -n intel2 "wc -l < ~/coord/lanes/evidence/SIGNED-DRC-SWEEP2/results.tsv")
    python3 -I "$HERE/harvest.py" push "$L" results.tsv >> "$LOG" 2>&1
    rc=$?
    if [ $rc -eq 0 ]; then
      if [ "$n" != "${hn:-0}" ]; then
        ssh -n intel2 "cd ~/coord && bin/coord-commit.sh 'SIGNED-DRC-SWEEP2 results: $((n-${hn:-0})) new row(s) (sweep_sync)' lanes/evidence/SIGNED-DRC-SWEEP2/results.tsv" >> "$LOG" 2>&1
        echo "$(date -u +%FT%TZ) synced ${hn:-0} -> $n" >> "$LOG"
      fi
      last=$s
    elif [ $rc -eq 3 ]; then
      echo "$(date -u +%FT%TZ) NOT a prefix (hub $hn rows, local $n): not synced" >> "$LOG"
    else
      echo "$(date -u +%FT%TZ) push failed rc=$rc (hub $hn rows, local $n): retried next pass" >> "$LOG"
    fi
  fi
  sleep "${SWEEP_SYNC_SLEEP:-300}"
done
