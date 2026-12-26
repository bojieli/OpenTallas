#!/bin/bash
# xfin_dlv_bench.sh <outdir> <DLVS, 16 hex digits, slice 15 first> [mutant defines] [-- plusargs ...]  (cwd = repo root): option DLV of
# ot_s81dv_xfin against the DLV 1 architecture (tb_s81dv_xfin_dlv).  Groups of plusargs separated by "," are separate runs.
# Mutants, only in the option set (must FAIL): OT_S81DV_MUT_DLVD data only, OT_S81DV_MUT_DLVG go not delayed, OT_S81DV_MUT_DLVF fault window
# not moved, OT_S81DV_MUT_EOQ kk total not registered, OT_S81DV_MUT_EOQG result clear not delayed, OT_S81DV_MUT_ECQ pending not delayed,
# OT_S81DV_MUT_RSTQ_S a reset stage never released, OT_S81DV_MUT_RSTQ_M core 2 one reset stage short (both with OT_S81DV_RSTQ_N=6
# OT_S81DV_RSTQ_CHECK, which gives RSTQ_ORDER lines: FAIL = go/valid/fault at a core in reset, or the five cores not released in the same cycle),
# OT_S81DV_MUT_RLVG result clear does not follow the return stages; with OT_S81DV_XF_FLV<n>: OT_S81DV_MUT_FLVW fault window one cycle too short,
# OT_S81DV_MUT_FLV0 window not extended, OT_S81DV_MUT_FLVR window open out of reset (run with +rstat).  Each finish unit and the norm group are built once as a library under $XLIB (default <outdir>/libs) and linked: one flat model
# of the 32 finish units needs more than 20 GB.  REPLAY=np.out of an earlier full run leaves the norm group out.
set -u; O=$(realpath -m $1); DL=$2; shift 2; MUT=""; while [ $# -gt 0 ] && [ "$1" != -- ]; do MUT="$MUT $1"; shift; done; shift || true
XLIB=$(realpath -m ${XLIB:-$O/libs}); mkdir -p $O/run $XLIB; G0=results/rtl/hbm_norm_engine_view_20261006/gold; T=tb_s81dv_xfin_dlv; J=${J:-8}
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
python3 tools/s81_dv/xfin_eng_golden.py $O/run --seed ${SEED:-1} > $O/gold.log 2>&1 || { echo BENCH_SETUP_FAILED; tail -n 3 $O/gold.log; exit 4; }
cp $G0/x.mem $G0/w.mem $G0/cfg.mem $G0/ey.mem $O/run/ || exit 4
DEF=""; [ -n "${REPLAY:-}" ] && { cp $REPLAY $O/run/np.mem || exit 4; DEF="+define+XFIN_DLV_REPLAY"; }
F=rtl/dsrom_sys/s81_dv/ot_s81dv_norm.sv; SRC="$(tr '\n' ' ' < physical/hbm_norm_split_20261008/sources.f)"
MACV=physical/asap7_memory_macros_v2/ot_sram_1r1w_128x256_m1_r2c2/ot_sram_1r1w_128x256_m1_r2c2.v
sha=$(sha256sum $F | cut -c1-12)
lib(){  # name top files+options : one library, built once per source sha
  local n=$1 top=$2 d=$XLIB/$1.$sha; shift 2; exec 9> $d.lock; flock 9; [ -f $d/lib$n.a ] && [ -f $d.ok ] && { exec 9>&-; return 0; }   # one builder a library, lock free again before the runs
  $V --cc --lib-create $n --prefix V$n --top-module $top -O1 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Mdir $d "$@" --output-split 5000 \
    --output-split-cfuncs 500 > $d.log 2>&1 && make -C $d -f V$n.mk -j$J lib$n.a OPT_FAST=-O1 OPT_SLOW=-O0 OPT_GLOBAL=-O1 >> $d.log 2>&1 || {
    echo "BUILD_FAILED $n"; grep "%Error\|error:" $d.log | head -5; return 1; }; touch $d.ok; exec 9>&-; }
# set B also with OT_S81DV_EOQ / OT_S81DV_ECQ when given as defines (dates of e_* move by one for each); OT_S81DV_XF_RLV<n>: rb_* and e_* n later; OT_S81DV_XF_FLV<n>: fault n later;
# digit F = that slice stays the architecture, MIX=1 checks values only; CAL=<16 digits> = the values the checks assume; ARCHF=<file> = source of the reference
GE=""; case " $MUT " in *" OT_S81DV_EOQ "*) GE="$GE -GEQ=1";; esac; case " $MUT " in *" OT_S81DV_ECQ "*) GE="$GE -GCQ=1";; esac; r=$(echo "$MUT" | grep -oE "OT_S81DV_XF_RLV[1-8]" | tail -c 2); r2=$r; fl=$(echo "$MUT" | grep -oE "OT_S81DV_XF_FLV[1-8]" | tail -c 2); GE="$GE -GRV=${r:-0} -GFV=${fl:-0} -GMIX=${MIX:-0} -GCAL=64'h${CAL:-0}"
mt=$(echo $MUT | tr -d ' =' | sed 's/OT_S81DV_//g'); MD=""; for m in $MUT; do MD="$MD +define+$m"; done
W=""; LD=""; use(){ W="$W $XLIB/$1.$sha/$1.sv"; LD="$LD $XLIB/$1.$sha/lib$1.a"; }
[ -n "${REPLAY:-}" ] || { lib xf_grp ot_hbm_norm_grp -GG=64 -GD=5120 -GN=64 $SRC $MACV $F || exit 3; use xf_grp; }
lib xf_arch ot_s81dv_xfin -GSIW=8 -GDLV=1 $SRC ${ARCHF:-$F} || exit 3; use xf_arch; MAP="+define+MAP=1"
for v in 1 2 3 4 5 6 7 8; do case $DL in *$v*) lib xf_opt$v$mt ot_s81dv_xfin -GSIW=8 -GDLV=$v $MD $SRC $F || exit 3; use xf_opt$v$mt; MAP="$MAP +define+xf_opt$v=xf_opt$v$mt";; esac; done
sed 's/xf_opt\([1-8]\) u /`XFN\1 u /' rtl/dsrom_sys/s81_dv/test/$T.sv > $O/$T.sv; MAP=""; for v in 1 2 3 4 5 6 7 8; do MAP="$MAP +define+XFN$v=xf_opt$v$mt"; done
$V --binary --timing -O1 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD $DEF $MAP "-GDLVS=64'h$DL" $GE --top-module $T -Mdir $O/obj $W rtl/hdc/ot_hdc_delay.sv $O/$T.sv \
  --build-jobs $J -LDFLAGS "-Wl,--start-group$LD -Wl,--end-group" > $O/build.log 2>&1 || { echo BUILD_FAILED top; grep "%Error\|undefined" $O/build.log | head -5; exit 3; }
