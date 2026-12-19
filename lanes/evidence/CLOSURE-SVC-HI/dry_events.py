#!/usr/bin/env python3
# CLOSURE-SVC-HI 12-19: dry seam-window events on plan 33aebeb712b4 with the PR #387 tools; writes plan_ops files into ev/
import json, sys, hashlib
sys.path.insert(0, '/tmp/claude-svchi/pr/tools/die_plan')
import cut_seam_reorder as C  # noqa: E402
raw = json.load(open('/tmp/claude-svchi/plan.json'))
EV = '/tmp/claude-svchi/ev/'


def ops_from(raw, new, note):
    ops = []
    for i, (p, q) in enumerate(zip(raw['ports'], new['ports'])):
        assert p['id'] == q['id']
        if p != q:
            d = {k for k in set(p) | set(q) if p.get(k) != q.get(k)}
            assert d == {'window_um'}, (p['id'], d)
            ops.append(dict(op='replace', path=f'/ports/{i}/window_um', old=p['window_um'], value=q['window_um'],
                            note=f"{p['id']} {p['src']['part']}.{p['src']['bus']} -> {p['dst']['part']}.{p['dst']['bus']} width {p['width']}"))
    rest_same = all(raw[k] == new[k] for k in raw if k != 'ports')
    return dict(schema='plan_ops.v1', note=note, ops=ops), rest_same


def emit(name, o, same):
    s = json.dumps(o, indent=1)
    open(EV + name, 'w').write(s)
    print(name, 'ops', len(o['ops']), 'rest of plan unchanged', same, 'sha256', hashlib.sha256(s.encode()).hexdigest()[:16])


A = 'svc_hi_dsdv_svc_rs__t5_att'; B = 'svc_hi_dsdv_svc_rs__t5'
pref = {"cut_window_pref": {"t5": [["1>0:u_rsv_13_Q_p_2", 2763.0]]}, "pairs": {"t5": [B, A]}}
try:
    new, rep = C.reorder(raw, pref)
    for m in rep['moves']:
        print({k: m[k] for k in ('port', 'key', 'old', 'new', 'want_die', 'displaced_um', 'probes_refused', 'density_pins_per_um')})
    print('dropped', rep['dropped_rows'], 'lanes', rep['lanes_repriced'])
    o, same = ops_from(raw, new, "PLAN EVENT DRY (CLOSURE-SVC-HI 12-19): svc_13 seam (rs__t5 | rs__t5_att): window o_u_rsv_13_Q_p_2 (1,203 bits) moved north off the offset hcore row; o_u_rsv_13_Y_p_2 (1,195 bits) has NO free place there (tool refusal: 209.82 um needed, 195 um free between the hcore row and the moved window) and stays (cut_seam_reorder.py PR #387, pairs t5=[rs__t5, rs__t5_att], along 2763 in the t5_att frame). Base 33aebeb712b4. FALLBACK to the composite row (top row +34.56); not to be combined with it in one kit.")
    emit('plan_ops_svchi_t5att_seam_north_DRY.json', o, same)
except C.Refuse as e:
    print('REFUSE t5att', e)
new2 = json.load(open('/tmp/claude-svchi/out_t4att.json'))
o, same = ops_from(raw, new2, "PLAN EVENT DRY (CLOSURE-SVC-HI 12-19): svc_9 seam (rs__t4_att | rs__t4): 7 movable windows re-packed to <= 3.0 pins/um over the full seam, order kept (seam_repack.py PR #387 --pair --auto --target 3.0 --ext 1400). Base 33aebeb712b4. Re-pins COUNTED rs__t4: needs a SWAP-ALLOWED row (COORD) before adoption. Caveat: i_attn_o0_p moves to y 1475-2005 (t4_att frame), 400-900 um north of its E-face window.")
emit('plan_ops_svchi_t4att_seam_repack3_DRY.json', o, same)
