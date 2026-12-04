#!/bin/bash
# KV-CAL2-I: KV-BOOT's gates (results/rtl/kv_img_mu833_1203_vreq/build.sh + gapnot.sh) on the successor image, plus the
# cross-die link check (token gate step D) and the KV-CAL-B equality / link / unit verdicts.  Run after build_img.sh.
set -eu
S2=/srv/opentallas-scratch2/claude; w=/srv/opentallas-scratch2/claude/KV-BOOT-R5F; W=$S2/KV-PERIOD/B; R=/srv/opentallas-scratch2/claude/KV-BOOT-R5F/root
export PYTHONDONTWRITEBYTECODE=1 PATH=$HOME/.local/opentallas-tools/bin:$PATH
export OT_KV_CORE_SPLITS=$S2/kv-int-r4/c2/gate_lockup_1130/kv_c3_pub_current_1201/physical/die_plan/qwen_kvsys/plan_of_record/asbuilt_a5t9_g6_static_io_pc_pv_1126_ace5b3.json
cd $R
H=$W/results/rtl/kv_img_mu833_1025; G=$w/gate; rm -rf $G; mkdir -p $G
sed 's#git show "$NC32:rtl/qwen_sys/static_kv_die_20261017/qkd_kv_ctl_nc32_face.sv" > "$G/src/nc32_face.sv"#cp '"$w"'/nc32_face.sv "$G/src/nc32_face.sv"#' $H/token_gate.sh > $w/token_gate_local.sh
grep -q "cp $w/nc32_face.sv" $w/token_gate_local.sh
sed -i 's#^H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); cd "$R"#H='"$H"'; R='"$R"'; cd "$R"#' $w/token_gate_local.sh
bad=0
bash $w/token_gate_local.sh $IMG $G > $w/token_gate.log 2>&1 || bad=1
cat $w/token_gate.log
set -a; . $IMG/compile.env; set +a
rm -rf $w/mufrom $w/benchroot $w/bench; mkdir -p $w/mufrom
cp $G/cmp_su/target1.hex $G/cmp_su/target3.hex $w/mufrom/
cat > $w/wmu.py <<'PY'
import sys, pickle
sys.path.insert(0, '.'); sys.path.insert(0, 'tools/qwen_kv_die'); sys.path.insert(0, 'tools')
from tools.qwen_static_schedule import mu_calendar as MC
fs = pickle.load(open(sys.argv[1], 'rb')); MC.KV_PHASE.update(fs['PHASE']); MC.KV_ATT_END = fs['ATT_END']; MC.KV_LINK = fs['LINK']
assert MC.KV_LINK, 'this gate is for a link-calendar frame'
rd = lambda p: [int(x, 16) for x in open(p).read().split()]
su, own = rd(sys.argv[2] + '/target1.hex'), rd(sys.argv[2] + '/target3.hex')
rows = MC.kv_rows_from_image(su)
st, cal = MC.kv_frame_search(rows, fs['F'], filler_tokens=1)
gaps, _ = MC.kv_gap_table(cal); starts = MC.kv_frame_starts(cal); MC.check_kv_programme(rows, gaps, starts, cal['H'])
out = sys.argv[3]; H = cal['H']
img = rd(sys.argv[4] + '/target1.hex'); assert MC.kv_layer_image_mu(su, gaps) == img, 'bench image differs from the boot image'
st2 = {u: [s + k * H for k in range(2) for s in ss] for u, ss in starts.items()}
open(out + '/target1.hex', 'w').write(''.join(f'{w:016x}\n' for w in img))
open(out + '/target3.hex', 'w').write(open(sys.argv[4] + '/target3.hex').read())
open(out + '/bench_starts.txt', 'w').write(''.join(f'{s} {u} {i}\n' for s, u, i in sorted((s, u, i) for u, ss in st2.items() for i, s in enumerate(ss))))
ev = MC.kv_event_list(rows, gaps, st2)
open(out + '/bench_events.txt', 'w').write(''.join(f'{c} {u} {s} {m}\n' for c, u, s, m in ev))
g0 = [list(g) for g in gaps]; g0[0][5] = 7
open(out + '/mut_u0gap.hex', 'w').write(''.join(f'{w:016x}\n' for w in MC.kv_layer_image_mu(su, g0)))
gc = [list(g) for g in gaps]; b1 = st2[1][0] + gc[1][0]
c0 = [c for c, u, s, m in ev if u == 0 and c > b1][0]
gc[1][0] += c0 - b1
open(out + '/mut_collide.hex', 'w').write(''.join(f'{w:016x}\n' for w in MC.kv_layer_image_mu(su, gc)))
open(out + '/mut_sealwrong.hex', 'w').write(''.join(f'{w:016x}\n' for w in su))
print('bench inputs: event edges', len(ev), 'H', H, 'starts', starts, 'collide shift', c0 - b1)
PY
python3 $w/wmu.py $G/fs_in.pkl $G/cmp_su $w/mufrom $IMG/cmp_mu833
B=$w/benchroot; mkdir -p $B/results/rtl/mu_qwen_1018/kvboot $B/results/arch/qwen_kv_static_programme_1017/die $B/rtl/test
cp $w/mufrom/* $B/results/rtl/mu_qwen_1018/kvboot/; cp $IMG/cmp_mu833/target2.hex $B/results/arch/qwen_kv_static_programme_1017/die/
for e in $R/rtl/*; do [ "$(basename $e)" = test ] || ln -sfn $(readlink -f $e) $B/rtl/; done
for e in $(readlink -f $R/rtl)/test/*; do ln -sfn $e $B/rtl/test/; done
export VERILATOR=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator
d=$(readlink -f $R/rtl/test/mu_qwen_1018); rm -rf $w/benchscr; mkdir -p $w/benchscr/lists; cp $d/lists/tb_mu_kv_boot.f $w/benchscr/lists/
# sealed source files copy read-only: make the per-case copy writable (KV-BOOT gapnot.sh)
sed 's#^cd "$W"$#chmod -R u+w "$W"; cd "$W"#; s#^if \[ -n "$MF" \]; then#chmod -R u+w "$W"\nif [ -n "$MF" ]; then#' $d/run_mu_kv_boot.sh > $w/benchscr/run.sh
T=$w/benchscr/run.sh
bash $T $B $w/bench tb_mu_kv_boot || bad=1
for m in kb_sealwrong kb_u0gap kb_collide kb_gapnot; do
  if bash $T $B $w/bench $m; then echo "MUTANT $m NOT CAUGHT"; bad=1; else
    case $m in kb_sealwrong) want='lprg fault 04';; kb_u0gap) want='user 0 differs from MU 0';; kb_collide) want='lprg fault 10';; kb_gapnot) want='lprg fault 01';; esac
    if grep -q -E "$want" $w/bench/$m.log; then echo "MUTANT $m CAUGHT: $(grep -m1 -E "$want" $w/bench/$m.log)"; else echo "MUTANT $m failed for another reason"; bad=1; fi
  fi
done
# the RTL fed the image of record's GAP words against the successor's expected event list must also FAIL
cp -r $B $w/benchroot_old; cp $W/results/rtl/kv_img_mu833_1203_vreq/target1.hex $w/benchroot_old/results/rtl/mu_qwen_1018/kvboot/target1.hex
if bash $T $w/benchroot_old $w/bench_old tb_mu_kv_boot; then echo "OLD-IMAGE-AGAINST-NEW-EVENTS NOT CAUGHT"; bad=1; else echo "OLD-IMAGE-AGAINST-NEW-EVENTS CAUGHT: $(grep -m1 -E '^FAIL|^%Error' $w/bench_old/tb_mu_kv_boot.log)"; fi
cat > $w/qcq.py <<'PY'
import sys, json, pickle, shutil
from pathlib import Path
sys.path.insert(0, '.')
from tools.qwen_static_schedule import mu_qc_cal as Q, mu_calendar as MC, mu_opcal as O
w = Path(sys.argv[1]); L = w / 'gate/link'; I = w / 'qcin'; I.mkdir(exist_ok=True)
fs = pickle.load(open(w / 'gate/fs_in.pkl', 'rb'))
(I / 'kv_fs_inputs.json').write_text(json.dumps(fs) + '\n')
shutil.copyfile(L / 'pair_calendar.json', I / 'pair_calendar.json')
shutil.copyfile(w / 'mufrom/bench_starts.txt', I / 'kv_bench_starts.txt')
img = w / 'qcimg'; img.mkdir(exist_ok=True)
for n in ('target1.hex', 'target3.hex'): shutil.copyfile(w / 'img/cmp_mu833' / n, img / n)
shutil.copyfile(w / 'img/img_bnd/d2d_cal_image.svh', img / 'd2d_cal_image.svh')
shutil.copyfile(L / 'image/price.json', img / 'price.json')
d = Q.load(img, I)
cal = Q.build(d, link=True)
f, rec = Q.check(cal, d); lf, lr = Q.check_link(cal, d); uf = Q.check_unit_windows(cal, cal['inputs']['dv_l0_front'])
out = dict(frame_equality=dict(verdict='FAIL' if f else 'PASS', failures=f, **rec), link_calendar=dict(verdict='FAIL' if lf else 'PASS', failures=lf, **lr),
           unit_windows_as_played=dict(verdict='FAIL' if uf else 'PASS', failures=uf))
(w / 'equality.json').write_text(json.dumps(out, indent=1, default=str) + '\n')
print('QC_CAL', {k: v['verdict'] for k, v in out.items()}, 'gap words', rec.get('gap_words_equal'), 'stage begins', rec.get('kv_stage_begins'), 'layer commands', rec.get('layer_commands_checked'))
sys.exit(1 if f or lf or uf else 0)
PY
python3 $w/qcq.py $w || bad=1
python3 -m tools.qwen_static_schedule.mu_kv_link_check --image $w/gate/link/image --link $w/gate/link --json $w/link_check_new.json | tail -1 || bad=1
# the image of record's own frame, compute ROMs compiled now (qc_cal_mu833_1203_f5/dv predates the KV-CAL2-H leaf anchor)
rm -rf $w/olddv; python3 -c "import sys; sys.path.insert(0,'.'); from tools.qwen_static_schedule import mu_qc_cal as Q, mu_kv_link_check as C; d=Q.load('$W/results/rtl/kv_img_mu833_1203_vreq','$W/results/rtl/qc_cal_mu833_1203_f5/inputs'); C.emit_calendar(Q.build(d), '$w/olddv')"
if python3 -m tools.qwen_static_schedule.mu_kv_link_check --image $W/results/rtl/kv_img_mu833_1203_vreq --cal $w/olddv --pair $W/results/rtl/qc_cal_mu833_1203_f5/inputs/pair_calendar.json --starts $W/results/rtl/qc_cal_mu833_1203_f5/inputs/kv_bench_starts.txt --json $w/link_check_old.json > $w/link_check_old.log; then echo "OLD IMAGE NOT REFUSED"; bad=1; else cat $w/link_check_old.log; fi
[ $bad = 0 ] && echo KV-PERIOD-GATES-PASS || { echo KV-PERIOD-GATES-FAIL; exit 1; }
