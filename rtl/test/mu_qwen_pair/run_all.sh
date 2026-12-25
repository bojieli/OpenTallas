#!/bin/bash
# KV-COSIM-P: build and run every case of the MU pair control-plane co-simulation, then check. FLEET only (ot-run).
#   usage: run_all.sh WORK KVIN      KVIN = directory with bench_events.txt / bench_starts.txt of the record's image
#   asb  as bound: face T END = D2D period 293376 (both sequencers on the bound / record images)
#   mix  face T END = 293439 (frame T), both D2D sequencers 293376
#   aln  face T END and both D2D sequencers 293439 (bench what-if): the main verdict vehicle
#   nu1  C2: as aln with qfd_tt_ctlm_dv NU 1 OPSEG 0 (single-user reference; DW5 / DW6 context record zeroed)
#   mut  C3: aln ROM with user 0's L5 start one edge late and its L7 L-calendar start removed (1 frame)
#   inj  C4: aln + one forced L-calendar start and one forced sequencer start at a filler layer's compiled edge (1 frame)
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd); W=$(mkdir -p "${1:?WORK}" && cd "$1" && pwd); KVIN=$(cd "${2:?KVIN}" && pwd)
export PYTHONDONTWRITEBYTECODE=1
R="python3 $H/run_pair.py --work $W"
$R prep
$R --jobs 6 build nu4_aln & a=$!
$R --jobs 6 build nu4_asb & b=$!
wait $a; wait $b
$R --jobs 12 build nu1_aln
pids=()
$R --kvin $KVIN --bin nu4_aln --rom aln run aln & pids+=($!)
$R --kvin $KVIN --bin nu4_asb --rom asb run asb & pids+=($!)
$R --kvin $KVIN --bin nu4_asb --rom aln run mix & pids+=($!)
$R --kvin $KVIN --bin nu1_aln --rom solo run nu1 & pids+=($!)
$R --ncyc 1480000 --kvin $KVIN --bin nu4_aln --rom mut run mut & pids+=($!)
for p in "${pids[@]}"; do wait $p; done
python3 $H/check_pair.py --log $W/aln.log --out $W/aln.json >/dev/null
for t in asb mix nu1; do python3 $H/check_pair.py --log $W/$t.log --calib $W/aln.json --out $W/$t.chk.json >/dev/null; done
python3 $H/check_pair.py --log $W/mut.log --calib $W/aln.json --frames 1 --out $W/mut.chk.json >/dev/null
INJ=$(python3 $H/pick_inj.py $W/aln.log $W/aln.json)
echo "INJ $INJ"; echo "$INJ" > $W/inj.pick
$R --ncyc 1480000 --kvin $KVIN --bin nu4_aln --rom aln run inj --plus $(echo "$INJ" | awk '{print $1, $2, "INJ_RUN="$8}')
python3 $H/check_pair.py --log $W/inj.log --calib $W/aln.json --frames 1 --out $W/inj.chk.json >/dev/null
python3 $H/check_pair.py --log $W/aln.log --calib $W/aln.json --frames 1 --out $W/aln.f0.json >/dev/null
python3 $H/verdict.py $W
