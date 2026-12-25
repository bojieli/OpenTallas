#!/bin/bash
# Predecode token service packet (hr_tx_predecode) vs the non-predecode packet, core-wrapper parameters.
# usage: hdr_predecode_lockstep_gate.sh ROOT OUT [CYCLES_PER_SEED [SEEDS]]
set -eu
ROOT=$(cd "${1:?root}" && pwd); mkdir -p "${2:?out}"; OUT=$(cd "$2" && pwd); N=${3:-2000000}; SEEDS=${4:-8}
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
M=$ROOT/rtl/qwen_sys/mu_qwen_20261018; F=qkd_host_ctrl_token_service_packet_collected_mu.sv
HERE=$ROOT/tools/qwen_host; [ -f "$HERE/gen_hdr_predecode_tb.py" ] || HERE=$(dirname "$(readlink -f "$0")")
TMPL=$ROOT/rtl/test/qwen_host/tb_qkd_hdr_predecode_lockstep.tmpl; [ -f "$TMPL" ] || TMPL=$HERE/tb_qkd_hdr_predecode_lockstep.tmpl
sha256sum "$M/hr_tx_predecode/$F" "$M/$F" "$TMPL"
build(){ # name  python-substitution (old new)
  W=$OUT/$1; rm -rf "$W"; mkdir -p "$W"; cp "$M/hr_tx_predecode/$F" "$W/A.sv"
  if [ $# = 3 ]; then python3 -c 'import sys;p,a,b=sys.argv[1:];s=open(p).read();assert s.count(a)==1,(a,s.count(a));open(p,"w").write(s.replace(a,b))' "$W/A.sv" "$2" "$3"; fi
  python3 "$HERE/gen_hdr_predecode_tb.py" "$W/A.sv" "$M/$F" "$TMPL" "$W/tb.sv" "$W/B_ref.sv" > "$W/gen.log"
  (cd "$W" && "$V" --binary --timing -O3 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-UNOPTFLAT -Wno-WIDTH \
    --top-module tb_qkd_hdr_predecode_lockstep ${G:-} -Mdir obj -j 4 -o sim tb.sv A.sv B_ref.sv > build.log 2>&1)
}
rc=0
build base; cat "$OUT/base/gen.log"
for s in $(seq 1 $SEEDS); do (cd "$OUT/base" && ./obj/sim +N=$N +verilator+seed+$s > seed$s.log 2>&1) & done; wait
for s in $(seq 1 $SEEDS); do echo "seed $s: $(grep -E '^(PASS|FAIL)' "$OUT/base/seed$s.log" | tail -1)"; grep -q '^PASS' "$OUT/base/seed$s.log" || rc=1; done
awk '/^COV/{for(i=2;i<=NF;i++){split($i,k,"=");if(!(k[1] in s))o[++n]=k[1];s[k[1]]+=k[2]}}END{printf "COVERAGE";for(i=1;i<=n;i++)printf " %s=%d",o[i],s[o[i]];print "";z=0;for(i=1;i<=n;i++)if(s[o[i]]==0){print "UNCOVERED " o[i];z=1}exit z}' "$OUT"/base/seed*.log || rc=1
# the lane-write coding parameter: both on, and A (0) against B (1)
for v in "1 1" "0 1"; do set -- $v; G="-GACLW=$1 -GBCLW=$2" build clw$1$2
  (cd "$OUT/clw$1$2" && ./obj/sim +N=$N +verilator+seed+1 > run.log 2>&1) || true
  r=$(grep -E '^(PASS|FAIL)' "$OUT/clw$1$2/run.log" | tail -1); echo "CONST_LANE_WRITES A=$1 B=$2: $r"; case "$r" in PASS*) ;; *) rc=1;; esac; done
mutant(){ build "$1" "$2" "$3"; (cd "$OUT/$1" && ./obj/sim +N=$N +verilator+seed+1 > run.log 2>&1) || true
  if grep -q '^FAIL' "$OUT/$1/run.log"; then echo "mutant $1: FAILS (caught) $(grep -E '^(DIFF|FAIL)' "$OUT/$1/run.log" | cut -c1-90 | tr '\n' ' ')"; else echo "mutant $1: NOT CAUGHT"; return 1; fi; }
mutant hdr_flag   'hflags[6]=x[511:170]==0;' 'hflags[6]=x[511:171]==0;' || rc=1
mutant tok_range  "x[83:66]<18'd151936;" "x[83:66]<=18'd151936;" || rc=1
mutant onehot_rp  "else if(take)oh<={oh[2:0],oh[3]};" "else if(take&&gi!=1)oh<={oh[2:0],oh[3]};" || rc=1
mutant seq_cmp    "assign seq_eq[gs]=rs==seq_rx[gs*16+:16]+16'd1;" "assign seq_eq[gs]=rs[7:0]==seq_rx[gs*16+:8]+8'd1;" || rc=1
[ $rc = 0 ] && echo "GATE PASS hdr_predecode_lockstep" || echo "GATE FAIL hdr_predecode_lockstep"
exit $rc
