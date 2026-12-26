#!/usr/bin/env bash
# SVC-RTL 12-25: the timing options of the attention share (OT_SVC_LANDX, OT_SVC_WQ_NE, OT_SVC_ATT_RDPIPE, OT_SVC_PVQ_HEAD, OT_SVC_RNX) in lock-step against the same
# define set without them, on the legal programme of tb_svc_att_land_prog with the REAL engine.  f = $GDEFS + $BASE, m = f + $OPTS (must equal
# f in every cycle), ml = m + $MUT1 and mq = m + $MUT2 (each must differ).  Run from the repo root: run_att_timing_opts.sh OUTDIR
# Env: GDEFS (design-wide -D list), BASE / OPTS / MUT1 / MUT2 (per copy), SEEDS, ARGS (plusargs), ROWX, DROP (one define of OPTS that
# ml / mq leave out, for controls that redefine it, e.g. OT_SVC_RNX=2), ENGLIB (below), J (compile jobs).
# Fetch FIFO full (OT_SVC_ATT_RDPIPE, full_stalls > 0): ARGS="+nsel=80 +ownm=2 +pc1=1 +lat=200 +xwait=1500 +gogap=1500".
# With OT_SVC_DIEPOS in BASE add +diepos=1 (the CFG frame then carries the die position; without it fault 25 is right).
set -euo pipefail
TB=${TB:-tb_svc_att_land_prog}      # bench; tb_svc_att_scanx (OT_SVC_SCANX): one memory model per copy, requests compared as sequences
O=$(realpath -m "$1"); SEEDS=${SEEDS:-"1 2"}; ARGS=${ARGS:-}; ROWX=${ROWX:-1}; GDEFS=${GDEFS:-}; DROP=${DROP:-none}
BASE=${BASE:-OT_SVC_ATT_MEM_MACRO OT_SVC_ATT_LAND_SRAM}; OPTS=${OPTS:?}; MUT1=${MUT1:?}; MUT2=${MUT2:?}
VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
source tools/s81_dv/svc_rs/rs_files.sh
mkdir -p "$O/src"
A=$D/dsdv_svc_att.sv; E=rtl/dsrom_sys/s81_svc/ot_s81_svc_attn_s.sv
python3 -I - "$O/src" "$A" "$E" "$DROP" "$BASE" "$OPTS" "$MUT1" "$MUT2" <<'PY'
import re, sys
out, a, e, drop, base, opts, m1, m2 = sys.argv[1:]
A = open(a).read(); E = open(e).read()
i = E.index("module ot_s81_svc_attn_s "); j = E.index("endmodule", i) + 9
first = re.search(r"^module ", E, re.M).start()
opts = opts.split(); less = [d for d in opts if d != drop]
sets = {"f": base.split(), "m": base.split() + opts, "ml": base.split() + less + m1.split(), "mq": base.split() + less + m2.split()}
eng = []
for s, ds in sets.items():
    de = "".join("`define %s\n" % d.replace("=", " ", 1) for d in ds); un = "".join("`undef %s\n" % d.split("=")[0] for d in ds)
    t, n = re.subn(r"^module dsdv_svc_att #\(", "module dsdv_svc_att_%s #(" % s, A, flags=re.M); assert n == 1
    if any("OT_SVC_RNX" in d for d in ds):           # the reset stages sit in the engine: this copy gets its own
        t, n = re.subn(r"^(\s*)ot_s81_svc_attn_s$", r"\1ot_s81_svc_attn_s_%s" % s, t, flags=re.M); assert n == 1, n
        eng.append(de + E[:first] + E[i:j].replace("module ot_s81_svc_attn_s ", "module ot_s81_svc_attn_s_%s " % s, 1) + "\n" + un)
    open(f"{out}/dsdv_svc_att_{s}.sv", "w").write(de + t + "\n" + un)
open(f"{out}/engines.sv", "w").write("`timescale 1ns/1ps\n" + "\n".join(eng))
print("sets", sets, "engine copies", len(eng))
PY
SRC=(); for f in "${RS_SRC[@]}"; do [ "$f" = "$A" ] || [ "$f" = "$D/dsdv_svc_rs.sv" ] || SRC+=("$f"); done
SRC+=(rtl/dsrom_sys/s81_dv/ot_s81_svc_merge_h4.sv rtl/hdc/v41x/ot_s81c_attn_hcore.sv rtl/hdc/v41x/ot_s81c_attn_hcore_h8.sv rtl/hdc/v41x/ot_s81c_attn_h8_rt2.sv)
case " ${SRC[*]} " in *" $E "*) ;; *) SRC+=("$E");; esac
# The engine is compiled once as a library and linked into every copy that uses it.  A plain --hierarchical build does not do it: Verilator
# builds the library, but its second pass flattens the engine into all four copies again (28 GB, hours).  So: (1) a hierarchical pre-pass only
# writes the library's make rules (with the parameters of the instance), (2) make builds the libraries, (3) the bench is built against them.
# ENGLIB=DIR reuses the libraries of an earlier run with the same defines and engine text (ENGLIB/engine.sum guards it).
{ echo "\`verilator_config"; echo "hier_block -module \"ot_s81_svc_attn_s\""; grep -o "^module ot_s81_svc_attn_s_[a-z]*" "$O/src/engines.sv" | sed "s/module \(.*\)/hier_block -module \"\1\"/" || true; } > "$O/src/hier.vlt"
M=physical/asap7_memory_macros_v2; G=(); for d in $GDEFS; do G+=("-D$d"); done
ARG=(--top-module $TB -j ${J:-12} --output-split 20000 --output-split-cfuncs 2000 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN
  --unroll-count 16 --unroll-limit 131072 -MAKEFLAGS OPT_SLOW=-O0 -CFLAGS -O1 -I"$D" -DOT_SVC_ALLQ -DOT_SVC_H8 -DOT_SVC_H8_REUSE_RT2 -DOT_ATTN_HCORE
  -DOT_S81C_HCORE_CTLA -DOT_S81C_HCORE_RST_TIMED -DOT_SVC_MEM_COV -DOT_SVC_RNX_CHK "${G[@]}" -GROWX=$ROWX "${RS_DEF[@]}")
