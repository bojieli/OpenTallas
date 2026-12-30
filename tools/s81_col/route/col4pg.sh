#!/bin/bash
# col4pg.sh = col4pf.sh + padfin (die pad blockages of the prepared database). col4pf.sh = col4pe.sh + removal of the short M5-M6 supply vias after the last route; eco mode: FSO = sign-off with the new core libraries, releases conflict nets + nets on uncovered core metal, die spots in the first pass; without a hold end: reroute only.
# col3.sh UNIT MODE STOPGB : MODE eco = tool's hold insert + frozen first route, stop, then the loop; MODE p3 = start from ins/pass3 result; MODE e2r = start from the eco2r result.
# Loop (COORD 12-25 08:17): short scan on the routed db at once; both nets of every overlap and router marker released together, clock and reset nets too; route; scan again (max 4 rounds).
# Tail: netlist, via drop, route_bind check of the EDITED database (its receipt is the only one), sign-off, setup over all path ends. Inside ot-run. Deletes nothing. DO_NOT_COUNT
# COL4PG-FIX 30 Dec: no receipt from the pre-edit route report; col_route_gate.py STOPs before sign-off unless the check says OK drc 0 (any refusal, base-sha-mismatch and oom included).
# Base of the check: $W/counted.sha when it exists (counted record's database sha256; CBASE=path if that database is not the eco / run base). Without it (never counted):
# the routed db the route report was made on, its sha recorded here BEFORE the via edit ($C/routed.base; the log says which base). NOBASE=1: no base (database without obstructions).
# Memory: the check runs inside this job, after the route: ot-run --mem >= max(route peak, check: 42 GB for 1.0-1.5 GB, 52 GB to 2 GB; about 97 min for 1 GB). Deploy col4pg.sh and col_route_gate.py together, by new file + mv.
set -u -o pipefail; R0=/srv/opentallas-scratch2/claude/COL-REBUILD/op/wv; U=$1; MODE=$2; LIM=$3; B=${OPB:-/srv/opentallas-scratch2/claude/COL-REBUILD/op}; W=$B/w/$U; E=$W/kit/s2/eco; RT=/srv/opentallas-scratch2/claude/rt/50ed13b1ab68; [ -d $RT ] || RT=/srv/opentallas-scratch3/claude/rt-data/50ed13b1ab68; bash /srv/opentallas-scratch2/claude/COL-REBUILD/op/wv/mkrtblkd.sh || { echo STOP private tools; exit 3; }; P=/srv/opentallas-scratch2/claude/COL-REBUILD/op/rtblk/50ed13b1ab68/tools/die_plan; TB=$B/wv/core_missing.json
NC=$(ls -d /srv/opentallas-scratch2/claude/rt/*/tools/die_plan/nomcap_libs /srv/opentallas-scratch3/claude/rt-data/*/tools/die_plan/nomcap_libs 2>/dev/null | head -1); C=$W/kit/s2/c3_$MODE; mkdir -p $C; say(){ echo "C3 $(date +%T) ${U##*__} $*"; }
[ -d $P ] || { say STOP no tools; exit 3; }; FSO=${FSO:-$E/so_out}; BASE=$E/so_run/results/asap7/dp_$U/base; [ $MODE = adopt ] && BASE=$W/kit/run/results/asap7/dp_$U/base; [ -s $BASE/6_final.odb ] || { say STOP no base; exit 4; }; ORD="openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -exit"
MY=$$; ( while kill -0 $MY 2>/dev/null; do g=$(df -BG --output=avail $W | tail -1 | tr -dc 0-9); docker stats --no-stream --format '{{.Name}}\t{{.MemUsage}}' 2>/dev/null | grep -F "${U##*__}" | sed "s/^/$(date +%T)\t$g\t/" >> $C/mem.tsv
 [ "$g" -lt $LIM ] && [ ! -e $C/diskwarn ] && { echo "C3 WARN disk $g GB below $LIM, route goes on (FLEET 26 Dec 03:0x: only FLEET stops a running route)"; touch $C/diskwarn; }; sleep 30; done ) &
