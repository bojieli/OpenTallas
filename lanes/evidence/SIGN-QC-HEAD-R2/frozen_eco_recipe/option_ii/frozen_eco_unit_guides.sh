#!/bin/bash
# frozen_eco_unit.sh  (SIGN-QC-HEAD-R2 12-21, from the hd_turn_a R92 run that took counted 1e604561ba5b real 1 -> 4a981d6631ad real 0)
# OPTION-II variant (COORD 12-21): guide_patch.py clears non-selected nets\x27 stored guides around detailed_route and restores them; GATE guides byte-compares them
# usage: frozen_eco_unit.sh DIRNAME SIGNOFF_NAME EXPORT_DIE EXPORT_ELEMENT [KIND]
# DIR = /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/rip/DIRNAME must hold (staged by the caller, sha-checked, never the live kit):
#   base.odb (copy of the COUNTED db), base.ok ("unit<TAB>full sha"), kit/ (counted kit copy without run/ s2close*/),
#   sobase/ (the counted record's signed base dir: 6_final.v 6_final.sdc clock_period.txt 1_2_yosys.v), rip_scripts/ (dump_marks.py netcount.py netdiff.py netdiff.sh real_nets.py)
# Run it under ot-fleet-hold on DIR (helpers inside DIR, or a sweeper removes them).  Writes nothing outside DIR; exports nothing.
# SIGN-QC-HEAD-R2 (COORD 12-18; wave 1 COORD R84: recipes 1+2 only, + route_bind check, + wired/open net gate): one unit through the HEAD-DRC-REPAIR recipe on a sha-verified COPY of its counted database:
#  A  drc_truth keep-all marker list of the base (dump_marks)        -> base.drc.log, marks.json
#  B  eol_ripset (#169, merged 4c41356b) netinfo + plan               -> plan/{nets.txt,ft.txt,fz_skip.txt,plan.json}  (exit 3 = nothing to rip)
#  C  frozen-net rip + reroute (fixfz.sh recipe: every clock net FIXED except ripped ones; hold_eco_internal_route.tcl, no cells)
#  D  verify the result: fresh drc_truth, merged short scan, PG; netdiff vs base
# Nothing is exported or counted here; the input is never written. usage: rip_unit.sh UNIT
set -u
U=$1; NAME=${2:?signoff name}; XDIE=${3:?export die}; XEL=${4:?export element}; XKIND=${5:-t}; R=/srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/rip/$U; S=/srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/rip/$1/rip_scripts   # copies of HEAD-DRC-REPAIR/scripts (netdiff.sh paths patched)
RT=$(readlink -f /srv/opentallas-scratch2/claude/rt/current); DP=$RT/tools/die_plan; OR=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
IMG=openroad/orfs:asap7lock-ot6; RUN="$HOME/.local/bin/ot-run --hosts $(case $(hostname) in helped-puma) echo intel3;; renewed-glider) echo epyc9;; loved-redfish) echo epyc7;; exact-sole) echo epyc14;; mighty-parakeet) echo epyc13;; civil-redfish) echo epyc10;; *) hostname;; esac) --dir $R"
L=$R/rip.log; exec >> $L 2>&1
echo "== $(date -u +%FT%TZ) $U rt=$RT base $(cut -f2 $R/base.ok | cut -c1-16)"
# A
if [ ! -s $R/marks.json ]; then
  mkdir -p $R/work_a; : > $R/marks.json   # ot-run checks positional paths exist; -s below tells a real dump from this placeholder
  sed "s#/srv/opentallas-scratch2/claude/rt/54470e3aba98/tools/die_plan#$DP#" $S/dump_marks.py > $R/dump_marks.py
  $RUN --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-HEAD-R2 python3 -I $R/dump_marks.py $R/base.odb $R/marks.json $R/work_a > $R/base.drc.log 2>&1
