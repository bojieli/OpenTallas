#!/bin/bash
# CLOSURE-KV 12-19: dry generation of kv3_pv_v3 from the private root (recipe of KV-PV-REBUILD p17_tools/gen_dry.sh), then the checks.
# usage: ckv_gen_dry.sh M11|M9
set -u
MAXL=${1:?M11 or M9}
W=/srv/opentallas-scratch2/claude/CLOSURE-KV/v3band
R=$W/privroot; L=$W/privlaunch; G=$W/gen_dry_$MAXL
P=$W/plan_row_CLOSUREKV_v3.json; A=$W/asbuilt_C3_ROW6.closurekv.json; BO=$W/bind/out
POR=$R/physical/die_plan/qwen_kvsys/plan_of_record
SC=$POR/sidecar_kvdie_row6_1201.json
[ -e $G ] && { echo "REFUSE $G exists"; exit 2; }
mkdir -p $G
echo "tool shas: $(sha256sum $L/tools/die_plan/gen.py $L/tools/die_plan/bind.py | cut -c1-12 | tr '\n' ' ')" | tee $G/tool_shas.txt
export OT_GEN_STACK13=1 OT_GEN_STACK13_MAX=$MAXL OT_GEN_DIE_BAYS=1 OT_PLAN_REMAP_BASE=$POR/plan_row_KV-AREA-C5.json
cd $L
python3 -I -B tools/die_plan/bind.py kit-rtl $P --out $BO --type kv3_pv_v3 --kit $G/kit --src-tree $R --asbuilt $A > $G/kitrtl.log 2>&1
echo "kitrtl rc=$?" | tee -a $G/status.txt
python3 -I -B tools/die_plan/gen.py phys $P --types kv3_pv_v3 --out $G/out --rtl-root $R --trial --kit-rtl kv3_pv_v3=$G/kit/kit_rtl.f --clock-landing $SC > $G/gen.log 2>&1
echo "gen rc=$?" | tee -a $G/status.txt
K=$G/out/kv3_pv_v3
echo "FAIL/ERROR/REFUSE lines in gen.log: $(grep -cE 'FAIL|ERROR|REFUSE' $G/gen.log)" | tee -a $G/status.txt
grep -E 'FAIL|ERROR|REFUSE' $G/gen.log | head -5 | cut -c1-300
echo "grid snaps: $(grep -c OT_MACRO_GRID_SNAP $G/gen.log)" | tee -a $G/status.txt
grep -E "u_pvg2_p3|cland_i_vport_E_N_vo_d2" $K/macro_place.tcl | cut -c1-140 | tee -a $G/status.txt
grep -n "ring:i_vport_W_N_vo_d2" $K/landing_placement.tcl | cut -c1-200 | tee -a $G/status.txt
grep -E "MAX_ROUTING_LAYER|DIE_AREA" $K/config.mk | tee -a $G/status.txt
python3 -I - $K/io.tcl <<'EOF' | tee -a $G/status.txt
import re, sys, collections
pins = collections.defaultdict(list); n = 0
for ln in open(sys.argv[1]):
    m = re.search(r"place_pin -pin_name \{([^}]*)\} -layer (\S+) -location \{(\S+) (\S+)\} -pin_size \{(\S+) (\S+)\}", ln)
    if not m: continue
    n += 1; x, y, w, h = map(float, m.group(3, 4, 5, 6)); pins[m.group(2)].append((x - w / 2, y - h / 2, x + w / 2, y + h / 2, m.group(1)))
ov = 0
for lay, ps in pins.items():
    ps.sort()
    for i, a in enumerate(ps):
        for b in ps[i + 1:]:
            if b[0] >= a[2] - 1e-9: break
            if min(a[3], b[3]) - max(a[1], b[1]) > 1e-9: ov += 1
print("io.tcl place_pin %d, overlapping same-layer pin pairs %d" % (n, ov))
EOF
echo "macro_place sha: $(sha256sum $K/macro_place.tcl | cut -c1-8)" | tee -a $G/status.txt
echo finished >> $G/status.txt
