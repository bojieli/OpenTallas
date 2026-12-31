#!/bin/bash
# TOK-QK 10-25: KV boot image of record on a KV strict bind, all inputs repo-relative (closure-order rule 3).
#   run_mu833.sh BIND_DIR OUT_DIR      (run from anywhere; the repo root is derived from this file)
# Inputs: BIND_DIR/bus_groups.json(.gz) from tools/die_plan/bind.py (the bind names its own commit in its recipe);
#   as-built rtl6 GEN case = boot_v36/asbuilt_rtl6/ (committed copy of GEN die e33504a6f case_kv: relay_stages, static_model,
#   boot_ages, kv_flags.env minus the GEN-only OT_KV_FAIL_JSON dump path, health_successor, rst_regional);
#   native DIECFG contract = results/rtl/native_die_cfg_contract_1713/contract.json (NRST43/CAP1/AGES1, 96 words).
# Profile: common 833-ps clock (OT_KV_CONTROLLER_CORE=1, 625/625 phase ticks), MU1 471-word layer image, frame F (default 2,
#   frame of record per TOK-QK 20:04; override OT_KV_MU_FRAME_F=3), img44 link profile EMB_WIN 1627 / ROPE_OVL / HEAD_PREP 12.
set -eu
B=$(readlink -f "$1"); O=$(mkdir -p "$2" && readlink -f "$2")
H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../../.." && pwd); cd "$R"
# Preserve explicit selected-pair requests across the historical flags file.
# Unset keeps its original component recipe; these values do not qualify GEN.
task_head_prepare_edges=${OT_KV_HEAD_PREP_EDGES:-}
task_compute_record_txd=${OT_KV_COMPUTE_RECORD_TXD:-}
task_cal_ofs=${OT_KV_CAL_OFS:-}
# PAIR-FDI 12-05: the link PHY hop of the BOUND pair (PHY macro LAT 5 + every FDI station of either die; the compose3 QC
# bind has one glue station each way = 6).  One value reaches the pair image (its header says phy=N) and, through the
# image, the KV programme and the retirement contract.  Unset = 5 = the historical images, byte for byte.
task_link_phy=${OT_KV_LINK_PHY:-5}
# The selected source keeps its actual transport ABI; RoPE does not imply OVL.
task_rope_ovl=${OT_KV_ROPE_OVL:-0}
AS=$O/asbuilt_rtl6; mkdir -p "$AS"
cp "$H/asbuilt_rtl6/kv_flags.env" "$H/asbuilt_rtl6/SOURCE_COMMIT" "$AS/"
for f in "$H"/asbuilt_rtl6/*.json.gz; do zcat "$f" > "$AS/$(basename "${f%.gz}")"; done
BG=$B/bus_groups.json; [ -f "$BG" ] || { zcat "$B/bus_groups.json.gz" > "$O/bus_groups.json"; BG=$O/bus_groups.json; }
KST=${KST:-$(python3 "$H/kst.py" "$BG")}; echo "KST $KST"
# KV-LAG 12-06: the head kt station depth OT_KV_HEAD_KST of the compile follows the BOUND die: the ECTL HXK in its netlist is
# 13 + KST + R (R = the declared front-rank lag, OT_KV_RANK_DECLARED).  Before this the compile ran at KST 0 on a kst2 die
# (d_qk 3 instead of 5).  An explicit OT_KV_HEAD_KST is kept; a netlist with mixed HXK values is refused.
DIE_HXK=${OT_KV_DIE_HXK:-}
NL=$(ls "$B"/die_bound_native_mission_lc*.v 2>/dev/null | head -1 || true)
if [ -z "$DIE_HXK" ] && [ -n "$NL" ]; then
  DIE_HXK=$(grep -o '[.]HXK([0-9]*)' "$NL" | sort -u | sed 's/[^0-9]//g')
  [ "$(echo "$DIE_HXK" | wc -w)" = 1 ] || { echo "REFUSED: bound die ECTL HXK values: $DIE_HXK" >&2; exit 5; }
fi
if [ -z "${OT_KV_HEAD_KST:-}" ] && [ -n "$NL" ]; then
  HX=$(grep -o '[.]HXK([0-9]*)' "$NL" | sort -u | sed 's/[^0-9]//g' | tr '\n' ' ')
  set -- $HX
  if [ "$#" = 1 ]; then
    RL=0
    [ -z "${OT_KV_RANK_DECLARED:-}" ] || RL=$(python3 -I -c "import sys;sys.path.insert(0,'$R/tools/qwen_kv_die');import kv_rank_lag;print(kv_rank_lag.load(sys.argv[1])['R'])" "$OT_KV_RANK_DECLARED")
    case "$NL" in
      *_kst[0-9].v|*_kst[0-9].v.gz) KD=$(echo "$NL" | sed 's/.*_kst\([0-9]\)[.]v.*/\1/') ;;   # the netlist names its station depth
      *) KD=$(( $1 - 13 - RL )) ;;
    esac
    [ -z "${OT_KV_RANK_DECLARED:-}" ] || [ "$KD" = "$(( $1 - 13 - RL ))" ] || echo "WARN: ECTL HXK $1 != 13 + KST $KD + R $RL (hardened ECTLK / bound netlist not rebuilt for the declared rank)" >&2
    [ "$KD" -ge 0 ] && [ "$KD" -le 2 ] || { echo "REFUSED: bound die ECTL HXK $1 - 13 - R $RL = KST $KD outside 0..2" >&2; exit 5; }
    export OT_KV_HEAD_KST=$KD
    # the as-built score lag: whatever the bound netlist's ECTL tag depth carries beyond 13 + KST is the head front-rank lag R
    # (the compile adapts to the die; a declared table, when given, is only a cross-check of it)
    if [ -z "${OT_KV_RANK_DECLARED:-}" ] && [ -z "${OT_KV_RANK_EDGES:-}" ] && [ "$(( $1 - 13 - KD ))" -gt 0 ]; then
      export OT_KV_RANK_EDGES=$(( $1 - 13 - KD ))
    fi
  elif [ "$#" -gt 1 ]; then echo "REFUSED: bound die ECTL HXK values differ: $HX" >&2; exit 5; fi