fi
echo "A $(grep -h DRC_TRUTH $R/base.drc.log | tail -1)"
[ -s $R/marks.json ] || { echo "A FAILED (no marks.json)"; exit 2; }
# B
if [ ! -s $R/netinfo.json ]; then
  cp $DP/eol_ripset.py $R/eol_ripset.py
  docker run --rm --network none --memory 48g -u $(id -u):$(id -g) -v $R:/r $IMG $OR -python -no_init -exit /r/eol_ripset.py netinfo /r/base.odb /r/marks.json /r/netinfo.json > $R/netinfo.log 2>&1
fi
# CLOSURE-DRC 12-19 (via COORD): DRT-0155 = a forced ceiling below a KEPT net's guide.  (1) the forced ceiling starts at the block's own
# max_guide (netinfo) instead of the M7 default, so no kept guide sits above it; (2) the DRT-0155 fallback also reads the parent
# unit's r1/route.log for a '__p2' pass (its own r1 is new, so the old lookup never fired and every pass 2 repeated the failure)
DL=""
for RL in $R/r1/route.log $(dirname $R)/${U%%__p2*}/r1/route.log; do
  grep -q "DRT-0155" $RL 2>/dev/null && { cp $RL $R/route_drt0155.log; DL="--drt-log $R/route_drt0155.log"; echo "B DRT-0155 in $RL: eol_ripset fallback drops the forced ceiling"; break; }
done
MG=$(python3 -I -c "import json,sys; print(json.load(open(sys.argv[1])).get('max_guide') or '')" $R/netinfo.json 2>/dev/null)
DT=""; [ -n "$MG" ] && DT="--default-top $MG" && echo "B forced ceiling floor = block max_guide $MG"
python3 -I $DP/eol_ripset.py plan $R/marks.json $R/netinfo.json $R/plan $DL $DT > $R/plan.log 2>&1; prc=$?
echo "B plan rc=$prc nets=$(wc -w < $R/plan/nets.txt 2>/dev/null) ft=$(cat $R/plan/ft.txt 2>/dev/null) $(python3 -I -c "
import json,collections; p=json.load(open('$R/plan/plan.json')); print(dict(collections.Counter(m['action'] for m in p['markers'])))" 2>/dev/null)"
PLAN=$R/plan
if [ $prc = 3 ]; then
  echo "B no two-net EOL marker (same-net own-metal class): COORD R92 GO a amended 12-21 -> B' single-net frozen rip of the real marker's own net"
  cp $S/real_nets.py $R/real_nets.py
  python3 -I $R/real_nets.py $DP $R/marks.json $R/plan_real > $R/plan_real.log 2>&1; rrc=$?
  echo "B' no two-net EOL marker: fallback rip of every REAL marker's signal nets: rc=$rrc $(tail -n 1 $R/plan_real.log)"
  [ $rrc = 0 ] || { echo "B' nothing to rip (rc $rrc)"; exit 3; }
  PLAN=$R/plan_real
