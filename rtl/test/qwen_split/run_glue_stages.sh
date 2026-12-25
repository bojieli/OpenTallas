#!/bin/bash
# run_glue_stages.sh OUT [case ...]     (S81-RTL-MAIN 2026-12-25)   QC glue register-stage cure: build + bench (rtl/test/qwen_split/tb_glue_stages.svh)
#  1 repaired sources: arm D (mk_glue_repair --all, mk_glue_cal23, mk_glue_armd) -> OUT/armd, + mk_glue_stages -> OUT/stages
#  2 with every switch off the preprocessed text of OUT/stages == OUT/armd (tokens)
#  3 lockstep arm D / staged on the real traffic of tb_qfd_sys_face.sv: base, each switch alone, injections, reset in the token
#  4 red controls: a missing (or late) register on ONE side of every stage must fail
# Up to $JOBS (6) builds or runs side by side.
# case: all (default) | quick (base only) | red
set -eu
OUT=$(mkdir -p "$1" && readlink -f "$1"); shift; WHAT=${1:-all}
R=$(cd "$(dirname "$0")/../../.." && pwd); P=$R/physical/die_plan/qwen_compute/plan_of_record; G=$P/rtl_repair_glue
V=${VERILATOR:-/home/ubuntu/.local/opentallas-tools/verilator-5.050/bin/verilator}
SW="OT_QC_GS_REC OT_QC_GS_HEAD OT_QC_GS_GO OT_QC_GS_EMB OT_QC_GS_LINK OT_QC_GS_MUF"
mkdir -p "$OUT/armd" "$OUT/stages"
python3 -I $G/mk_glue_repair.py --all "$R" "$OUT/armd" >/dev/null; python3 -I $G/mk_glue_cal23.py "$R" "$OUT/armd" >/dev/null; python3 -I $G/mk_glue_armd.py "$OUT/armd" >/dev/null
cp $G/qfd_sys_face_record_port_n32.sv $P/rtl_counted/qfd_sys_face_lctx3_wrapped.sv "$OUT/armd/"
cp "$OUT"/armd/* "$OUT/stages/"; python3 -I $G/mk_glue_stages.py "$OUT/stages" >/dev/null
Q=$R/rtl/qwen_split; D=$R/rtl/qwen_sys/d2d_static_20261015
python3 -I - "$OUT" "$V" "$Q" <<'PY'
import os, re, subprocess, sys
out, v, q = sys.argv[1:]
def pp(f):
    r = subprocess.run([v, '-E', '-P', f], capture_output=True, text=True); assert r.returncode == 0, r.stderr[:300]
    return re.sub(r'\s*([^\w\s])\s*', r'\1', re.sub(r'\s+', ' ', r.stdout))
for f in sorted(os.listdir(out + '/armd')):
    assert pp(f'{out}/armd/{f}') == pp(f'{out}/stages/{f}'), 'default form of ' + f + ' differs from arm D'
print('GLUE_STAGES_DEFAULT_SAME', len(os.listdir(out + '/armd')), 'files')
# the old side under other names
names = ['qfd_sys_face_lctx3_wrapped', 'qfd_sys_face_lctx3_core', 'qfd_syscal_lctx3_rr2', 'ot_qwen_d2d_cal_sysface32_rr2']
s = ''.join(open(f'{out}/armd/{n}.sv').read() + '\n' for n in names)
mods = re.findall(r'^(?:\(\*.*?\*\) *)?module (\w+)', s, re.M)
extra = open(q + '/qfd_sf_rx_pre.sv').read()
for f in ('qfd_mu_ctx_rx_obs1', 'qfd_sys_face_mu_dhobs_obs1'):
    r = subprocess.run([v, '-E', '-P', f'{q}/mu/{f}.sv'], capture_output=True, text=True); assert r.returncode == 0; extra += r.stdout
mods += re.findall(r'^ *module (\w+)', extra, re.M); s += extra
s = re.sub(r'\b(' + '|'.join(mods) + r')\b', r'\1__old', s)
open(out + '/old_side.sv', 'w').write(s)
PY
# image, events and base sources of the face bench
D2D_MU=1 python3 -I - "$R" "$OUT" "${SK:-0}" <<'PY'
import subprocess, sys
SK = int(sys.argv.pop())
r, o = sys.argv[1:]; p = r + '/rtl/test/qwen_split/run_sys_face_bench.sh'; s = open(p).read(); assert s.count('\nrc=0\n') == 1
# the staged face carries the QC/KV pair's calendar (qfd_sysface_cseq_single): the traffic is compiled from the same image
a = 'DIMG=d2d_cal_image_mu.svh; DSEQ='; assert s.count(a) == 1; s = s.replace(a, 'DIMG=d2d_cal_image_qc_pair.svh; DSEQ=')
open(o + '/d2d_cal_image_mu.svh', 'w').write(open(r + '/rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh').read())
subprocess.run(['bash', '-c', s.split('\nrc=0\n')[0] + '\nprintf "%s\\n" "$F" > "$OUT/original_sources.txt"\n', p, o], check=True)
t = open(r + '/rtl/test/qwen_split/tb_qfd_sys_face.sv').read(); a = '    // ---------------- stimulus ----------------\n'; assert t.count(a) == 1
# the pair's own ROM image: first token SK cycles earlier after a strobe that comes SK cycles later (the pair sequencer starts CS_EP_SKEW early)
import json
e = json.load(open(o + '/events.json')); e['first_token'] -= SK; json.dump(e, open(o + '/events_pair.json', 'w'))
subprocess.run([sys.executable, '-I', r + '/tools/qwen_split/sys_face_image.py', '--events', o + '/events_pair.json', '--bench-program', '--d2d-image',
                r + '/rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh', '--out', o + '/img_pair'], check=True, stdout=open(o + '/img_pair.json', 'w'))
open(o + '/tb.sv', 'w').write(t.replace(a, '`include "tb_glue_stages.svh"\n' + a).replace('#450000;', '#900000;')
                                   .replace('        $finish;\n    end\n    reg pf_q', '        if (res2) wait (res2_done); $finish;\n    end\n    reg pf_q'))
PY
mapfile -t S < <(tr '[:space:]' '\n' < "$OUT/original_sources.txt" | sed '/^$/d;/tb_qfd_sys_face.sv/d')
COMMON="$Q/qfd_sysface_reset_same3.sv $Q/qfd_sysface_cfg_copy.sv $Q/qfd_sysface_cseq_single.sv $Q/qfd_sysface_select_local.sv $D/ot_qwen_d2d_cal_sysface32.sv
 $OUT/armd/ot_qwen_d2d_cal_sysface32_rr.sv $OUT/armd/qfd_syscal_lctx3_rr.sv $OUT/armd/ot_qc_dq_sel.sv $OUT/armd/ot_qc_ishdr.sv $OUT/armd/qfd_sys_face_record_port_n32.sv
 $Q/mu/qfd_mu_head_context_tx_lctx32.sv $Q/mu/qfd_mu_head_context_tx_lctx32_helpers.sv $Q/mu/qfd_status_obs_hold_chunk.sv $Q/mu/qfd_sys_face_mu_dhuser_obs1.sv"
NEW="$Q/qfd_sys_face_record_port_n32p.sv $Q/mu/qfd_mu_head_context_tx_lctx32p.sv"
build() { # name, defines, staged dir, extra dir for rx_pre / mu
  local n=$1 d=$2 s=$3 df=; for x in $d; do df="$df +define+$x"; done
  "$V" --binary --timing -j 4 -O3 -Wno-fatal -Wno-lint --top-module tb_qfd_sys_face -I"$OUT" -I"$R/rtl/test/qwen_split" -I"$D" -I"$Q" $df -GMUT=0 -GMU=1 -GMU_HEAD=1 +define+PAIR_SK=${SK:-0} -GIMG=\""$OUT/img"\" --Mdir "$OUT/obj_$n" \
    "${S[@]}" $COMMON $NEW "$OUT/old_side.sv" $s/qfd_sf_rx_pre.sv $s/qfd_mu_ctx_rx_obs1.sv $s/qfd_sys_face_mu_dhobs_obs1.sv \
    $s/ot_qwen_d2d_cal_sysface32_rr2.sv $s/qfd_syscal_lctx3_rr2.sv $s/qfd_sys_face_lctx3_core.sv $s/qfd_sys_face_lctx3_wrapped.sv "$OUT/tb.sv" > "$OUT/build_$n.log" 2>&1 \
    || { grep -E '%Error' "$OUT/build_$n.log" | head -12; echo "BUILD_FAIL $n"; exit 1; }; }
sim() { # name, tag, plusargs
  local n=$1 t=$2; shift 2; (cd "$OUT" && timeout 600 ./obj_$n/Vtb_qfd_sys_face "$@" > "run_$t.log" 2>&1) || true; }
cp $Q/qfd_sf_rx_pre.sv $Q/mu/qfd_mu_ctx_rx_obs1.sv $Q/mu/qfd_sys_face_mu_dhobs_obs1.sv "$OUT/stages/"
rm -f "$OUT"/bad_*; JOBS=${JOBS:-6}; par() { while [ "$(jobs -rp | wc -l)" -ge $JOBS ]; do wait -n || true; done; "$@" & }
rc=0; line() { grep -E '^PAIR n=' "$OUT/run_$1.log" | tail -1 | cut -c1-260; }
ok() { if grep -q '^PAIR_PASS' "$OUT/run_$1.log" && { [ "${2:-}" != traffic ] || grep -q '^SYS_FACE_PASS' "$OUT/run_$1.log"; }; then echo "GREEN $1: $(line $1)"; else echo "NOT_GREEN $1: $(line $1)"; grep -E 'PAIR_ERR|SYS_FACE|rror' "$OUT/run_$1.log" | head -4; : > "$OUT/bad_$1"; fi; }
so() { local n=$1 t=$2; shift 2; sim $n $t "$@"; ok $t; }
one() { build $1 OT_QC_GS_$1 "$OUT/stages"; sim $1 only_$1; ok only_$1 traffic; }
if [ "$WHAT" != red ]; then
  build all "$SW" "$OUT/stages"; sim all base; ok base traffic
  if [ "$WHAT" = all ]; then
    for i in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 17; do par so all inj$i +INJ=$i; done
    for l in 0 1 2 3 4 5 6 8; do par so all late$l +INJ=16 +LATE=$l; done; wait; grep -h PAIR_START_DIFF "$OUT"/run_late*.log || true
    # a fault 1 or 0 cycles before the second start: the token runs, its RESULT must carry the fault (result_fault and result_cause[0])
    for l in 0 1; do par so all res2_late$l +INJ=16 +LATE=$l +RES2; done; wait; grep -h PAIR_RESULT2 "$OUT"/run_res2_*.log || true
    for r in 40 333 2000; do par so all rst$r +RST=$r; done
    for x in REC HEAD GO EMB MUF; do par one $x; done; wait
  fi
fi
if [ "$WHAT" != quick ]; then
  red() { # name, file, sed expression, plusargs: one register missing or late on the staged side
    local n=$1 f=$2 e=$3; shift 3; rm -rf "$OUT/m_$n"; cp -r "$OUT/stages" "$OUT/m_$n"; sed -i "$e" "$OUT/m_$n/$f"; cmp -s "$OUT/m_$n/$f" "$OUT/stages/$f" && { echo "MUTANT_NOT_APPLIED $n"; : > "$OUT/bad_$n"; return; }
    build r_$n "$SW" "$OUT/m_$n"; sim r_$n red_$n "$@"; if grep -q '^PAIR_FAIL' "$OUT/run_red_$n.log"; then echo "RED $n: $(grep -m1 PAIR_ERR "$OUT/run_red_$n.log" | cut -c1-90)"; else echo "MUTANT_SURVIVED $n: $(line red_$n)"; : > "$OUT/bad_$n"; fi; }
  W=qfd_sys_face_lctx3_wrapped.sv C=qfd_sys_face_lctx3_core.sv
  par red rec_nostage $W 's/\.gs_pre(gs_pre_q)/.gs_pre({gs_pre_d[2],{3{gs_pre_d[1]}},gs_pre_d[0]})/'
  par red rec_late $W 's/u_gs_pre(.rx(rx_payload)/u_gs_pre(.rx(rx_payload__ot_q)/'
  par red img_nocommit $W 's/wire gs_img = .*/wire gs_img = gs_hold_q;/'
  par red img_nostage $W 's/\.d(gs_pn_sel)/.d(1'"'b0"')/'
  par red fsm_copy $C "s/\.d(prog_auth_slot & prog_rx_v & gs_pre\[1\])/.d(prog_auth_slot \& gs_pre[1])/" +INJ=3
  par red head_nostage $W 's/\.gs_desc_we(gs_desc_we_q)/.gs_desc_we({12{head_descriptor_v}} \& {{3{head_descriptor_tag[44:43]==3}},{3{head_descriptor_tag[44:43]==2}},{3{head_descriptor_tag[44:43]==1}},{3{head_descriptor_tag[44:43]==0}}})/'
  par red emb_late $W 's/gs_emb_q <= gs_pre_d\[4:3\]/gs_emb_q <= ~gs_pre_d[4:3]/'
  par red hdr_nostage ot_qwen_d2d_cal_sysface32_rr2.sv "s/\.V(9'h040)) u_ff(.ck(ck),.rst_n(rst_n\[0\]),.fire(.*fire),.port/.V(9'h040)) u_ff(.ck(ck),.rst_n(rst_n[0]),.fire(running),.port/"
  par red go_nostage $C "s/ecnt == 32'd2);/ecnt == 32'd1);/"
  par red go_fault $C 's/\.d(gs_fault_now), \.q(gs_ff\[0\])/.d(1'"'b0"'), .q(gs_ff[0])/' +INJ=16 +LATE=8
  par red end_nostage ot_qwen_d2d_cal_sysface32_rr2.sv "s/ot_qwen_evdec_ff #(.PORT(3'd1)/ot_qwen_evdec_ff #(.PORT(3'd5)/"
  par red emb_fault $C 's/if (gs_emb_bad) emb_fault <= .*/;/' +INJ=10
  par red muf_ctx qfd_mu_ctx_rx_obs1.sv 's/assign mu_fault = mu_flt_l\[1\]/assign mu_fault = mu_flt_l[0]/' +INJ=7
  par red res2_nofab $C 's/^/ /' +INJ=16 +LATE=1 +RES2 +NOFAB
  par red muf_dh qfd_sys_face_mu_dhobs_obs1.sv 's/assign mu_fault = mu_flt_l\[1\]/assign mu_fault = mu_flt_l[0]/'
  wait
fi
ls "$OUT"/bad_* >/dev/null 2>&1 && rc=1
[ $rc = 0 ] && echo GLUE_STAGES_PASS || echo GLUE_STAGES_FAIL; exit $rc
