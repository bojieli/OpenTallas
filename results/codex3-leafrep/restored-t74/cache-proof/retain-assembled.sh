#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
host=$1
kind=$2
lane=$(dirname "$PWD")
remote="$lane/$kind"
log=assembled-deck.otrun.log
while ! ssh -n -o ConnectTimeout=20 "$host" "grep -q '^ot-run: RAN on $host .*exit 0\$' '$remote/$log'" 2>/dev/null; do sleep 30; done
out="$PWD/deck-receipts/$kind/$host"
mkdir -p "$out"
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
ot-run --mem 6 --threads 1 --hosts epyc10 --dir "$PWD" --     rsync -a -e "ssh -o ConnectTimeout=90" "$host:$remote/" "$out/"     --include /input.sha256 --include /output.sha256 --include /image.txt --include "/$log"     --include /clip/ --include '/clip/*.lyrdb' --exclude '*' > "$out/retain.otrun.log" 2>&1
(cd "$out/clip"; sha256sum -c ../output.sha256)
