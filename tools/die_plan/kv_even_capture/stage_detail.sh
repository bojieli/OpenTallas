#!/usr/bin/env bash
# stage_detail.sh KIT SOURCE_GRT_DB DETAIL_DIR
set -euo pipefail
kit=$(realpath "$1")
db=$(realpath "$2")
here=$(cd "$(dirname "$0")" && pwd)
out="$3"
mkdir "$out"
cd "$out"
base=run/results/asap7/hc_kv3_hgcol_ea__319_68x1520_64/base
mkdir -p "$base" macros
ln "$kit"/*.tcl "$kit/vclk_ff.sdc" "$kit/constraint.sdc" .
cp "$kit/config.mk" .
ln "$db" "$base/5_1_grt.odb"
cp "$kit/$base/4_cts.sdc" "$base/5_1_grt.sdc"
cat >> "$base/5_1_grt.sdc" <<'SDC'
set_clock_uncertainty 60 -setup [all_clocks]
foreach {a b} {clk vclk vclk clk} {
    set_clock_uncertainty -from [get_clocks $a] -to [get_clocks $b] -setup 60
}
SDC
ln "$kit"/macros/*.lib macros/
pack=/srv/opentallas-scratch2/claude/COREGDS-PACK
gds=()
for item in e0__de3bf772e5e0 e2__070fb2655ae3 e6__3796388a9905; do
    master=kv3_head_eighth_${item%__*}
    tag=kv3_head_eighth_$item
    for ext in lef corridor.json; do
        ln "$pack/corridor_views/$tag.$ext" "macros/$master.$ext"
    done
    for ext in gds gds.json; do ln "$pack/$tag.$ext" "macros/$master.$ext"; done
    gds+=("/work/macros/$master.gds")
done
printf '\nexport ADDITIONAL_GDS = %s\noverride export PRE_DETAIL_ROUTE_TCL = /work/pre_detail.tcl\n' "${gds[*]}" >> config.mk
cp "$here"/{detail.sh,pre_detail.tcl,fresh.tcl} .
