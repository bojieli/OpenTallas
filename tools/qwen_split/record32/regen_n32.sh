#!/bin/bash
# regen_n32.sh [OUT_DIR] [--install]      (FABLE-FIX-S81-GLUE 2026-11-19)
# The recorded generator command of rtl/qwen_split/qfd_sys_face_record_port_n32.sv (QC glue u_record):
#   readable source  rtl/qwen_split/qfd_sys_face_record_port_bal.sv   (depth-balanced, register-identical rewrite of
#                    qfd_sys_face_record_port + qkd_program_commit + qkd_context_records; 0 added cycles)
#   1 yosys synth -flatten -noabc -nofsm (MU_HEAD 1)           -> generic 2-input gates, the source's registers
#   2 depth_opt.py                                             -> arrival-aware AND/OR/XOR re-association (NAND / NOR levels)
#   3 bound_record_graph.py --load-cap 8 --retain-all-comb --transparent-inverters --shared-helpers
#       --port-shape n32_port_shape.json                       -> fanout-bounded netlist with the SAME 36 source copies and
#                                                                 54 reset leaves the parents already bind
#   4 prove_rewrite.py + yosys sat (twice)                     -> the readable rewrite, then the EMITTED graph, against the
#                                                                 original source: every register next state and every
#                                                                 output, arbitrary state and inputs
#   5 run_bench.sh (with --install)                            -> Verilator lockstep of the emitted file against the original
#                                                                 source + the 3 mutants
# --pre (S81-RTL-MAIN 12-25): the same flow on qfd_sys_face_record_port_balp.sv -> rtl/qwen_split/qfd_sys_face_record_port_n32p.sv: the record-only terms come
# in as rx_pre, registered by the parent on the edge of rx_record (qfd_sf_rx_pre.sv).  Proved against the SAME original source with rx_pre
# bound to that module; 0 added cycles.  Shape: n32_port_shape.json plus the rx_pre copies (n32p_port_shape.json).
# Without --install the netlist is only written to OUT_DIR (default bench/record32_regen).  Seconds on one core.
set -eu
cd "$(dirname "$0")/../../.."
OUT=bench/record32_regen; INSTALL=0; PRE=0
for a in "$@"; do case "$a" in --install) INSTALL=1;; --pre) PRE=1;; *) OUT=$a;; esac; done
Y=${YOSYS:-/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys}
T=tools/qwen_split/record32
mkdir -p "$OUT"
set -f; NAME=qfd_sys_face_record_port_n32; SHAPE=$T/n32_port_shape.json; TOP=qfd_sys_face_record_port_bal; DER=; HELP=
if [ "$PRE" = 1 ]; then
  NAME=qfd_sys_face_record_port_n32p; SHAPE=$T/n32p_port_shape.json; TOP=qfd_sys_face_record_port_balp
  DER="--derived rx_pre=qfd_sf_rx_pre.pre(rx:rx_record) --derived rx_img=qfd_sf_rx_img.img(rx:rx_record,epoch:program_epoch,digest:program_digest)"
  DER="$DER --next pn_sel?pn_epoch:program_epoch --next pn_sel?pn_digest:program_digest"; HELP="read_verilog -sv rtl/qwen_split/qfd_sf_rx_pre.sv;"
fi
"$Y" -V | tee "$OUT/tool.txt"
OLD="rtl/qwen_split/qfd_sys_face_record_port.sv rtl/qwen_sys/program_receiver_20261014/qkd_program_commit.sv rtl/qwen_sys/context_transport_20261014/qkd_context_records.sv"
NEW=rtl/qwen_split/$TOP.sv
"$Y" -Q -q -l "$OUT/old_synth.log" -p "read_verilog -sv $OLD; chparam -set MU_HEAD 1 qfd_sys_face_record_port; synth -top qfd_sys_face_record_port -flatten -noabc -nofsm; write_json $OUT/old.json"
"$Y" -Q -q -l "$OUT/new_synth.log" -p "read_verilog -sv $NEW; chparam -set MU_HEAD 1 $TOP; synth -top $TOP -flatten -noabc -nofsm; write_json $OUT/new.json"
python3 -I $T/depth_opt.py "$OUT/new.json" $TOP "$OUT/new_opt.json" --late=${OT_LATE:-execution_active:4} --report | tee "$OUT/depth_opt.log"
python3 -I $T/bound_record_graph.py "$OUT/new_opt.json" --top $TOP --name $NAME \
  --out "$OUT/body.sv" --helpers "$OUT/helpers.sv" --record "$OUT/record32_receipt.json" \
  --load-cap 8 --retain-all-comb --transparent-inverters --shared-helpers --port-shape $SHAPE > "$OUT/generate.log"
{ head -1 "$OUT/body.sv"
  echo "// Source rtl/qwen_split/$TOP.sv; regenerate and prove: bash tools/qwen_split/record32/regen_n32.sh$([ "$PRE" = 1 ] && echo " --pre") --install"
  tail -n +2 "$OUT/body.sv"; cat "$OUT/helpers.sv"; } > "$OUT/$NAME.sv"
prove() {   # NAME [--receipt FILE]
  local n=$1; shift
  python3 -I $T/prove_rewrite.py "$OUT/old.json" qfd_sys_face_record_port "$OUT/new.json" $TOP "$OUT/$n.sv" $DER "$@" | tee "$OUT/$n.build.log"
  "$Y" -Q -q -l "$OUT/$n.sat.log" -p "$HELP read_verilog $OUT/$n.sv; prep -flatten -top record32_rewrite; sat -verify -prove bad 0" >/dev/null 2>&1 || { tail -5 "$OUT/$n.sat.log"; echo "RECORD32_REGEN_FAIL $n"; exit 1; }
  grep -q 'SAT proof finished - no model found: SUCCESS!' "$OUT/$n.sat.log" || { echo "RECORD32_REGEN_FAIL $n"; exit 1; }
  echo "RECORD32_PROOF_PASS $n"
}
prove rewrite_source
prove rewrite_emitted --receipt "$OUT/record32_receipt.json"
python3 -I - "$OUT" <<'PY'
import json, sys, collections
o = sys.argv[1]
r = json.load(open(o + '/record32_receipt.json'))
print('RECORD32_SHAPE cells', r['final_cells'], 'copies', len(r['input_copies']), 'leaves', len(r['reset_leaves']),
      'max leaf', max(len(l['cells']) for l in r['reset_leaves']), 'by type', json.dumps(r['final_by_type'], sort_keys=True))
PY
if [ "$INSTALL" = 1 ]; then
  cp "$OUT/$NAME.sv" rtl/qwen_split/$NAME.sv
  if [ "$PRE" = 0 ]; then bash $T/run_bench.sh; fi     # the n32p form is benched inside the face (run_glue_stages.sh)
fi
echo RECORD32_REGEN_PASS
