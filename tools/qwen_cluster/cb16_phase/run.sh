#!/bin/bash
# CB16 leg phase on the live QC bind.  run.sh OUT build | run.sh OUT run NAME [plusargs...]
#   (from a checkout; BIND overrides the bind dir).  Use through ot-run.
set -eu
O=$1; MODE=$2; shift 2
H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd)
BIND=${BIND:-/srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002m_1201_ttclk_bind_1201182029}
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
if [ "$MODE" = build ]; then
  mkdir -p "$O"
  python3 "$H/prep.py" --bind "$BIND" --out "$O"
  P=${BIND%_bind_*}_postbind_1201174028
  # modules bind.f leaves out (it is a synthesis list): resolved once, listed relative to the source snapshot
  DEPS=$(sed "/^$/d; s#^#-v $P/#" "$H/deps.f")
  DEFS="-DOT_QFD_UP4_CK_ENTRIES -DOT_S8_CROM_ALIGN -DOT_QC_SRAM_MIF"   # the defines of B/asbuilt.ys
  $V --binary --timing -j ${J:-16} --output-split 20000 --output-split-cfuncs 5000 -Wno-fatal -Wno-lint -Wno-style \
     -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN --timescale 1ps/1ps -CFLAGS -O1 $DEFS +incdir+"$P/_postbind/out" +incdir+"$P/rtl/qwen_dv/s5/s8" +incdir+"$P/rtl/qwen_dv/s5" ${VFLAGS:-} \
     $(cat "$O/files.f") "$H/tile_stub.sv" "$H/ring_mon.sv" "$O/qc_cb16_carve.v" "$O/tb_cb16_phase.sv" \
     -y "$P/rtl/physical" -y "$P/rtl/hdc" -y "$P/rtl/lib" -y "$P/rtl/common" +libext+.sv+.v $DEPS \
     --top-module tb_cb16_phase -Mdir "$O/obj" -o sim
else
  NAME=$1; shift
  "$O/obj/sim" "$@" > "$O/$NAME.log" 2>&1
  tail -3 "$O/$NAME.log"
fi
