#!/usr/bin/env python3
"""KV-COSIM-P: controls and verdict.json from the run directory of run_all.sh."""
import json, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import check_pair as C  # noqa: E402

W = Path(sys.argv[1])
j = lambda n: json.loads((W / n).read_text())
aln, f0, nu1, mut, inj, asb, mix = (j(n) for n in ('aln.json', 'aln.f0.json', 'nu1.chk.json', 'mut.chk.json', 'inj.chk.json', 'asb.chk.json', 'mix.chk.json'))
nofault = lambda r: not any(r['faults'].values())
U = lambda r, u: r['users'][str(u)]
# C1
c1 = U(aln, 0)['served'] == U(aln, 0)['compiled_attention_ops'] == 360 and U(f0, 0)['served'] == 180 and nofault(aln)
# C2: NU 1: no filler event on any compute-die command; every face event identical
face_lines = lambda t: [l for l in (W / f'{t}.log').read_text().split('\n') if len(l.split()) > 1 and
                        l.split()[1] in ('Q', 'KVW', 'VIS', 'CPL', 'H', 'CS', 'LGO', 'SCS', 'TGO', 'FILL', 'FF')]
same = face_lines('aln') == face_lines('nu1')
ev1 = C.parse(W / 'nu1.log')
filler1 = sum(1 for k in ('SEG', 'EMB', 'STA') for x in ev1[k] if x[1] != '0')
c2 = same and filler1 == 0 and U(nu1, 0)['served'] == 360 and U(nu1, 0)['native_attention_cmds'] == 360 and nofault(nu1)
# C3
bad = sorted(tuple(x) for x in U(mut, 0)['unserved_user0_ops'])
c3 = bad == sorted([(0, 5)] * 5 + [(0, 7)] * 5) and U(mut, 0)['served'] == 170
# C4
line = [l for l in (W / 'inj.pick').read_text().split('\n') if l.startswith('INJ_L')][0].split()
iu, istg = int(line[3]), int(line[5])
got = U(inj, iu)['served_filler_ops']
c4 = U(f0, iu)['served'] == 0 and U(inj, iu)['served'] == 1 and [list(x) for x in got] == [[0, istg]] and \
    sum(U(inj, u)['served'] for u in (1, 2, 3)) == 1
users = {str(u): {k: U(aln, u)[k] for k in ('kv_attention_ops', 'served', 'unserved', 'face_l_run', 'link_start', 'native_attention_cmds')} for u in range(4)}
fill = sum(users[str(u)]['served'] for u in (1, 2, 3))
fops = sum(users[str(u)]['kv_attention_ops'] for u in (1, 2, 3))
ctl = dict(C1='PASS' if c1 else 'FAIL', C2='PASS' if c2 else 'FAIL', C3='PASS' if c3 else 'FAIL', C4='PASS' if c4 else 'FAIL')
ok = all(v == 'PASS' for v in ctl.values())
verified = ok and fops > 0 and fill == fops
per = lambda r: dict(face_T=r['periods']['face_T']['deltas'], d2d_seq=r['periods']['d2d_seq']['deltas'],
                     kv_d2d_seq=r['periods']['kv_d2d_seq']['deltas'], kv_programme=r['periods']['kv_programme']['deltas'],
                     face_fault=r['faults']['face'], ctlm_cal_fault=r['faults']['ctlm_cal'], ctlm_op_fault=r['faults']['ctlm_op'],
                     kseq_fault=r['faults']['kseq'], user0_served=U(r, 0)['served'], user0_ops=U(r, 0)['kv_attention_ops'],
                     F0_abs=r['F0_abs'], c_first_token_minus_k_first=r['periods']['c_first_minus_k_first'],
                     kv_issue_minus_compiled_S_user0=U(r, 0)['kv_issue_minus_compiled_S'])
sha = subprocess.check_output(['git', '-C', str(ROOT), 'rev-parse', 'HEAD'], text=True).strip()
v = dict(schema='opentallas.qwen_kv.mu_pair_cosim.v1', source_sha=sha, image='results/rtl/kv_img_mu833_1203_f5link',
         frames_simulated=2, vehicle_main='aln (bench what-if: face T END and both D2D sequencer periods = frame T 293439)',
         users=users, controls=ctl,
         control_detail=dict(C1=dict(user0_served_frame0=U(f0, 0)['served'], two_frames=U(aln, 0)['served']),
                             C2=dict(face_events_identical=same, face_event_lines=len(face_lines('aln')), filler_events_nu1=filler1),
                             C3=dict(unserved_user0=bad, mutant_faults=mut['faults']),
                             C4=dict(user=iu, stage=istg, served_without_force=U(f0, iu)['served'], served_with_force=U(inj, iu)['served'], inj_faults=inj['faults'])),
         face_totals=aln['face_totals'],
         periods=dict(face_T=asb['periods']['face_T']['deltas'][0][0], d2d_seq=asb['periods']['d2d_seq']['deltas'][0][0],
                      kv_programme=asb['periods']['kv_programme']['deltas'][0][0],
                      frame_T=293439, bound_d2d_image_period=293376, runs=dict(asb=per(asb), mix=per(mix), aln=per(aln))),
         emb_local_starts=aln['emb_local_starts'], face_fill_begin_frame_edges=aln['face_fill_begin_frame_edges'],
         filler_path_verified=verified,
         multi_user_verdict='PASS' if verified else 'COMPILED-ONLY')
(W / 'verdict.json').write_text(json.dumps(v, indent=1) + '\n')
print(json.dumps(dict(users=users, controls=ctl, filler_path_verified=verified, verdict=v['multi_user_verdict'])))
