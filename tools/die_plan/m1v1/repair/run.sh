#!/bin/bash
# run.sh NAME SHA64 DB WORKDIR MASTER : M1 via-move repair of one core database (plan3 + apply of SF-S81-GUNIT's unit3.sh, M1.S.6 exemption
# removed; recount with the M1/V1 short deck). Each round: move from the ORIGINAL db, recount with the deck, route_bind check (router DRC, open nets,
# rewired nets) against the original; moves named by either are blacklisted and replanned. lane DRC-FIX
set -e; name=$1; sha=$2; DB=$(readlink -f $3); W=$(readlink -m $4); B=$(dirname $(readlink -f $0)); IMG=openroad/orfs:asap7lock
RT=$B/../..; [ -f $RT/merged_gds_drc.py ] || RT=$(readlink -f /srv/opentallas-scratch2/claude/rt/current)/tools/die_plan; mkdir -p $W/o
DECK=$B/short.lydrc; [ -f $DECK ] || DECK=$B/../short.lydrc   # in the repo the deck sits one directory up
[ "$(sha256sum $DB | cut -c1-64)" = $sha ] || { echo "$name STOP sha"; exit 1; }
dk(){ docker run --rm --network none --memory ${MEM:-40}g --cpus 4 -u $(id -u):$(id -g) -e HOME=/tmp -e QT_QPA_PLATFORM=offscreen "$@"; }
m=$(python3 -I -c 'import sys;print(sys.argv[1])' $5)
ALLOW=${ALLOW:-ot_sram_.*}
deck(){ cp $DECK $1/short.lydrc; python3 -I $RT/merged_gds_drc.py core-gds --db $2 --master $m --out $1/c.gds --mem-gb 32 > $1/gds.log 2>&1 || { echo "$name STOP gds"; tail -3 $1/gds.log; exit 1; }
  dk -v $1:/w $IMG bash -c 'cd /w; klayout -b -r short.lydrc -rd in_gds=/w/c.gds -rd report_file=/w/c.lyrdb' > $1/deck.log 2>&1; python3 -I $B/count.py $1/c.lyrdb $m; }
D=$(deck $W/o $DB) || { echo "$D"; exit 1; }; echo "$name before $D"
for R in 1 2 3 4 5 6; do
  dk -v $W/o:/o -v $B:/t:ro $IMG klayout -b -r /t/plan3.py -rd W=/o > $W/o/plan$R.log 2>&1; grep '^PLAN' $W/o/plan$R.log || { echo "$name STOP plan"; tail -5 $W/o/plan$R.log; exit 1; }
  N=$W/r$R; mkdir -p $N/rb; cp $W/o/plan.json $W/o/left.json $N/
  dk -v $DB:/in/6_final.odb:ro -v $N:/w -v $B:/t:ro $IMG /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -no_init -exit /t/apply.py > $N/apply.log 2>&1; grep '^APPLY' $N/apply.log || { echo "$name STOP apply"; tail -5 $N/apply.log; exit 1; }
  D=$(deck $N $N/new.odb) || { echo "$D"; exit 1; }; echo "$name after$R $D"
  cp $N/new.odb $N/rb/6_final.odb
  python3 -I $RT/route_bind.py check --odb $N/rb/6_final.odb --image openroad/orfs:asap7lock-ot6 --docker docker --base-odb $DB --base-sha256 $sha > $N/rb.log 2>&1 || true
  grep '^ROUTE_BIND' $N/rb.log | tail -1 | cut -c1-250
  RD=$(python3 -I -c "import json;print(json.load(open('$N/rb/route_binding.json'))['entries'][-1]['drc'])" 2>/dev/null || echo NOCHECK); echo "$name route$R drc $RD"
  if [ "$RD" = 0 ]; then break; fi
  if [ "$RD" = NOCHECK ]; then X=$(python3 -I $B/black_rewired.py $W/o $N); echo "$X"; case "$X" in "REWIRED nets"*) echo "$X" | grep -q 'blacklisted 0$' && break; continue;; *) break;; esac; fi
  X=$(python3 -I $B/black.py $W/o $(ls $N/rb/*.drc.rpt | head -1)); echo "$X"; echo "$X" | grep -q 'blacklisted 0$' && break
done
# last line: REPEND (exit 0) only when clean, else NOTCLEAN (exit 2)
python3 -I $B/verdict.py $name $N/new.odb $(sha256sum $N/new.odb | cut -c1-64) "$RD" "$D"