sha256sum $F rtl/dsrom_sys/s81_dv/test/$T.sv > $O/shas
rc=0; k=0; : > $O/runs.txt; IFS=, read -ra RUNS <<< "${*:-}"; [ ${#RUNS[@]} -gt 0 ] || RUNS=("")
for r in "${RUNS[@]}"; do while [ $(jobs -rp | wc -l) -ge ${P:-1} ]; do wait -n || true; done; echo "$r" > $O/run$k.arg; (cd $O/run && ../obj/V$T $r > ../run$k.log 2>&1) & k=$((k+1)); done; wait || true   # P runs at a time
for ((i = 0; i < k; i++)); do case " $MUT " in *" OT_S81DV_RSTQ_CHECK "*) e=$(grep -c ^RSTQ_EARLY $O/run$i.log); w=$(grep -c ^RSTQ_SKEW $O/run$i.log)
  l=$(grep -c ^RSTQ_RELEASED $O/run$i.log); v=PASS; [ $e = 0 ] && [ $w = 0 ] && [ $l -ge 1 ] || { v=FAIL; rc=1; }
  echo "RSTQ_ORDER [$(cat $O/run$i.arg)] $v commands before release $e, cycles with unequal core resets $w, releases $l" | tee -a $O/runs.txt;; esac
  grep -h "^DVXFINDLV\|^PASS\|^FAIL\|^ARCH" $O/run$i.log | tr '\n' ' ' | tee -a $O/runs.txt; echo | tee -a $O/runs.txt; grep -q ^PASS $O/run$i.log || rc=1; done
# ECQ delays the ENG data but not the go: B at go distance G + 1 must give exactly A's ENG events at distance G, dE later (all runs with +gapo, one line)
case " $MUT " in *" OT_S81DV_ECQ "*) [ "${MIX:-0}" != 0 ] || python3 - $O $k ${CAL:-$DL} $(($(echo "$GE" | grep -c -- -GEQ=1) + 1 + ${r2:-0})) <<'P' | tee -a $O/runs.txt; [ ${PIPESTATUS[0]} = 0 ] || rc=1;;
import re, sys
o, n, dl, x = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]); de = [0 if c in "fF" else int(c) - 1 + x for c in dl[::-1]]; runs = {}
for k in range(n):
    a = re.sub(r"\+gapo=\d+", "", open(f"{o}/run{k}.arg").read()).split(); g = re.search(r"gapo=(\d+)", open(f"{o}/run{k}.arg").read())
    ev = [set(), set()]
    for q, i, t, d in (l.split()[1:] for l in open(f"{o}/run{k}.log") if l.startswith("EP ")): ev[int(q)].add((int(i), int(t), d))
    if g: runs[tuple(a), int(g.group(1))] = ev
pairs = [(k, (k[0], k[1] + 1)) for k in runs if (k[0], k[1] + 1) in runs]
if pairs:
    bad = {b[1]: len({(i, t + de[i], d) for i, t, d in runs[a][0]} ^ runs[b][1]) for a, b in pairs}; bad = {g: v for g, v in bad.items() if v}
    seen = len({len(runs[a][0]) for a, _ in pairs}); ok = not bad and seen > 1
    print("ECQ_EXACT pairs", len(pairs), "different totals seen", seen, "events that differ at distance", bad, "PASS" if ok else "FAIL"); sys.exit(not ok)
P
esac; exit $rc
