#!/usr/bin/env bash
# LI-SVCJOIN bench driver (repo root): tools/s81_dv/svc_rs/lijoin_bench.sh OUTDIR [extra verilator -D flags]
set -uo pipefail
VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
O=$1; shift || true; EXTRA=("$@")
D=rtl/dsrom_sys/s81_dv/svc_rs
mkdir -p "$O"
"$VL" --binary --top-module tb_lijoin -Mdir "$O/obj" -j 16 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD --x-initial 0 --x-assign 0 \
  -I$D -DOT_SVC_LIJOIN "${EXTRA[@]}" rtl/hdc/v41x/ot_hdc_v41x_attn_tile_s.sv rtl/hdc/v41x/ot_hdc_v41x_attn_tile.sv \
  rtl/hdc/ot_hdc_fp32_f12.sv rtl/hdc/ot_hdc_fastfp.sv rtl/hdc/ot_hdc_fp32_add_lat.sv rtl/hdc/ot_hdc_prefix.sv \
  $D/dsdv_svc_sx_hrow.sv $D/test/tb_dsdv_svc_sx_hrow_lijoin.sv > "$O/build.log" 2>&1 || { tail -30 "$O/build.log"; exit 1; }
B=$O/obj/Vtb_lijoin
for s in 0 1 2 3 4 5 6 7 8; do $B +DSKEW=$s +DPER=3 +DMODE=0 | grep -E '^LJ (skew|PASS|FAIL)' | tr '\n' ' '; echo; done
echo "-- continuous stream (PER=1): skew 0..8 (capacity limit of the FIFO)"
for s in 0 1 2 3 4 5 8; do $B +DSKEW=$s +DPER=1 +DMODE=0 | grep -E '^LJ (skew|PASS|FAIL)' | tr '\n' ' '; echo; done
echo "-- mutants (skew 2, PER 3)"
for m in 1 2; do $B +DSKEW=2 +DPER=3 +DMODE=$m | grep -E '^LJ (skew|DET|UNDET)' | tr '\n' ' '; echo; done
echo "-- mutant 3 overflow (PER 1, skew 8)"; $B +DSKEW=8 +DPER=1 +DMODE=3 | grep -E '^LJ (skew|DET|UNDET)' | tr '\n' ' '; echo
