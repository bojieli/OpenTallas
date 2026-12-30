#!/usr/bin/env bash
# S81U-SVC: build + run the dsdv_svc_sx exact bench (16 slices vs the golden engine lane tree).
# S81U-SVCX4: the split form (8 x dsdv_svc_sx_hrow half-row centre leaves + closed dsfd_dvrly_276 relay stations).
# Usage (repo root): tools/s81_dv/svc_rs/sx_bench.sh OUTDIR [base|mut1|mut2|mutorder|mutskew|selmut|fmask] [seed...]
set -euo pipefail
VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
O=$1; V=${2:-base}; shift 2 || true; SEEDS=${*:-1 2}
D=rtl/dsrom_sys/s81_dv/svc_rs
DEF=()
HEAD_DEF=()
[[ ${SX_SAMPLES:-600} == 64 ]] && HEAD_DEF+=(-DSX_SMALL)
[[ ${SVC_HEADS:-16} == 8 ]] && HEAD_DEF+=(-DOT_SVC_H8)
[[ -n ${SX_DBG:-} ]] && HEAD_DEF+=(-DSX_DBG)
# RTL-STAGES (12-06): extra relay stations per lane class (default 0 = the file as built).  Env XSO / XSI = scatter OUT / IN, XGO / XGI =
# gather OUT / IN.  A gather depth needs the matching link-extra role ROM (svc_rs_embed.py --link-extra XGO+XGI --rom-lx), generated
# into $O/rom and found first on the include path; variant xnolx keeps the base ROM (negative control: operands misalign, must FAIL).
XSO=${XSO:-0}; XSI=${XSI:-0}; XGO=${XGO:-0}; XGI=${XGI:-0}
XDEF=()
(( XSO + XSI + XGO + XGI > 0 )) && XDEF+=(-DOT_SVC_SX_XSO=$XSO -DOT_SVC_SX_XSI=$XSI -DOT_SVC_SX_XGO=$XGO -DOT_SVC_SX_XGI=$XGI -DSX_TAIL=$((200 + 80 * (XSO + XSI + XGO + XGI))))
XINC=()
XT=$(( XGO + XGI ))
if (( XT > 0 )) && [[ "$V" != xnolx ]]; then
  mkdir -p "$O/rom"
  python3 -I tools/s81_dv/svc_rs/svc_rs_embed.py --link-extra $XT --rom-lx --heads ${SVC_HEADS:-16} --out "$O/rom" > "$O/rom/embed.log" 2>&1 || { tail -5 "$O/rom/embed.log"; exit 1; }
  XDEF+=(-DOT_SVC_SX_LX -DSX_LX); XINC=(-I"$O/rom")
fi
case "$V" in
  base|xnolx) ;; mut1) DEF=(-DMUT=1);; mut2) DEF=(-DMUT=2);; mutorder) DEF=(-DDSDV_SX_MUT_ORDER);;
  mutskew) DEF=(-DSX_MUT_SKEW);; selmut) DEF=(-DOT_HROW_SEL_MUT);;   # S81-KITS-HROW: one replicated select copy wrong
  fmask) DEF=(-DSX_FMASK);; fmaskmut) DEF=(-DSX_FMASK -DSX_FMASK_MUT);;   # S81-P9-FACE: role-derived face-masked slices
  # RD-SVC-HI: row-pair sliced exchange (dsdv_svc_sx_sl) against golden + lockstep miter; the sl* mutants must FAIL
  sl) ;; slswap) DEF=(-DMUT_SL=1);; slnoskew) DEF=(-DMUT_SL=2);; slb2b) DEF=(-DTB_B2B);;
  slfmask) DEF=(-DSX_FMASK);;
  # SVC-RTL: the same with the per-half-row valid / tag ports (OT_SVC_LSX) on both arrays; sllsxskew / sllsxtag must FAIL
  sllsx) DEF=(-DOT_SVC_SX_SL_TRIAL -DOT_SVC_LSX=15);; sllsxskew) DEF=(-DOT_SVC_SX_SL_TRIAL -DOT_SVC_LSX=15 -DMUT_SL=3);; sllsxtag) DEF=(-DOT_SVC_SX_SL_TRIAL -DOT_SVC_LSX=15 -DMUT_SL=4);;
  *) echo "variant?" >&2; exit 2;;
esac
mkdir -p "$O/$V"
TB=tb_dsdv_svc_sx; SLF=()
[[ "$V" == sl* && "$V" != selmut ]] && { TB=tb_dsdv_svc_sx_sl; SLF=(rtl/hdc/v41x/ot_hdc_v41x_kreg.sv $D/dsdv_svc_sx_sl.sv); DEF+=(-DOT_SVC_SX_SL); }
"$VL" --binary --top-module $TB -Mdir "$O/$V/obj" -j "${JOBS:-16}" --output-split 20000 --output-split-cfuncs 2000 -fno-inline --unroll-count 16 --unroll-limit 131072 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD \
  -CFLAGS "${SX_CXX_OPT:--Os}" "${XINC[@]}" -I$D "${HEAD_DEF[@]}" "${XDEF[@]}" "${DEF[@]}" rtl/hdc/v41x/ot_hdc_v41x_attn_tile_s.sv rtl/hdc/v41x/ot_hdc_v41x_attn_tile.sv rtl/hdc/ot_hdc_fp32_f12.sv \
  rtl/hdc/ot_hdc_fastfp.sv rtl/hdc/ot_hdc_fp32_add_lat.sv rtl/hdc/ot_hdc_prefix.sv rtl/hdc/v41x/ot_dsrom_su_add6.sv \
  rtl/dsrom_sys/s81_glue/ot_s81_rly.sv rtl/dsrom_sys/s81_glue/dsfd_rly_masters_dv276.sv \
  $D/dsdv_svc_sx_hrow.sv $D/dsdv_svc_sx.sv "${SLF[@]}" $D/test/$TB.sv > "$O/$V/build.log" 2>&1 || { tail -30 "$O/$V/build.log"; exit 1; }
for s in $SEEDS; do "$O/$V/obj/V$TB" +seed=$s > "$O/$V/run_s$s.log" 2>&1 || true
  echo "$V seed $s: $(grep -E 'SX|MISMATCH' "$O/$V/run_s$s.log" | tr '\n' ' ')"
  grep -E '^(SX|MISMATCH)' "$O/$V/run_s$s.log" || true; done   # the verdict lines on stdout, at line start (closure-loop regexes)