fi
echo "HEAD_KST ${OT_KV_HEAD_KST:-0} (die netlist ${NL:-none})"
# TOK-KV-4 10-29: the HOST record relay of THIS bind (landed out + back) -> pair image TXD K[1] + WITNESS placements
HRT=${HRT:-$(python3 "$H/kst.py" --host-rt "$BG")}; echo "HRT $HRT"
# KV-FN-7 10-31: the embedding provider relay of THIS bind (kvs_emb row_tx across lanes) -> TXD K[2] + earlier K port-2 slots
EMBRT=${EMBRT:-$(python3 "$H/kst.py" --emb-rt "$BG")}; echo "EMBRT $EMBRT"
T=physical/die_plan/qwen_kvsys/boot_v36/kv_boot_v36.py
# DIE-KV-97 11-09: the bind's own ZB_ADD (param_regen.json of BIND_DIR, kv_ep_offset_regen.py) -> the compiler's Z model; a bind
# without it leaves OT_KV_ASTK_ZB_ADD as given (unset = 0 = the as-built Z)
if [ -z "${OT_KV_ASTK_ZB_ADD:-}" ] && [ -f "$B/param_regen.json" ]; then
  ZB=$(python3 -c "import json,sys; r=json.load(open(sys.argv[1])); print(max([int(c['bound']) for c in r.get('changed', []) if c['param'] == 'ZB_ADD'] or [0]))" "$B/param_regen.json")
  [ "$ZB" = 0 ] || export OT_KV_ASTK_ZB_ADD=$ZB
