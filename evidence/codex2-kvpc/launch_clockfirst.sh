set -eu
r=$PWD
base=router/run/results/asap7/dp_kv3_pc_v1__cl23f6a148/base
while ! test -s "$base/4_cts.odb"; do sleep 30; done
echo "2fce8dccd2193a5f46e160d52dc69c1d68d911b1564d54209724f1023f114262  $base/4_cts.odb" | sha256sum -c
sed 's@/scripts/preserve_grt.tcl@/scripts/clockfirst_pre.tcl@;s/-congestion_iterations 4/-congestion_iterations 12/' recipe/branch_route.mk >recipe/clockfirst.mk
printf '%s\n' 'override export OT_GRT_CLOCK_FIRST = 1' 'override export OT_GRT_CLOCK_FIRST_RES_AWARE = 1' >>recipe/clockfirst.mk
printf '%s\n' 'source /scripts/preserve_grt.tcl' 'source /work/grt_clock_first.tcl' 'if {![llength [info commands ::ot_gcf_gr_orig]]} {error "clock-first routing unavailable"}' >recipe/clockfirst_pre.tcl
sed 's@/scripts/branch_route.mk@/scripts/clockfirst.mk@g' recipe/branch_route.sh >recipe/clockfirst.sh
mkdir -p router/run/{objects,reports,logs}/asap7/dp_kv3_pc_v1__cl23f6a148/base
cd router
nohup ~/.local/bin/ot-run --hosts epyc13 --dir "$PWD" --threads 16 --mem 80 -- bash ../recipe/clockfirst.sh >route.receipt 2>&1 </dev/null &
cd "$r"
nohup python3 recipe/monitor.py epyc13 recipe >monitor.log 2>&1 </dev/null &
nohup python3 recipe/after_export.py epyc13 >after_export.log 2>&1 </dev/null &
