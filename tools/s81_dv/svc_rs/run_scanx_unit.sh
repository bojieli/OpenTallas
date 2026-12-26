#!/usr/bin/env bash
# Scanner of the selected rows alone (tb_dsdv_svc_scanx.sv), Verilator 5: run_scanx_unit.sh OUTDIR (new folder)
# Without a planted error every run must pass; each of the two planted errors (MUT 1, 2) must fail in at least one run.
set -euo pipefail
O=$(realpath -m "$1"); cd "$(dirname "$0")/../../.."; mkdir "$O"
D=rtl/dsrom_sys/s81_dv/svc_rs; M=ot_sram_1r1w_32x128_m1_r0c0
SRC=($D/dsdv_svc_scanx.sv $D/dsdv_svc_mem_sx.sv physical/asap7_memory_macros_v2/$M/$M.v $D/test/tb_dsdv_svc_scanx.sv); B=tb_dsdv_svc_scanx
VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
for v in "1 1 2 0" "2 2 3 0" "3 3 3 0" "0 0 0 0" "2 2 3 1" "2 2 3 2"; do read -r g f h m <<< "$v"
  "$VL" --binary --timing --top-module $B -Wno-fatal -Wno-lint -GNG="$g" -GNF="$f" -GNH="$h" -GMUT="$m" -Mdir "$O/x_$g$f$h$m" "${SRC[@]}" > "$O/build_$g$f$h$m.log" 2>&1 \
    || { tail -20 "$O/build_$g$f$h$m.log"; echo "BUILD FAILED"; exit 1; }
  for n in 1 2 15 16 17 80 250 512; do for slow in 0 1; do for gap in 0 1; do for all in 0 1; do for s in 1 2 3; do
    "$O/x_$g$f$h$m/V$B" +nsel=$n +slow=$slow +gap=$gap +all=$all +seed=$s
  done; done; done; done; done > "$O/$g$f$h$m.txt"
done
rc=0; W=8*2*2*2*3
for t in 1120 2230 3330 0000; do p=$(grep -c "^SCANX_UNIT PASS" "$O/$t.txt" || true); echo "stages ${t:0:3}: $p of $((W)) pass, later than as built by $(grep -o 'DELAY.*' "$O/$t.txt" | sort -k2n | sed -n '1p;$p' | cut -d' ' -f2 | paste -sd' ') edges"; [ "$p" = $((W)) ] || rc=1; done
for t in 2231 2232; do p=$(grep -c "^SCANX_UNIT FAIL" "$O/$t.txt" || true); echo "planted error ${t:3}: caught in $p runs"; [ "$p" -gt 0 ] || rc=1; done
exit $rc