fi
echo "ZB_ADD ${OT_KV_ASTK_ZB_ADD:-0}"
set -a; . "$AS/kv_flags.env"; set +a
[ -z "$task_compute_record_txd" ] || export OT_KV_COMPUTE_RECORD_TXD=$task_compute_record_txd
[ -z "$task_cal_ofs" ] || export OT_KV_CAL_OFS=$task_cal_ofs
export OT_KV_ROPE_OVL=$task_rope_ovl OT_KV_LINK_PHY=$task_link_phy
export OT_KV_RETIRE_SUCCESSOR=$AS/health_successor.json OT_KV_RETIRE_LOGICAL=1 PYTHONDONTWRITEBYTECODE=1
PV_ARGS=(); [ -z "${OT_KV_PV_RESULT_CALENDAR:-}" ] || PV_ARGS=(--pv-result-calendar "$OT_KV_PV_RESULT_CALENDAR")
# DIE-KV-97 11-09: the KV PC core split (DIE-KV-66 RF-KV3, plan_of_record kv67_1104) names its INNER rows by the PCC/PCF halves;
# prep prices them on the as-built kvpc<->slg bus (repo-relative default, OT_KV_CORE_SPLITS overrides)
CS=${OT_KV_CORE_SPLITS:-physical/die_plan/qwen_kvsys/plan_of_record/kv67_1104/core_splits.json}
python3 $T prep "${PV_ARGS[@]}" --rs "$AS/relay_stages.json" --model "$AS/static_model.json" --groups "$BG" --bind-dir "$B" --core-splits "$CS" --out "$O/prep" > "$O/prep.log"
EMB=${OT_KV_EMB_WIN_REC:-1627}; HP=${task_head_prepare_edges:-${OT_KV_HEAD_PREP_EDGES:-12}}
CST=${CST:-2,2,2,3,2,2}   # selected compute seam; one profile for image AND native compile
# KV-PERIOD 12-03: ONE token period.  The frame compiler's T (report.json mu_frame.T) is the authority: the pair image
# (both D2D sequencers, the compute face T calendar END, the KV calendar ROM profile) is generated at exactly that T
# (OT_KV_TOKEN_PERIOD, period-align 1: the 833 ps common clock phases on 625 / 625, static.json beat_cycle 1).  Unset =
# learn it: compile once on the padded image, regenerate the image at the frame T, compile again; the build then
# REFUSES (exit 4) unless mu_frame.T == the image's D2D_TOKEN_PERIOD and H == F x T.
pair_image() {   # $1 = attention-service pad
  D2D_K_STAGES=$KST D2D_DIE_STAGES=$CST/$KST D2D_HOST_STAGES=$HRT D2D_EMB_STAGES=$EMBRT D2D_CAL_OFS=${OT_KV_CAL_OFS:-0} D2D_PHY_EDGES=$task_link_phy D2D_MU=1 D2D_EMB_WINDOW=$EMB D2D_ROPE=1 D2D_HEAD_PREPARE_EDGES=$HP \
    D2D_ATTN_SERVICE_PAD=$1 D2D_ATTN_TX_SHIFT=1 D2D_STATUS_DELAY=213 \
    D2D_TOKEN_PERIOD=${OT_KV_TOKEN_PERIOD:-} D2D_PERIOD_ALIGN=${OT_KV_TOKEN_PERIOD:+1} \
    bash tools/qwen_split/d2d_cal_image_production.sh "$O/img_bnd" > "$O/img.log" 2>&1
}
pair_image "${OT_KV_ATTN_SERVICE_PAD:-0}"
export OT_KV_EMB_WIN=$EMB OT_KV_ROPE=1 OT_KV_ROPE_OVL=$task_rope_ovl OT_KV_HEAD_PREP_EDGES=$HP OT_KV_CONTROLLER_CORE=1
# DIE-KV-18: the static RESULT slot follows the attention service need of these ages (worst context, one pad for every
# layer; kv_static_programme.service_slot_pad).  An explicit OT_KV_ATTN_SERVICE_PAD is kept as given; pad 0 = unchanged image.
if [ -z "${OT_KV_ATTN_SERVICE_PAD:-}" ]; then
  OT_KV_LINK_IMAGE=$O/img_bnd/d2d_cal_image.svh python3 $T service-pad --mu --ages "$O/prep/die_ages_bound_padded.json" \
    --rs "$O/prep/relay_stages_bound.json" > "$O/service_pad.json"
  OT_KV_ATTN_SERVICE_PAD=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['pad'])" "$O/service_pad.json")
  [ "$OT_KV_ATTN_SERVICE_PAD" = 0 ] || pair_image "$OT_KV_ATTN_SERVICE_PAD"
