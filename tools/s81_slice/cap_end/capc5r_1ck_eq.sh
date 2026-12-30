#!/bin/bash
# capc5r_1ck_eq.sh OUTDIR  (repo root, on a build host). Port check, then lockstep tb_capc5r_1ck_eq in the three
# cap_rt forms (base, rf1, rf1ol) on five cap_model streams. Exit 0 iff the port check passes, every CMUT=0 run has
# 0 mismatches, the all-lane real streams run fault-free with valid outputs, and every wrong-input control gives
# mismatches.
set -u; O=$1; mkdir -p "$O"
V=${VERILATOR:-verilator}; S=rtl/dsrom_sys/s81_dv/slice; T=tools/s81_slice/cap_end
SRCS="rtl/lib/ot_rst_relay.sv rtl/hdc/ot_hdc_delay.sv rtl/hdc/ot_hdc_delay_rf.sv rtl/hdc/ot_hdc_cg.sv rtl/proto/ot_fp32_add_rne_pipe.sv
 physical/asap7_memory_macros_v2/ot_sram_1r1w_512x128_m4_r2c2/ot_sram_1r1w_512x128_m4_r2c2.v rtl/dsrom_sys/s81_static_net/ot_s81_retn_static.sv
 $S/ot_s81sl_cap_tr.sv $S/ot_s81sl_cap_ld.sv $S/ot_s81sl_cap_ed.sv $S/ot_s81sl_cap_rt.sv rtl/common/landed_parent/ot_pl_land.sv
 rtl/common/landed_parent/ot_pl_land_n32.sv rtl/common/landed_parent/ot_pl_land_rst_copy.sv $S/lp/ot_s81sl_capc5r.sv
 $S/lp/ot_s81sl_capc5r_1ck.sv rtl/dsrom_sys/s81_static_net/gen/dsfd_node_NNfu.sv rtl/dsrom_sys/s81_static_net/gen/dsfd_rstg.sv
 rtl/dsrom_sys/s81_die_bind/ot_s81_static_lane_cross_hr.sv rtl/dsrom_sys/s81_die_bind/ot_s81_static_column_ingress_hr.sv
 rtl/dsrom_sys/s81_die_bind/glue/dsfd_cfifo_crs.sv $T/tb_capc5r_1ck_eq.sv"
FLAGS="--binary --timing -O1 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD -Wno-WIDTH --build-jobs ${J:-4} -j ${J:-4}"
rc=0
python3 $T/capc5r_1ck_ports.py || rc=1
for v in real:1 real:2 random:1 random:2 random:3; do
  python3 tools/s81_slice/cap_model.py gen --case ${v%:*} --seed ${v#*:} --out "$O/vec_${v%:*}_${v#*:}" > "$O/gen_${v%:*}_${v#*:}.log" 2>&1 || { echo "GEN_FAILED $v"; exit 4; }
done
build() {  # name NL CMUT defines...
  B=$O/obj_$1; nl=$2 m=$3; shift 3
  $V $FLAGS "$@" -GNL=$nl -GCMUT=$m --top-module tb_capc5r_1ck_eq -Mdir "$B" $SRCS > "$B.build.log" 2>&1 \
    || { echo "BUILD_FAILED $B"; grep -m6 "%Error" "$B.build.log"; rc=1; return 1; }
}
sim() {  # name vector
  l=$("$O/obj_$1/Vtb_capc5r_1ck_eq" +DIR="$O/vec_$2" +T=$(cat "$O/vec_$2/T") | grep CAPC5R_1CK_EQ); echo "$1 $2 $l"
}
RF1="-DOT_S81_CAP_RT_RF1 -DOT_S81_CAP_RT_FACE_REGS"
for form in base rf1 rf1ol; do
  case $form in base) D="";; rf1) D="$RF1";; rf1ol) D="$RF1 -DOT_S81_CAPC5R_OLATCH -DOT_S81_CAP_RT_RF1_NOLAT";; esac
  for nl in 3 6 8; do
    build ${form}_$nl $nl 0 $D || continue
    for v in real_1 real_2 random_1 random_2 random_3; do
      sim ${form}_$nl $v; echo "$l" | grep -qE " mismatches 0$" || rc=1
      # activity floor: with all lanes live the real streams must run fault-free with both directions valid
      case $nl:$v in 8:real_*) echo "$l" | grep -qE " PASS .* s_valid_edges [1-9][0-9]* n_valid_edges [1-9][0-9]* fault_edges 0 " \
        || { echo "NO_ACTIVITY ${form}_$nl $v"; rc=1; };; esac
    done
  done
done
for m in 1 2 3 4 5 6 7; do
  build ctl$m 8 $m || continue
  sim ctl$m real_1
  echo "$l" | grep -qE " mismatches [1-9]" || { echo "CONTROL_NOT_CAUGHT CMUT=$m"; rc=1; }
done
echo "CAPC5R_1CK_EQ_EXIT $rc"; exit $rc