CP=("$O"/src/dsdv_svc_att_{f,m,ml,mq}.sv); REST=($D/dsdv_svc_mem_ar.sv $D/dsdv_svc_mem_la.sv $D/dsdv_svc_mem_lr.sv $D/dsdv_svc_mem_sx.sv $D/dsdv_svc_scanx.sv
  $M/ot_sram_1r1w_32x128_m1_r0c0/ot_sram_1r1w_32x128_m1_r0c0.v $M/ot_sram_1r1w_160x256_m1_r0c0/ot_sram_1r1w_160x256_m1_r0c0.v
  "${SRC[@]}" "$O/src/engines.sv" "${RS_LIB[@]}" $D/$TB.sv)
bad() { grep -E "%Error" "$1" | head -20; tail -10 "$1"; echo "BUILD FAILED"; exit 1; }
SUM=$( { printf '%s\n' ${GDEFS} | sort; "$VL" -E -P "${G[@]}" -DOT_SVC_ALLQ -DOT_SVC_H8 -DOT_SVC_H8_REUSE_RT2 -DOT_ATTN_HCORE "$E" 2>/dev/null | sed 's/^ *//; s/ *$//' | grep -v '^$'
  cat "$O/src/engines.sv"; } | sha256sum | cut -c1-16)
if [ -n "${ENGLIB:-}" ]; then
  LB=$(realpath "$ENGLIB"); [ "$(cat "$LB/engine.sum")" = "$SUM" ] || { echo "ENGLIB $LB is of another engine text or define set"; exit 1; }
else
  LB=$O/englib; mkdir -p "$LB"
  # MAKE=true: write the rules only; Verilator would otherwise run its second pass (the flattening one) right here
  MAKE=true "$VL" --cc --exe --main --timing --hierarchical -fno-inline -Mdir "$LB" "${ARG[@]}" "${CP[@]}" "$O/src/hier.vlt" "${REST[@]}" > "$O/pre.log" 2>&1 || bad "$O/pre.log"
  T=($(grep -oE "^Vot_s81_svc_attn_s[A-Za-z0-9_]*/libot_[A-Za-z0-9_]*\.a" "$LB/V${TB}_hier.mk" | sort -u)); [ ${#T[@]} -gt 0 ] || { echo "no engine library rule"; exit 1; }
  make -C "$LB" -f V${TB}_hier.mk OPT_SLOW=-O0 "${T[@]}" > "$O/lib.log" 2>&1 || bad "$O/lib.log"
  echo "$SUM" > "$LB/engine.sum"
fi
# instance -> library wrapper: the engine module name is the wrapper name without its last _suffix; the parameters are baked in
python3 -I - "$LB" "${CP[@]}" <<'PY'
import glob, os, re, sys
lib = {}
for w in glob.glob(sys.argv[1] + "/Vot_s81_svc_attn_s*/ot_s81_svc_attn_s*.sv"):
    n = os.path.basename(w)[:-3]; b = n.rsplit("_", 1)[0]; assert b not in lib, "two parameter sets of " + b
    lib[b] = n
for p in sys.argv[2:]:
    t = open(p).read(); s = re.search(r"dsdv_svc_att_(\w+)\.sv$", p).group(1)
    own = "ot_s81_svc_attn_s_" + s; b = own if own in lib else "ot_s81_svc_attn_s"
    t, k = re.subn(r"`ifdef OT_SVC_MERGE_H4\n +%s\n`else\n +ot_hdc_v41x_attn_s\n`endif\n +#\(\.H\(H\), .*?\) u_eng \(" % b, "    %s u_eng (" % lib[b], t, count=1, flags=re.S)
    assert k == 1, p
    open(p, "w").write(t)
print("engine libraries", lib)
PY
"$VL" --binary -Mdir "$O/obj" "${ARG[@]}" "${CP[@]}" "${REST[@]}" "$LB"/Vot_s81_svc_attn_s*/ot_s81_svc_attn_s*.sv "$LB"/Vot_s81_svc_attn_s*/libot_s81_svc_attn_s*.a > "$O/build.log" 2>&1 || bad "$O/build.log"
echo "BUILT $(date -u +%T)"
rc=0; pids=(); for s in $SEEDS; do "$O/obj/V$TB" +seed=$s $ARGS > "$O/run_s$s.log" 2>&1 & pids+=("$!"); done
for p in "${pids[@]}"; do wait "$p" || rc=1; done
for s in $SEEDS; do echo "== seed $s"
  grep -E "^LAND_|^FIRST_MISMATCH|^PASS|^FAIL|^CAUGHT|^MISSED|^TIMEOUT|^RDP_COV|^PVW_FREE|^PVH_COV|^RNX_CHK|^SCX_" "$O/run_s$s.log" | sed -E 's/tb_svc_att_[a-z_]*\.//' || true
  grep -q "^LAND_PROG_VERDICT PASS " "$O/run_s$s.log" || rc=1; done
echo "TIMING_OPTS rc $rc $(date -u +%T)"; exit "$rc"