fi
export OT_KV_ATTN_SERVICE_PAD
# NO_CONTRACT=1: diagnostic compile without target10 DIECFG (layer/MU/static schedule only; never the image of record)
CONTRACT="--native-contract results/rtl/native_die_cfg_contract_1713/contract.json --capability 1"; [ "${NO_CONTRACT:-0}" = 1 ] && CONTRACT=
# the image must fit this die: lane stages from its bus_groups, D_QK from its HXK (netlist, or OT_KV_DIE_HXK when the bind has none)
if [ -n "$CONTRACT" ]; then
  [ -n "$DIE_HXK" ] || { echo "REFUSED: no HXK of the bound die (no netlist in $B); give OT_KV_DIE_HXK" >&2; exit 5; }
  CONTRACT="$CONTRACT --groups $BG --hxk $DIE_HXK"
fi
export OT_KV_MU_FRAME_F=${OT_KV_MU_FRAME_F:-2} OT_KV_LINK_IMAGE=$O/img_bnd/d2d_cal_image.svh
compile_image() {
  export -p | grep -E " (OT_KV_|PYTHONDONTWRITEBYTECODE)" > "$O/compile.env"   # token_gate.sh recompiles with exactly this env
  /usr/bin/time -f "elapsed %e s maxrss %M KB" python3 $T compile --ages "$O/prep/die_ages_bound_padded.json" \
    --rs "$O/prep/relay_stages_bound.json" --mu $CONTRACT --out "$O/cmp_mu833" > "$O/compile.log" 2>&1
}
period_check() {   # prints the frame T; exit 0 iff one period
  python3 - "$O/cmp_mu833/report.json" "$O/img_bnd/d2d_cal_image.svh" <<'PYCHK'
import json, re, sys
r = json.load(open(sys.argv[1])); f = r["mu_frame"]; img = open(sys.argv[2]).read()
d = int(re.search(r"D2D_TOKEN_PERIOD = (\d+)", img).group(1))
print(f["T"])
bad = []
if f["H"] != f["F"] * f["T"]: bad.append(f"H {f['H']} != F {f['F']} x T {f['T']}")
if d != f["T"]: bad.append(f"image D2D_TOKEN_PERIOD {d} != frame T {f['T']}")
if r["link"]["token_period"] != f["T"]: bad.append(f"KV programme link period {r['link']['token_period']} != frame T {f['T']}")
for b in bad: print("PERIOD-MISMATCH:", b, file=sys.stderr)
sys.exit(1 if bad else 0)
PYCHK
}
compile_image
if ! FT=$(period_check 2> "$O/period_first_pass.txt"); then
  [ -z "${OT_KV_TOKEN_PERIOD:-}" ] || { cat "$O/period_first_pass.txt" >&2; echo "REFUSED: OT_KV_TOKEN_PERIOD=$OT_KV_TOKEN_PERIOD is not the frame T $FT" >&2; exit 4; }
  export OT_KV_TOKEN_PERIOD=$FT; echo "frame T $FT: pair image regenerated at that period"
  pair_image "$OT_KV_ATTN_SERVICE_PAD"; compile_image
  period_check > /dev/null || { echo "REFUSED: no single token period (frame T moved with the image period)" >&2; exit 4; }
fi
echo "ONE-PERIOD T=$(period_check)"
( cd "$O/cmp_mu833" && sha256sum target*.hex boot_bundle.json ../img_bnd/d2d_cal_image.svh > "$O/targets.sha256" )
echo "RECIPE: commit $(git -C "$R" rev-parse --short=10 HEAD) BIND=$B KST=$KST HRT=$HRT EMBRT=$EMBRT F=$OT_KV_MU_FRAME_F SERVICE_PAD=$OT_KV_ATTN_SERVICE_PAD LINK_PHY=$task_link_phy CAL_OFS=${OT_KV_CAL_OFS:-0} bash physical/die_plan/qwen_kvsys/boot_v36/run_mu833.sh BIND OUT" > "$O/RECIPE"
tail -3 "$O/compile.log"
