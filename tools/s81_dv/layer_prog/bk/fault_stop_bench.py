"""Stimulus and check of run_fault_stop.sh: a rank tree of 3 dies (6,144 random scores a rank) on the real selector and transmitter,
with a position job on the root.  gen DIR writes tb.sv and the cases c0 (no fault), c_root / c_leaf (fault bit of one score beat at the root
/ at a child die, as dsdv_idx_rg3 sets it on a late memory word).  check DIR on|off judges the logs run_<case>.log."""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = ('c0', 'c_root', 'c_leaf')


def tb(out):
    t = (HERE / 'tb_idx_tree.sv').read_text()
    for a, b in ((".fault(f_sel[g]), .vm_fault(f_vm[g]), .tl_o(lo[g]), .tx_st(tst[g]));",
                  ".fault(f_sel[g]), .tl_o(lo[g]), .tpn_o(), .tps_o(), .tpn_i({V{1'b0}})); assign f_vm[g] = 1'b0; assign tst[g] = u_die.tx_st;"),
                 ('if (lo[i] != 0) $display("TX', "if (vo_n[i][0] && vo_n[i][20:13] == 8'hA5) $display(\"ID %0d %0d %h\", i, cyc, vo_n[i]);\n"
                  '            if (lo[i][0]) $display("TX'), ('ND = 6', 'ND = 3')):
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    (out / 'tb.sv').write_text('\n'.join(x for x in t.split('\n') if not any(f'PAR{i}=' in x for i in (3, 4, 5))))


def gen(out):
    os.environ['OT_BK_TX_FACE'] = '2'                                       # the transmitter of dsdv_bk_sel_vmtx
    sys.path.insert(0, str(HERE.parent))
    import numpy as np
    import lower_bk as L
    fx, q4 = out / 'fx', 6144
    (fx / 'ops').mkdir(parents=True, exist_ok=True)
    f = (np.random.default_rng(5).normal(size=4 * q4) * 3).astype(np.float32)
    s = (f.view(np.uint32) & 0xFFFF0000).view(np.float32)
    k = L.bf16_key(s)
    loc = np.concatenate([L.topk_lowest_index(k[r * q4:(r + 1) * q4], np.arange(r * q4, (r + 1) * q4), 512) for r in range(4)]).astype(np.int32)
    s.tofile(fx / 'ops/attn.idx.score.bin')
    loc.tofile(fx / 'ops/attn.idx.topk_local.bin')
    (fx / 'ops.json').write_text(json.dumps({'attn.idx.score': dict(dtype='float32', shape=[4 * q4]),
                                             'attn.idx.topk_local': dict(dtype='int32', shape=[loc.size])}))
    r = L.write_tree_bench(fx, out / 'plan', 3, layer='L14')
    assert r['closure'] and all(r['golden'])
    root = json.loads((out / 'plan/exp.json').read_text())['exp']['0']
    beats = [x.split() for x in (out / 'plan/stim.txt').read_text().splitlines()]
    e = min(int(c) for c, v in root['vo'].items() if int(v, 16) >> 1 & 7 == 5) - 120        # the position job, before the root's drain
    while any(b[:3] == [str(e), '0', 'n'] for b in beats):
        e += 1
    beats.append([str(e), '0', 'n', f'{L.ctl_beat(0x5C | 3 << 8 | 31 << 16 | 512 << 31 | 0x30 << 61 | 1 << 69):069x}'])
    for c, die in zip(CASES, (None, '0', '2')):
        b = [list(x) for x in beats]
        if die:
            hit = [x for x in b if x[1] == die and x[2] == 's' and int(x[3], 16) >> 6 & 1 and int(x[3], 16) >> 4 & 3 == 0]
            x = hit[len(hit) // 2]
            x[3] = f'{int(x[3], 16) | 1 << 8:069x}'
        b.sort(key=lambda x: (int(x[0]), x[1], x[2]))
        (out / c).mkdir(exist_ok=True)
        (out / c / 'stim.txt').write_text(''.join(' '.join(x) + '\n' for x in b))
        (out / c / 'args.txt').write_text((out / 'plan/args.txt').read_text())
    tb(out)


def load(f):
    d = dict(ids=0, marked={}, fault=set(), end=False, all=[])
    for x in f.read_text().splitlines():
        p = x.split()
        d['end'] |= x.startswith('TB_TREE done')
        if x.startswith('FAULT sel'):
            d['fault'].add(int(p[2]))
        if not p or p[0] not in ('VO', 'ID', 'TX'):
            continue
        d['all'].append(x)
        v = int(p[3], 16)
        d['ids'] += p[0] == 'ID'
        if p[0] == 'TX' and v >> 6 & 1:
            m = d['marked'].setdefault(int(p[1]), [0, 0])
            m[0] += v >> 8 & 1
            m[1] += 1
    return d


def check(out, on):
    r = {c: load(out / f'run_{c}.log') for c in CASES}
    n = r['c0']['ids']
    bad = [] if n >= 64 and all(x['end'] for x in r.values()) else ['no full run']
    if r['c0']['fault'] or any(m for m, _ in r['c0']['marked'].values()):
        bad.append('fault without a cause')
    for c, dies in (('c_root', {0}), ('c_leaf', {0, 2})):
        x = r[c]
        full = {d for d, (m, t) in x['marked'].items() if m == t}
        got = (x['ids'], x['fault'], full)
        want = (0, dies, dies - {0}) if on else (n, set(), set())           # off = the fault goes on unseen (as built)
        if got != want:
            bad.append(f'{c}: positions, faulty dies, marking dies {got}, expected {want}')
    print(f'FAULT_STOP {"on" if on else "off"} positions {[r[c]["ids"] for c in CASES]} {"PASS" if not bad else "FAIL " + "; ".join(bad)}')
    return bool(bad)


if __name__ == '__main__':
    cmd, d = sys.argv[1], Path(sys.argv[2])
    sys.exit(gen(d) if cmd == 'gen' else check(d, sys.argv[3] == 'on'))
