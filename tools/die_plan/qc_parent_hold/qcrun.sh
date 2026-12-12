#!/bin/bash
# DIE-PORT-HOLD QC su parent FF hold vs COUNTED lane-core libs. usage: qcrun.sh UNIT MODULE LANES(comma, e.g. 4,5,6,7)
set -u
B=/srv/opentallas-scratch2/claude/DIE-PORT-HOLD
U=$1; M=$2; LANES=$3
V=$B/qcviews/$U; O=$B/qcout/$U; mkdir -p $O
export PYTHONDONTWRITEBYTECODE=1
date -u +"START %F %T UTC" | tee $O/run.log
t0=$(date +%s)
zstd -dc $V/6_final.spef.zst > $O/6_final.spef || { echo SPEF_FAIL; exit 2; }
echo "spef unzstd $(( $(date +%s)-t0 )) s size $(stat -c %s $O/6_final.spef)" | tee -a $O/run.log
LIBS=$(python3 -I - <<PY
import sys
sys.path.insert(0,"$B/tools/die_plan")
import die_sta
l=die_sta.corner_libs("FF", None, [])
l+=["$B/qcviews/lanelibs/qfd_qc_su_lane_w_l%s_ff.lib"%n for n in "$LANES".split(",")]
print(" ".join(l))
PY
)
{
for l in $LIBS; do echo "read_liberty $l"; done
echo "read_verilog $V/6_final.v"
echo "link_design $M"
echo "read_spef $O/6_final.spef"
echo "source $V/6_final.sdc"
echo "set_propagated_clock [all_clocks]"
echo 'set cores [get_cells {u_bound.u_lane*}]'
echo 'set pins {}'
echo 'foreach c $cores { foreach p [get_pins [get_full_name $c]/*] { if {[get_property $p direction] == "input"} { lappend pins $p } } }'
echo 'puts "LANE_INPUT_PINS [llength $pins]"'
echo "report_checks -path_delay min -to \$pins -slack_max 100 -format end -group_path_count 200000 -endpoint_path_count 1 > $O/lane_hold_ends.rpt"
echo "report_checks -path_delay min -to \$pins -slack_max 0 -format full_clock_expanded -group_path_count 3 > $O/lane_hold_worst3.rpt"
echo "report_checks -path_delay min -slack_max 0 -format end -group_path_count 3000 -endpoint_path_count 1 > $O/all_hold_neg_ends.rpt"
echo "report_wns -min"
echo "puts DONE"
} > $O/run.tcl
/usr/bin/time -v $HOME/.local/opentallas-tools/bin/sta -no_splash -threads 8 -exit $O/run.tcl > $O/sta.log 2> $O/time.log
echo "STA rc=$? elapsed_total $(( $(date +%s)-t0 )) s" | tee -a $O/run.log
grep -E "Maximum resident|Elapsed" $O/time.log | tee -a $O/run.log
rm -f $O/6_final.spef
date -u +"END %F %T UTC" | tee -a $O/run.log
