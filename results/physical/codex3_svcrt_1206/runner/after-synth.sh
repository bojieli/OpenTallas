#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
while ! grep -Fq 'unit oth-ubuntu-2023659-1796547048): exit ' launch-synth.log; do
    sleep 20
done
grep -Fq 'unit oth-ubuntu-2023659-1796547048): exit 0' launch-synth.log
while [[ ! -s unkeyed/receipt.json ]]; do
    sleep 15
done
exec env OT_RUN_NO_SCRATCH2=1 ot-run --hosts epyc13 --mem 48 --threads 8 --disk 55 --dir "$PWD" -- bash route-corrected.sh
