#!/bin/bash
# rbl_inst_check.sh NEWDIR OLDDIR : parse each slice source with and without OT_S81_COLL_RBL1 and count the lane parameters
set -u; n=0; r=0
for f in $1/*.sv; do b=$(basename $f)
  yosys -q -p "read_verilog -sv $f; write_rtlil /tmp/off.il" >/dev/null 2>/tmp/e || { echo "PARSE off $b"; head -2 /tmp/e; r=1; }
  yosys -q -p "read_verilog -sv -DOT_S81_COLL_RBL1 $f; write_rtlil /tmp/on.il" >/dev/null 2>/tmp/e || { echo "PARSE on $b"; r=1; }
  yosys -q -p "read_verilog -sv $2/$b; write_rtlil /tmp/old.il" >/dev/null 2>&1
  c='s/attribute .src.*//; /^# Generated/d; /autoidx/d'; same=$(cmp -s <(sed "$c;s#$1##g" /tmp/off.il) <(sed "$c;s#$2##g" /tmp/old.il) && echo same || echo DIFFER)
  lanes=$(grep -cE "cell .dsfd_coll_lane_[ew]_safe8_ntf" /tmp/on.il); on=$(grep -cE "parameter .*RBL" /tmp/on.il); off=$(grep -cE "parameter .*RBL" /tmp/off.il)
  echo "$b lanes $lanes RBL-on $on RBL-off $off default-netlist $same"; [ $lanes = $on ] && [ $off = 0 ] && [ $same = same ] && [ $lanes -gt 0 ] || r=1; n=$((n+on))
done; echo "TOTAL $n RESULT $([ $r = 0 ] && echo PASS || echo FAIL)"; exit $r
