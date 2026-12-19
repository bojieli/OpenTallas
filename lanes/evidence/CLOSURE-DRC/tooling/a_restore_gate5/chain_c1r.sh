#!/bin/bash
# CLOSURE-DRC 12-19 C1 RESUME (COORD: epyc8 admits no memory, move, resume never restart): steps 3-5 of chain_c1.sh on another host.
# Steps 0-2 (sha check, wire-type restore, GATE-5) were done on epyc8; here the db under test is re-hashed against the sha step 1 recorded.
#   3 fresh drc_truth   4 merged short scan   5 route_bind check --base-odb --base-sha256
# usage: chain_c1r.sh UNIT TEST_SHA256 BASE_SHA256 HOSTALIAS     (dir $B/$UNIT holds 6_final.odb and base.odb)
set -u
U=$1; TS=$2; BS=$3; H=$4
B=/srv/opentallas-scratch2/claude/CLOSURE-DRC/c1; D=$B/$U
RT=$(readlink -f /srv/opentallas-scratch2/claude/rt/current); DP=$RT/tools/die_plan
IMG=openroad/orfs:asap7lock-ot6
L=$D/chain.log; exec >> $L 2>&1
echo "== $(date -u +%FT%TZ) $U chain C1 RESUME on $H rt=$RT image=$IMG ($(docker image inspect -f '{{.Id}}' $IMG | cut -c8-19))"
st(){ printf '%s\t%s\t%s\t%s\n' "$U" "$1" "$2" "$(date -u +%FT%TZ)" >> $B/STATUS.tsv; }
a=$(sha256sum $D/6_final.odb | cut -c1-64); b=$(sha256sum $D/base.odb | cut -c1-64)
[ "$a" = "$TS" ] && [ "$b" = "$BS" ] || { echo "R SHA MISMATCH test $a want $TS base $b want $BS"; st r-sha FAIL; exit 1; }
echo "R sha ok test ${a:0:12} base ${b:0:12}"; st r-sha "OK on $H image $(docker image inspect -f '{{.Id}}' $IMG | cut -c8-19)"
mkdir -p $D/dt_work; cd $D
if [ ! -s $D/drc_truth.json ]; then
  ~/.local/bin/ot-run --mem 64 --threads 8 --hosts $H --dir $D -- env OT_LANE=CLOSURE-DRC python3 -I $DP/drc_truth.py --odb $D/6_final.odb --image $IMG --threads 8 --mem 48 --work $D/dt_work --out $D/drc_truth.json > $D/drc_truth.log 2>&1
fi
R3=$(grep -h DRC_TRUTH $D/drc_truth.log | tail -1); echo "3 $R3"; st 3-drc_truth "${R3:-NO RESULT}"
REAL=$(python3 -I -c "import json;print(json.load(open('$D/drc_truth.json'))['real_candidates'])" 2>/dev/null)
[ "$REAL" = 0 ] || { echo "3 real=$REAL: stop (no route_bind)"; exit 3; }
if [ ! -s $D/short.json ]; then
  python3 -I $DP/eco_route_gate.py $D/6_final.odb --out $D/short.json --image $IMG --mem 48 --cpus 4 > $D/short.log 2>&1
fi
R4=$(python3 -I -c "import json;r=json.load(open('$D/short.json'));print(r.get('verdict'),r.get('shorts'),r.get('short_pairs'))" 2>&1 | tail -1)
echo "4 short $R4"; st 4-short "$R4"
[ "${STOP_AFTER:-5}" = 4 ] && { echo "== $(date -u +%FT%TZ) $U stop after short scan on $H (route_bind runs on a host that admits 160 GB)"; exit 0; }
grep -q base_sha256 $DP/route_bind.py || { echo "rt has no route_bind --base-sha256"; st r-rt FAIL; exit 1; }
~/.local/bin/ot-run --mem 160 --threads 8 --hosts $H --dir $D -- python3 -I $DP/route_bind.py check --odb $D/6_final.odb --base-odb $D/base.odb --base-sha256 $BS --image $IMG > $D/route_bind.log 2>&1
R5=$(python3 -I -c "import json;e=json.load(open('$D/route_binding.json'))['entries'][-1];print('sha',e.get('odb_sha256','')[:12],'drc',e.get('drc'),'obs',e.get('obstructions'),'design',json.dumps(e.get('design_obstructions'))[:80],e.get('written_by'))" 2>&1 | tail -1)
[ -s $D/route_binding.json ] || R5="NO RECEIPT: $(grep -h -E 'ValueError|Oom|Error' $D/route_bind.log | tail -1 | cut -c1-200)"
echo "5 route_bind $R5"; st 5-route_bind "$R5"
echo "== $(date -u +%FT%TZ) $U chain C1 RESUME done: db under test $a"