elif [ $prc != 0 ]; then echo "B FAILED rc $prc (plan.log)"; exit 2; fi
# C  (fixfz.sh recipe with this unit's paths; the route Tcl is the current rt's, freeze injected as in fixfz)
W=$R/r1; mkdir -p $W/out; cp $R/base.odb $W/in.odb; : > $W/libs.txt; printf 'x\tx\tnone\n' > $W/cells.tsv
python3 - "$DP" "$W" <<'PY'
import sys
dp, w = sys.argv[1:3]
s = open(dp + "/post_route_drv/hold_eco_internal_route.tcl").read()
s = s.replace("source [file join [file dirname [info script]] eco_drt_guard.tcl]", "source /dp/post_route_drv/eco_drt_guard.tcl\nsource /dp/clk_freeze.tcl", 1)
inj = '''
set fz_skip [dict create]
foreach nm $::env(OT_HEI_EXTRA_NETS) { dict set fz_skip $nm 1 }
if {[info exists ::env(OT_FZ_SKIP)]} { foreach nm $::env(OT_FZ_SKIP) { dict set fz_skip $nm 1 } }
set nfz 0; set nfzall 0
foreach n [$blk getNets] {
  set nm [$n getName]
  if {[$n isSpecial] || [dict exists $fz_skip $nm]} continue
  if {[$n getSigType] eq "CLOCK" || [regexp {^(clk|clknet|fclk|otstb_cnet|cts_|clkbuf)} $nm]} { incr nfzall; incr nfz [ot_clk_fix_wire $n] }
}
puts "OT_FREEZE clock-pattern nets $nfzall re-encoded FIXED $nfz (ripped nets excluded)"
'''
assert s.count("set blk [ord::get_db_block]\n") == 1
s = s.replace("set blk [ord::get_db_block]\n", "set blk [ord::get_db_block]\n" + inj, 1)
open(w + "/route.tcl", "w").write(s)
PY
python3 -I $R/guide_patch.py $W/route.tcl || { echo "C FAILED: guide_patch"; exit 4; }
$RUN --mem 64 --threads 8 -- docker run --rm --network none --memory 64g --user $(id -u):$(id -g) -v $W:/w -v $DP:/dp:ro \
  -e OT_HEI_IN=/w/in.odb -e OT_HEI_CELLS=/w/cells.tsv -e OT_HEI_OUT=/w/out -e OT_HEI_LIBS=/w/libs.txt -e OT_HEI_THREADS=8 \
  -e "OT_HEI_EXTRA_NETS=$(cat $PLAN/nets.txt)" -e "OT_FZ_SKIP=$(cat $PLAN/fz_skip.txt 2>/dev/null)" -e OT_HEI_ALLOW_CONGESTION=50 \
  -e "OT_HEI_FORCE_TOP=$(cat $PLAN/ft.txt 2>/dev/null)" $IMG $OR -threads 8 -no_init -exit /w/route.tcl > $W/route.log 2>&1
