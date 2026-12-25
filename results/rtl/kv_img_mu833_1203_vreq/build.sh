#!/bin/bash
# KV-BOOT 12-03: boot image of record on the VREQ gate bind (plan 74bbdce1dc88), MU frame F=5, token gate + RTL boot bench
set -eu
S2=/srv/opentallas-scratch2/claude; w=$S2/KV-BOOT; src=$S2/kv-int-r4/c2/gate_lockup_1130/kv_c3_pub_current_1201
kb=$S2/KV-PHYS-R4/boot/kv_boot_v36.py; g=$S2/KV-PHYS-R4/vreq/gate2; R=$w/root; q=physical/die_plan/qwen_kvsys
grep -q '"verdict": *"READY"' $g/ROW-READY.json
if [ ! -d $R ]; then
  mkdir -p $R/$q
  for e in $src/*; do case $(basename $e) in physical|tools) ;; *) ln -sfn $e $R/ ;; esac; done
  for e in $src/physical/*; do [ "$(basename $e)" = die_plan ] || ln -sfn $e $R/physical/; done
  for e in $src/physical/die_plan/*; do [ "$(basename $e)" = qwen_kvsys ] || ln -sfn $e $R/physical/die_plan/; done
  for e in $src/$q/*; do [ "$(basename $e)" = boot_v36 ] || ln -sfn $e $R/$q/; done
  cp -r $src/$q/boot_v36 $R/$q/boot_v36; cp -r $src/tools $R/tools
  chmod -R u+w $R/$q/boot_v36 $R/tools; cp $kb $R/$q/boot_v36/
  rm -f $R/tools/qwen_static_schedule/mu_opcal.py $R/tools/qwen_static_schedule/mu_calendar.py
  cp $w/mu_opcal.py $w/mu_calendar.py $R/tools/qwen_static_schedule/
fi
export OT_KV_CORE_SPLITS=$src/$q/plan_of_record/asbuilt_a5t9_g6_static_io_pc_pv_1126_ace5b3.json OT_KV_MU_FRAME_F=5
export PYTHONDONTWRITEBYTECODE=1 PATH=$HOME/.local/opentallas-tools/bin:$PATH
cd $R
bash $q/boot_v36/run_mu833.sh $g/bind $w/img
echo BOOT-IMAGE-OK
# golden gate: recompile reproduces the bundle, independent static recheck, MU471 boot ABI + DIECFG AGES96 + lockstep RTL
H=$R/results/rtl/kv_img_mu833_1025; G=$w/gate; rm -rf $w/gatekit; mkdir -p $w/gatekit/results/rtl; 
sed 's#git show "$NC32:rtl/qwen_sys/static_kv_die_20261017/qkd_kv_ctl_nc32_face.sv" > "$G/src/nc32_face.sv"#cp '"$w"'/nc32_face.sv "$G/src/nc32_face.sv"#' $H/token_gate.sh > $w/token_gate_local.sh
grep -q "cp $w/nc32_face.sv" $w/token_gate_local.sh
sed -i 's#^H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); cd "$R"#H='"$H"'; R='"$R"'; cd "$R"#' $w/token_gate_local.sh
bash $w/token_gate_local.sh $w/img $G
# RTL boot bench on THIS image: MU layer programme plays the compiled GAP table; hand-made violations must FAIL
set -a; . $w/img/compile.env; set +a
rm -rf $w/mufrom $w/benchroot $w/bench; mkdir -p $w/mufrom
cp $G/cmp_su/target1.hex $G/cmp_su/target3.hex $w/mufrom/
cat > $w/wmu.py <<'PY'
import sys, pickle
sys.path.insert(0, '.'); sys.path.insert(0, 'tools/qwen_kv_die'); sys.path.insert(0, 'tools')
from tools.qwen_static_schedule import mu_calendar as MC
fs = pickle.load(open(sys.argv[1], 'rb')); MC.KV_PHASE.update(fs['PHASE']); MC.KV_ATT_END = fs['ATT_END']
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
open(out + '/bench_events.txt', 'w').write(''.join(f'{c} {u} {s} {m}\n' for c, u, s, m in MC.kv_event_list(rows, gaps, st2)))
g0 = [list(g) for g in gaps]; g0[0][5] = 7
open(out + '/mut_u0gap.hex', 'w').write(''.join(f'{w:016x}\n' for w in MC.kv_layer_image_mu(su, g0)))
gc = [list(g) for g in gaps]; b1 = st2[1][0] + gc[1][0]
c0 = [c for c, u, s, m in MC.kv_event_list(rows, gaps, st2) if u == 0 and c > b1][0]
gc[1][0] += c0 - b1
open(out + '/mut_collide.hex', 'w').write(''.join(f'{w:016x}\n' for w in MC.kv_layer_image_mu(su, gc)))
open(out + '/mut_sealwrong.hex', 'w').write(''.join(f'{w:016x}\n' for w in su))
PY
python3 $w/wmu.py $G/fs_in.pkl $G/cmp_su $w/mufrom $w/img/cmp_mu833
B=$w/benchroot; mkdir -p $B/results/rtl/mu_qwen_1018/kvboot $B/results/arch/qwen_kv_static_programme_1017/die $B/rtl/test
cp $w/mufrom/* $B/results/rtl/mu_qwen_1018/kvboot/; cp $w/img/cmp_mu833/target2.hex $B/results/arch/qwen_kv_static_programme_1017/die/
for e in $R/rtl/*; do [ "$(basename $e)" = test ] || ln -sfn $(readlink -f $e) $B/rtl/; done
for e in $(readlink -f $R/rtl)/test/*; do ln -sfn $e $B/rtl/test/; done
export VERILATOR=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator
T=$(readlink -f $R/rtl/test/mu_qwen_1018)/run_mu_kv_boot.sh
bad=0
bash $T $B $w/bench tb_mu_kv_boot || bad=1
for m in kb_sealwrong kb_u0gap kb_collide kb_gapnot; do
  if bash $T $B $w/bench $m; then echo "MUTANT $m NOT CAUGHT"; bad=1; else grep -h -E "^(FAIL)|fault|%Error|[Ff]atal" $w/bench/$m.log | head -2; fi
done
[ $bad = 0 ] && echo KV-BOOT-GOLDEN-PASS