ok(){ [ ! -e $C/DISKSTOP ] || { say STOP disk; exit 7; }; }
GATE=${GATE:-$R0/col_route_gate.py}; [ -s $GATE ] || { say "STOP no route check gate $GATE"; exit 3; }
python3 -I -B $GATE preflight --die-plan $P --counted-sha-file $W/counted.sha --candidate "${CBASE:-}" --candidate $BASE/6_final.odb --candidate $W/kit/run/results/asap7/dp_$U/base/6_final.odb ${NOBASE:+--no-base} --args-out $C/gate.args || exit 6
RD=$W/kit/rtl; bash $B/wv/ckstop.sh $U $BASE/6_final.odb $W/kit/constraint.sdc $RD || { say "STOP constraints do not belong to this column"; exit 7; }
coreblk(){ # inner core metal the block views lack: blockages + nets lying on it. $1 tag $2 db $3 blkdir ; 0 clean, 9 nets, 8 failed
 mkdir -p $3; docker run --rm --network none --memory 16g -u $(id -u):$(id -g) --name s81col-c3-${U##*__}-$MY-cb$1 -v $B/wv:/s:ro -v $TB:/miss.json:ro -v $(readlink -f $2):/d.odb:ro -v $C:/o -v $3:/blk -e DB=/d.odb -e MISS=/miss.json -e BLKDIR=/blk -e OUT=/o/coreblk$1.json -e NETS=/o/coreblk$1.nets -e NAME=${U##*__}_$1 openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -python -exit /s/coreblk.py < /dev/null > $C/coreblk$1.log 2>&1
 grep -aq "^COREBLK .*unknown views \[\].* END" $C/coreblk$1.log && [ -e $C/coreblk$1.nets ] || { say "core view check failed: $(grep -aE '^COREBLK|rror' $C/coreblk$1.log | tail -1 | cut -c1-300)"; return 8; }; grep -a "^COREBLK .* END" $C/coreblk$1.log | cut -c1-400; [ -s $C/coreblk$1.nets ] && return 9; return 0; }
blkseen(){ local f n; for f in $W/kit/blk_cores/block_M*.tsv; do [ -z "${2:-}" ] || [[ ! $f =~ block_M[89].tsv ]] || continue; n=$(grep -c . $f); grep -aq "OT_HEI_ROUTE blocked $n rect(s) on [M0-9]* from $(basename $f) for this route" $1 || { say "STOP blockages of $(basename $f) ($n) not taken by the route"; return 1; }; done; }
START=$BASE/6_final.odb; [ $MODE = adopt ] && START=$W/adopt/reviewed.odb; coreblk start $START $W/kit/blk_cores; q=$?; [ $q = 0 ] || [ $q = 9 ] || { say "STOP core view check"; exit 6; }; [ $q = 9 ] && [ $MODE = adopt ] && { cat $W/o/v4nets.txt $C/coreblkstart.nets | sort -u > $C/v4n && cat $C/v4n > $W/o/v4nets.txt; }; ls $W/kit/blk_cores/block_M*.tsv > /dev/null || { say "STOP no blockages"; exit 6; }; sha256sum $W/kit/blk_cores/* $P/hold_eco_internal_run.py $TB > $C/blockages.sha
if [ $MODE = eco ]; then A=$W/kit/s2/eco3
 { python3 -I $B/wv/p3nets.py $E 2>/dev/null; cat $W/o/v4nets.txt $C/coreblkstart.nets; } | tr -d '\\' | grep . | sort -u | sed 's/\[/\\[/g; s/\]/\\]/g' > $C/first_nets.txt; say "nets to release $(grep -c . $C/first_nets.txt)"
 hv=$(python3 -I -c "import json,sys;h=json.load(open(sys.argv[1]))['internal_hold'];assert h['complete'];print(h['violators'],h['wns_ps'])" $FSO/signoff.json) || { say STOP no hold census; exit 9; }; say "hold ends left, new core libraries: $hv"
 if [ "${hv%% *}" = 0 ]; then say "no hold end left: reroute only"; DIRECT=1; I=$E/ins; DB=$BASE/6_final.odb; else
 if [ ! -s $A/ins/route/hei_routed.odb ]; then
 python3 -I $P/hold_eco_internal_run.py --base $BASE --kit $W/kit --name dp_$U --out $A --first-signoff $FSO --threads 16 --freeze-unrelated --stop-after-route --drt-end-iter 16 --hold-reserve-ps 3 --avoid-frozen-m2 --slot-radius-um 20 --die-spots $W/o/v4spots.tsv --die-spots-layers V4 --extra-nets @$C/first_nets.txt --sign-image openroad/orfs:latest > $C/first.log 2>&1; r=$?; ok; say "first pass rc $r (5 = routed, stopped as asked)"; [ $r = 5 ] || { tail -4 $C/first.log | cut -c1-300; exit 5; }; fi; I=$A/ins; DB=$I/route/hei_routed.odb; fi
elif [ $MODE = adopt ]; then A=$W/kit/s2/eco; I=$A/ins; DB=$I/route/hei_routed.odb; [ -s $W/PICTURE_OK ] || { say STOP no PICTURE_OK; exit 9; }; ( cd $W/adopt && sha256sum -c reviewed.sha > /dev/null ) || { say "STOP reviewed db changed"; exit 9; }
 [ -s $W/o/v4spots.tsv ] && [ -s $W/o/v4nets.txt ] || { say "STOP no V4 lists"; exit 9; }; [ -s $W/so/signoff.json ] || { say STOP no first sign-off; exit 9; }
 if [ ! -s $DB ]; then say "first pass, prepared database"
 python3 -I $P/hold_eco_internal_run.py --base $BASE --kit $W/kit --name dp_$U --out $A --first-signoff $W/so --threads 16 --plan-file $W/o/clock_plan.tsv --insert-tcl $W/adopt/adopt.tcl --insert-corner ff --max-ends 10000000 --max-worst-ps 10000000 --min-setup-room-ps -42.0 --skip-setup-room --freeze-unrelated --stop-after-route --drt-end-iter 10 --die-spots $W/o/v4spots.tsv --die-spots-layers V4 --extra-nets @$W/o/v4nets.txt --sign-image openroad/orfs:latest > $C/first.log 2>&1; r=$?; ok; say "first pass rc $r (5 = routed, stopped as asked)"; [ $r = 5 ] || { [ $r = 4 ] && [ -e $W/o/blk.ok ]; } || { tail -4 $C/first.log | cut -c1-300; exit 5; }; fi
 [ ! -e $W/o/blk.ok ] || [ -e $C/padfin.ok ] || { python3 -I -B $R0/padfin.py $W $U $C $P $R0 | tee $C/padfin.log; [ -e $C/padfin.ok ] || { say "STOP pad blockages"; exit 5; }; }
elif [ $MODE = p3 ]; then I=$E/ins; DB=$I/pass3/route/hei_routed.odb; else I=$W/kit/s2/eco2r/ins; DB=$I/route/hei_routed.odb; fi
RPT=$(dirname $DB)/hei_drc.rpt; LOG=$(dirname $(dirname $DB))/route.log; [ -d $I/route_pass1 ] && LOG=$I/pass2/route.log; [ -n "${DIRECT:-}" ] && RPT=$I/route/hei_drc.rpt; [ -s $DB ] && [ -e $RPT ] || { say STOP no start db; exit 4; }; [ -n "${DIRECT:-}" ] || blkseen $I/route.log first || exit 6
[ ! -e $C/padfin.ok ] || for l in M8 M9; do cp $C/pads_$l.tsv $W/kit/blk_cores/block_$l.tsv || exit 6; done   # the die pads stay blocked in every repair round, as temporary rects of the route
scan(){ mkdir -p $C/scan$1; cp $P/odb_short_scan.py $C/scan$1/; docker run --rm --network none -u $(id -u):$(id -g) --name s81col-c3-${U##*__}-$MY-scan$1 -v $2:/input.odb:ro -v $C/scan$1:/out -v $W/kit/pins.json:/pins.json:ro -e OT_SHORT_SCAN_ARGS='/input.odb --out /out/short_scan.json --min-wired-frac 0.5 --max-list 2000 --pins-json /pins.json --die-pads' openroad/orfs:latest /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -python -exit /out/odb_short_scan.py > $C/scan$1/scan.log 2>&1
 python3 -I - $C/scan$1/short_scan.json $3 $C/nets$1.txt $1 <<'Q'
import json,re,sys
d=json.load(open(sys.argv[1])); t=open(sys.argv[2],errors='replace').read(); s=set(); st=d['stats']
for x in d['pairs_full']: s|={x[1],x[2]}
for x in d['sites']: s|={x['a'],x['b']}
for l in re.findall(r'srcs: (.*)',t): s|={x[4:] for x in l.split() if x.startswith('net:')}
for x in d.get('macro_sites',[]): s.add(x['a'])   # COL-REBUILD macro release (as SF-COL-DRC): nets over core metal are released; ok still needs 0 overlaps
s={x.replace('\\','') for x in s if not re.match('VDD|VSS',x)}; open(sys.argv[3],'w').write(''.join(x+'\n' for x in sorted(s)))
m=t.count('violation type'); L=st['macro_pin_landing']['open_on_suspect']; print('C3 SCAN',sys.argv[4],'shorts',d['shorts'],'macro overlaps',d['macro_overlaps'],'router markers',m,'nets to release',len(s),'wired',st['wired'],'of',st['nets'],'suspect pin opens',L)
ok=d['shorts']==0 and d['macro_overlaps']==0 and m==0 and L==0 and not d['truncated'] and not d['unrouted'] and st['wired']>0
sys.exit(0 if ok else 9 if s else 8)
Q
}
CL=$(grep -hoE 'ceiling M[0-9]+' $I/route.log 2>/dev/null | head -1 | cut -d' ' -f2); [ -n "$CL" ] || { say STOP no ceiling; exit 4; }; n=0
K2=${U##*__}; mkdir -p $C/blk
corechk(){ # both new cores against the routed db: via distances (cutprep5) and the clock pin strips / added M4 metal (fit566f); nets to release are added to nets$1.txt. 0 clean, 9 nets, 8 failed
 local h=$(sha256sum $2 | cut -c1-64) t=c3_${K2}_$1; bash $B/wv/cutprep5e.sh $t $2 $h > $C/core$1.log 2>&1; grep -aq "^CUTPREP $t END 0" $C/core$1.log || { say "core check failed: cuts"; return 8; }
 docker run --rm --network none --memory 16g -u $(id -u):$(id -g) --name s81col-c3-$K2-$MY-fit$1 -v $B/wv:/s:ro -v $(readlink -f $2):/d.odb:ro -v $C:/o -e DB=/d.odb -e OUT=/o/fit$1.json -e NAME=$t -e BLK=/o/blk/block_M4.tsv openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -python -exit /s/fit566f.py < /dev/null >> $C/core$1.log 2>&1; [ -s $C/fit$1.json ] && [ -s $C/blk/block_M4.tsv ] || { say "core check failed: clock pin"; return 8; }
 coreblk $1 $2 $C/blk$1; [ $? = 8 ] && return 8
 python3 -I - $C/fit$1.json $CONFD/conf_$t/nets.txt $C/nets$1.txt $C/coreblk$1.nets <<'Q'
import json,sys,os
f=json.load(open(sys.argv[1])); s={l.strip().replace('\\','') for l in open(sys.argv[2]) if l.strip()}; c=len(s); t=set()
for x in f:
    t|={z[1].replace('\\','') for z in x['other_net_near']}
    if not x['ok'] and not x['other_net_near'] and x['net']: t.add(x['net'].replace('\\',''))
s|={l.strip().replace('\\','') for l in open(sys.argv[4]) if l.strip()}; have={l.strip() for l in open(sys.argv[3])} if os.path.exists(sys.argv[3]) else set()
open(sys.argv[3],'w').write(''.join(x+'\n' for x in sorted(have|s|t))); print('C3 CORECHK nets with a via too close',c,'nets at the new clock pin metal',sorted(t),'bad clock pins',sum(not x['ok'] for x in f)); sys.exit(9 if s|t else 0)
Q
}
while :; do scan $n $DB $RPT; r=$?; ok; if [ $r = 0 ] || [ $r = 9 ]; then corechk $n $DB; q=$?; [ $q = 0 ] || [ $q = 9 ] || { say "STOP core check rc $q"; exit 6; }; [ $q = 9 ] && r=9; fi; [ $n = 0 ] && [ -n "${DIRECT:-}" ] && { { cat $C/nets0.txt; tr -d "\\\\" < $C/first_nets.txt; } | sort -u > $C/n0 && cat $C/n0 > $C/nets0.txt; r=9; }; [ $r = 0 ] && break; [ $r = 9 ] || { say "STOP scan rc $r"; exit 6; }; n=$((n+1)); [ $n -le 5 ] || { say "STOP shorts left after 5 rounds"; exit 6; }
 T=$C/r$n; mkdir -p $T/route; [ -e $T/in.odb ] || ln $DB $T/in.odb || cp $DB $T/in.odb; printf 'capture\tstage\tname\tx_um\ty_um\torient\n' > $T/cells.tsv; X=$(sed '/^clknet/!{s/\[/\\[/g; s/\]/\\]/g}; s/^/{/; s/$/}/' $C/nets$((n-1)).txt | tr '\n' ' ')
 docker run --rm -u $(id -u):$(id -g) --network none --name s81col-c3-${U##*__}-$MY-$n -v $NC:/nomcap:ro -v $I:/out -v $T:/t -v $P/post_route_drv:/ro:ro -v $W/kit:/work:ro -e OT_HEI_LIBS=/out/libs.txt -e OT_HEI_PG_DIR=/work -e OT_HEI_THREADS=16 -e OT_HEI_MAX_LAYER=$CL -e OT_HEI_FREEZE_UNRELATED=1 -e OT_HEI_CLK_FREEZE=/clk_freeze.tcl -v $P/clk_freeze.tcl:/clk_freeze.tcl:ro -v $W/o/v4spots.tsv:/v4spots.tsv:ro -e OT_HEI_BLOCK_TSV=/v4spots.tsv -e OT_HEI_BLOCK_LAYERS=V4 -v $W/kit/blk_cores:/blk:ro -e OT_HEI_BLOCK_DIR=/blk -e OT_HEI_IN=/t/in.odb -e OT_HEI_CELLS=/t/cells.tsv -e OT_HEI_OUT=/t/route -e OT_ECO_DRT_MAX_ITER=16 -e "OT_HEI_EXTRA_NETS=$X" $ORD /ro/hold_eco_internal_route.tcl > $T/route.log 2>&1; r=$?; ok
 [ $r = 0 ] && grep -q OT_HEI_ROUTE_DONE $T/route.log && [ -s $T/route/hei_routed.odb ] || { say "STOP round $n route rc $r"; grep -aE "ERROR|FAIL" $T/route.log | tail -3 | cut -c1-200; exit 5; }
 blkseen $T/route.log || exit 6; DB=$T/route/hei_routed.odb; RPT=$T/route/hei_drc.rpt; LOG=$T/route.log; say "round $n routed, $(grep -a 'Number of viol' $LOG | tail -1 | cut -c1-80)"; done
say "clean after $n rounds, sign-off next"
# COORD 12-25 23:00: takes the short-cut M5-M6 supply vias (V5.M6.AUX.2) out of the routed db; vias on straps with fewer than 4 full vias stay and are listed; replaced by a full via where a row lies past the last full via; controls inside
# before the edit: base of the check for a never-counted column
python3 -I -B $GATE routed --routed-db $DB --drc-rpt $RPT --record $C/routed.base || exit 6
bash $B/wv/dropshort3.sh ${U##*__} $DB $C/drop > $C/drop.log 2>&1; q=$?; grep -a "^DROPSHORT" $C/drop.log | cut -c1-400; [ $q = 0 ] && [ -s $C/drop/dropped.odb ] || { say "STOP short supply vias rc $q"; exit 6; }; bash $B/wv/railck.sh ${U##*__} $C/drop/dropped.odb $C/rail $DB | tee -a $C/drop.log; [ ${PIPESTATUS[0]} = 0 ] || { say "STOP rail check"; exit 6; }; DB=$C/drop/dropped.odb
python3 -I - $P $DB $RPT $LOG $C $W/kit dp_$U $BASE $I <<'Q'
import sys,shutil,subprocess,os,json
from pathlib import Path as Z
P,DB,RPT,LOG,C,K,N,E,I=sys.argv[1:]; sys.path.insert(0,P); import hold_eco_internal_run as H, route_bind as RB
C=Z(C); base=Z(E); b=C/'so_run/results/asap7'/N/'base'; b.mkdir(parents=True,exist_ok=True); rp=C/'so_run/reports/asap7'/N/'base'; rp.mkdir(parents=True,exist_ok=True)
shutil.copy(Z(K)/'config.mk',C/'so_run/config.mk'); H.copy_writable(DB,b/'6_final.odb'); [H.copy_writable(base/f,b/f) for f in('1_2_yosys.v','6_final.v','6_final.sdc','clock_period.txt') if (base/f).is_file()]
(C/'wv.tcl').write_text(H.write_verilog_tcl()); us=['-u','%d:%d'%(os.getuid(),os.getgid())]; im='openroad/orfs:asap7lock'
r=subprocess.run(['docker','run','--rm']+us+['-v','%s:/b'%b,'-v','%s:/wv.tcl:ro'%(C/'wv.tcl'),im,H.OPENROAD,'-no_init','-exit','/wv.tcl'],capture_output=True,text=True); assert 'WV_DONE' in r.stdout,r.stdout[-300:]
shutil.copy(RPT,rp/'5_route_drc.rpt')   # pre-edit router report, kept for the record only: it is NOT a receipt for the edited database (col_route_gate.py check below)
Q
[ $? = 0 ] || { say STOP tail; exit 5; }; b=$C/so_run/results/asap7/dp_$U/base; bash $B/wv/ckstop.sh $U $b/6_final.odb $W/kit/constraint.sdc $RD || { say "STOP constraints"; exit 7; }
python3 -I -B $GATE check --die-plan $P --odb $b/6_final.odb --image openroad/orfs:asap7lock --args-file $C/gate.args --counted-sha-file $W/counted.sha --routed-record $C/routed.base ${NOBASE:+--no-base} --log $C/bindcheck.log || exit 6
OT_SIGNOFF_PROFILE=minimal OT_ROUTE_BIND_BUDGET_S=10800 python3 -I $P/signoff.py run --base $b --kit $W/kit --sdc $W/kit/constraint.sdc --name dp_$U --corners tt,ff --margin-policy nominal --image openroad/orfs:latest --docker docker --out $C/so_out > $C/so.log 2>&1
python3 -I - $C <<'Q'
import json,sys
d=json.load(open(sys.argv[1]+'/so_out/signoff.json')); t=d['corners']['tt']; print('C3 SIGNOFF',d['verdict'],d['reasons'],'sha',d['inputs'].get('odb_sha256','')[:12]); print('C3 SETUP all path ends',{k:t.get(k) for k in('sdc_wns_max','std_wns_max','sdc_nviol_max','std_nviol_max')},'hold',json.dumps(d.get('internal_hold'))[:260],'lint',(d.get('sdc_lint') or {}).get('verdict'),'drc',{k:v for k,v in d['checks']['drc'].items() if k in('verdict','count','binding')})
Q
python3 -I -B $GATE record --odb $b/6_final.odb --signoff $C/so_out/signoff.json || exit 6
say "peak $(cut -f4 $C/mem.tsv | cut -d/ -f1 | sort -h | tail -1) disk $(du -sm $C | cut -f1) MB"; say END