echo "C route rc=$? $(grep -h -E 'OT_FREEZE|OT_HEI_ROUTE_DONE|OT_HEI_ROUTE ceiling|DRT-0155' $W/route.log | tr '\n' ' ' | cut -c1-300)"
[ -s $W/out/hei_routed.odb ] || { echo "C FAILED: no routed odb"; exit 4; }
# GATE (COORD 12-18, the pv1a6ec9c2 trap: a reroute that lost bracketed net names left 94 nets WITHOUT WIRE while DRC and
# shorts read clean): wired and open signal-net counts must not regress against the counted base, and the route log must
# carry no STA-0361 / 'not found' / 'no pins' warning.  A failure stops here: no verification, no credit.
nc(){ docker run --rm --network none --memory 16g -u $(id -u):$(id -g) -v $(dirname $1):/d:ro -v $S:/s:ro $IMG $OR -python -no_init -exit /s/netcount.py /d/$(basename $1) 2>/dev/null | grep NETCOUNT | cut -c10-; }
NB=$(nc $R/base.odb); NO=$(nc $W/out/hei_routed.odb); WARN=$(grep -c -E "STA-0361|not found|no pins" $W/route.log)
echo "{\"base\": $NB, \"out\": $NO, \"warnings\": $WARN}" > $W/netgate.json
GV=$(python3 -I -c "
import json; g=json.load(open('$W/netgate.json')); b,o=g['base'],g['out']
ok = o['wired'] >= b['wired'] and o['open'] <= b['open'] and o['signal_nets'] == b['signal_nets'] and g['warnings'] == 0
print(('PASS' if ok else 'FAIL'), 'signal', b['signal_nets'], '->', o['signal_nets'], 'wired', b['wired'], '->', o['wired'], 'open', b['open'], '->', o['open'], 'warnings', g['warnings'])")
echo "GATE netcount $GV"
case "$GV" in PASS*) ;; *) echo "GATE FAILED: no verification, no credit"; exit 5;; esac
# D
mkdir -p $W/v/work
$RUN --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-HEAD-R2 python3 -I $DP/drc_truth.py --odb $W/out/hei_routed.odb --threads 8 --mem 48 --work $W/v/work --out $W/v/drc_truth.json > $W/v/drc_truth.log 2>&1
python3 -I $DP/eco_route_gate.py $W/out/hei_routed.odb --out $W/v/short.json --image $IMG --mem 48 --cpus 4 > $W/v/short.log 2>&1
N=$(cat $PLAN/nets.txt | tr -d "{}" | sed "s/ \+/|/g"); sed "s#/srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/rip_scripts:/w:ro#$S:/w:ro#" $S/netdiff.sh > $S/netdiff_local.sh; bash $S/netdiff_local.sh $R/base.odb $W/out/hei_routed.odb "$N" $W/netdiff.json > /dev/null 2>&1
# GATE guides (option ii): every non-ripped net's ordered guide list equals the base's
docker run --rm --network none --memory 32g -u $(id -u):$(id -g) -v $R:/r:ro -v $(dirname $W/out/hei_routed.odb):/n:ro $IMG $OR -python -no_init -exit /r/guidecmp.py /r/base.odb /n/hei_routed.odb "$N" > $W/guidecmp.log 2>&1
GC=$(grep -h "^GUIDECMP" $W/guidecmp.log | tail -1); echo "GATE guides $GC"
case "$GC" in *"mismatches 0 new_nets 0"*) ;; *) echo "GATE FAILED: guides differ on non-ripped nets: no credit"; exit 7;; esac
echo "D $(grep -h DRC_TRUTH $W/v/drc_truth.log | tail -1) | short $(python3 -I -c "import json;r=json.load(open('$W/v/short.json'));print(r.get('verdict'),r.get('shorts'),r.get('short_pairs'))" 2>&1 | tail -1) | netdiff $(python3 -I -c "import json;d=json.load(open('$W/netdiff.json'));print({k:v for k,v in d.items() if not isinstance(v,(list,dict))})" 2>&1 | tail -1 | cut -c1-200)"
# E  obstruction-free router check of the written db (COORD R84: every repaired db gets route_bind check beside the sweep)
mkdir -p $W/rb && cp $W/out/hei_routed.odb $W/rb/6_final.odb
$RUN --mem 64 --threads 8 -- python3 -I $DP/route_bind.py check --odb $W/rb/6_final.odb --image $IMG --base-odb $R/base.odb --base-sha256 $(cut -f2 $R/base.ok) > $W/rb/check.log 2>&1
echo "E route_bind $(python3 -I -c "import json;e=json.load(open('$W/rb/route_binding.json'))['entries'][-1];print('sha',e.get('odb_sha256','')[:12],'drc',e.get('drc'),'obs',e.get('obstructions'),e.get('written_by'))" 2>&1 | tail -1)"
echo "== $(date -u +%FT%TZ) $U done (PG and sign-off timing next, after this gate)"

# F (generic copy of the hd_turn_a R92 recipe): production re-sign on the kit copy; base dir = the counted base files + the rerouted db + its binding.
# Runs only when every gate above passed (the script exits earlier otherwise).
mkdir -p $R/sobase2
cp $R/sobase/6_final.v $R/sobase/6_final.sdc $R/sobase/clock_period.txt $R/sobase/1_2_yosys.v $R/sobase2/
cp $W/rb/6_final.odb $R/sobase2/6_final.odb
cp $W/rb/route_binding.json $R/sobase2/
cp $W/rb/route_binding.*.drc.rpt $W/rb/route_binding.*.router.log $R/sobase2/ 2>/dev/null
$RUN --mem 64 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_DIE=$XDIE OT_EXPORT_ELEMENT=$XEL OT_EXPORT_KIND=$XKIND python3 -I $DP/signoff.py run --kit $R/kit --base $R/sobase2 --name $NAME --out $R/so > $R/so.log 2>&1
echo "F re-sign rc=$? $(grep -h "^SIGNOFF $NAME" $R/so.log | tail -1 | cut -c1-300)"
echo "== $(date -u +%FT%TZ) ALLDONE"
