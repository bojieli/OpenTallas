#!/bin/bash
# COSIM-LINK 12-05 linked pair co-sim cases (positives, one-sided rebinds, wrong periods, anchor controls). FLEET only (ot-run).
#   usage: run_link_cases.sh WT OUT CASE...
set -uo pipefail
WT=$1; O=$2; shift 2; mkdir -p "$O"; cd "$WT"
export PYTHONDONTWRITEBYTECODE=1 PATH=$HOME/.local/opentallas-tools/bin:$PATH
INC=rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh
N=results/rtl/kv_pair_cobind_d2_1205
P=results/rtl/kv_img_mu833_1203_onet
NVIA=$N/kv_profile/kv_dcal_r0_c0.viamap.hex
PVIA=physical/die_plan/qwen_kvsys/dcal_rom/profiles/cal_pair_onet_1203/kv_dcal_r0_c0.viamap.hex
NEV=$N/kvin/bench_events.txt.gz
PEV=results/rtl/kv_period_1203/cosim_after/kvin/bench_events.txt.gz
gen_kvper() { # period -> viamap of the branch KV profile with only PERIOD changed (control)
  python3 -I - "$N/kv_profile/kv_dcal.profile.json" "$O/ctl_kvrom_$1" "$1" <<'PY'
import json,sys,pathlib
p=json.load(open(sys.argv[1])); p['PERIOD']=int(sys.argv[3]); d=pathlib.Path(sys.argv[2]); d.mkdir(parents=True,exist_ok=True); (d/'p.json').write_text(json.dumps(p))
PY
  python3 tools/mem_compiler/kv_dcal_profile.py "$O/ctl_kvrom_$1/p.json" --out "$O/ctl_kvrom_$1" > "$O/ctl_kvrom_$1/gen.log" 2>&1 || { tail -5 "$O/ctl_kvrom_$1/gen.log"; return 1; }
  cp "$O/ctl_kvrom_$1/kv_dcal.profile.json" "$O/ctl_kvrom_$1/kv_dcal.profile.json.keep"; }
one() { # tag record cimg kvia events extra...
  local t=$1 rec=$2 inc=$3 via=$4 ev=$5; shift 5
  JOBS=${JOBS:-8} bash rtl/test/mu_qwen_pair/run_rec.sh "$O/$t" "$rec" "$inc" "$via" "$ev" "$@" > "$O/$t.run.log" 2>&1
  echo "$t rc $?"; grep "REC VERDICT" "$O/$t.run.log" || tail -15 "$O/$t.run.log"; }
for c in "$@"; do
  case $c in
    pos_new)        one $c $N $INC $NVIA $NEV & ;;
    pos_1203)       one $c $P $P/d2d_cal_image.svh $PVIA $PEV & ;;
    neg_oldkv)      one $c $N $INC $PVIA $PEV --kv-record $P & ;;
    neg_oldcompute) one $c $P $P/d2d_cal_image.svh $NVIA $NEV --kv-record $N & ;;
    ctl_cper)       one $c $N $INC $NVIA $NEV --ctl-compute-period 293376 & ;;
    ctl_kvper)      gen_kvper 293376 && one $c $N $INC $O/ctl_kvrom_293376/kv_dcal_r0_c0.viamap.hex $NEV & ;;
    ctl_bothper)    gen_kvper 293376 && one $c $N $INC $O/ctl_kvrom_293376/kv_dcal_r0_c0.viamap.hex $NEV --ctl-compute-period 293376 & ;;
    ctl_faceper)    one $c $N $INC $NVIA $NEV --ctl-face-period 293376 & ;;
    ctl_epb10)      one $c $N $INC $NVIA $NEV --epb 10 & ;;
    ctl_epb12)      one $c $N $INC $NVIA $NEV --epb 12 & ;;
    pos_new_short)  one $c $N $INC $NVIA $NEV --ncyc 40000 & ;;
    nl_1203)        one $c $P $P/d2d_cal_image.svh $PVIA $PEV --no-link & ;;
    fdi_ep10)       one $c $P $P/d2d_cal_image.svh $PVIA $PEV --qc-fdi 1 --epb 10 & ;;
    fdi_ep11)       one $c $P $P/d2d_cal_image.svh $PVIA $PEV --qc-fdi 1 & ;;
    fdi_ep12)       one $c $P $P/d2d_cal_image.svh $PVIA $PEV --qc-fdi 1 --epb 12 & ;;
    fdi_ep9)        one $c $P $P/d2d_cal_image.svh $PVIA $PEV --qc-fdi 1 --epb 9 & ;;
    ep13_1203)      one $c $P $P/d2d_cal_image.svh $PVIA $PEV --epb 13 & ;;
    *) echo "unknown case $c" ;;
  esac
  sleep 2
done
wait
echo CL-DONE
