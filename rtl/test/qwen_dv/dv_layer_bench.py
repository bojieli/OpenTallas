#!/usr/bin/env python3
"""One or more WHOLE layers of the composed QC programme on the 12 slices (tb_qfd_dv2 N 12), one calendar, one memory state.

    dv_layer_bench.py --work DIR [--layers 2] [--seed N] [--mutant NAME]

Unlike the family benches, nothing is loaded between the stages: the row lands once, then every value a stage uses is what the
slices themselves left in their memories (the row lands as the embedding does, over the return chain).  All commands and all input dates come from dv_layer.compose (set DV_BOUND_TABLE and
DV2_BOUND_SLICES for the bound die).  The bench drives only the pins that the slices do not own: the column tiles' result words
(the genuine per-k running sums of W x), the all-reduce return and the attention words.  They are computed from the exact golden of
the values before them; every word the slices send out is compared with that golden, bit by bit and on its date.  As long as all
checks pass, driving the golden is the same as closing the loop.
Checks: r in every slice, q / k / v words, o x stream, all-reduce words out, both residual x streams, SiLU x stream, no fault.
Not here: column tiles, collective, native59 and the KV die as RTL, the real weights."""
import argparse
import os
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[2] / 'tools' / 'qwen_layerbench'))
import dv_lower_bench as LB         # noqa: E402
import dv_lower_mat_bench as MB     # noqa: E402
import dv_lower_vec_bench as VB     # noqa: E402
import dv_layer as L                # noqa: E402

B, B2, D, M, V, G, F = LB.B, LB.B2, LB.D, MB.M, VB.V, LB.G, LB.F
N, BLOCK = D.NSLICE, D.BLOCK
MUTANTS = ('gu_addr', 'ps2', 'ar_late', 'tile_late', 'ssq_drop', 'tile_word')


def split_words(vals):
    return [vals[i:i + 16] for i in range(0, len(vals), 16)]


def golden(x, W, C, isa, root, rng):
    """one layer: every value that crosses a pin, and the values the bench has to supply"""
    eps = lambda b: np.array([b], dtype=np.uint32).view(F)[0]
    mat = lambda n, v: G.mul(G.matvec(W[n]['w'], v, W[n]['split']), M.station_row_scales(n, W[n]['s']))
    g = dict(x=x)
    g['r1'] = G.rsqrt(G.add(G.mul(G.reduce_chunked(G.mul(x, x)), F(2.0 ** -root['k'])), eps(root['eps'])))
    g['qkv'] = mat('qkv', x)
    cos, sin, half = G.rope_tables(C['pos'], 128, V.ROPE_THETA)
    d2d = {}
    for b in range(6):
        qr = G.mul(g['qkv'][BLOCK * b:BLOCK * (b + 1)], g['r1'])
        if b == 5:
            out, key = G.to_fp8(qr), (2, 0)
        else:
            rs = G.rsqrt(G.add(G.mul(G.reduce_chunked(G.mul(qr, qr)), F(2.0 ** -isa['head_k'])), eps(isa['head_eps'])))
            out = G.rope(G.mul(G.mul(qr, rs), C['q_norm' if b < 4 else 'k_norm']), cos, sin, half)
            key = (0, 128 * b) if b < 4 else (1, 0)
            out = G.to_fp8(out) if b == 4 else out
        d2d.update({(key[0], key[1] + i): int(v) for i, v in enumerate(B.fbits(out))})
    g['d2d'] = d2d
    g['att'] = (rng.standard_normal(512) * 0.5).astype(F)
    g['o'] = mat('o', g['att'])
    g['t1'] = G.add(g['o'], (rng.standard_normal(4096) * np.std(g['o'])).astype(F))       # die 0 + the other seven dies
    g['x1'], g['r2'] = VB.golden_res(x, g['t1'], C['ps1'], root)
    g['gu'] = mat('gu', g['x1'])
    a = G.mul(g['gu'], g['r2']).reshape(N, 2 * BLOCK)
    g['act'] = np.concatenate([G.mul(G.silu(a[s, :BLOCK]), a[s, BLOCK:]) for s in range(N)])
    g['down'] = mat('down', g['act'])
    g['t2'] = G.add(g['down'], (rng.standard_normal(4096) * np.std(g['down'])).astype(F))
    g['x2'], g['r3'] = VB.golden_res(g['x1'], g['t2'], C['ps2'], root)
    return g


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--work', type=Path, required=True)
    ap.add_argument('--layers', type=int, default=2)
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--mutant', choices=MUTANTS)
    a = ap.parse_args()
    a.work.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(a.seed)
    keep = {}
    rec = L.compose(1, keep=keep)
    period, own = rec['composition']['chained_period'], D.ownership()
    fam, mats = keep['fam'], keep['mat']
    ssq = D.lower()
    root, isa = ssq['root'], fam['qk']['isa']
    C = VB.consts_for(rng)
    W = {}
    for n, (rows, cols) in dict(qkv=(768, 4096), o=(4096, 512), gu=(3072, 4096), down=(4096, 1536)).items():
        sp = own[n]['split']
        assert sp * M.STN_KC[n] == cols, (n, sp, M.STN_KC[n])
        W[n] = dict(split=sp, w=rng.integers(-127, 128, size=(rows, cols)).astype(F),
                    s=G.to_bf16((rng.random(rows) * 2e-3 + 1e-4).astype(F)))
        if n in ('o', 'down'):
            C['ps1' if n == 'o' else 'ps2'] = G.to_bf16((C['ps1' if n == 'o' else 'ps2'] * F(1e-3)))
    x0 = (rng.standard_normal(4096) * np.repeat(F(10.0) ** rng.uniform(-1, 1, 32).astype(F), BLOCK)).astype(F)

    # ---- boot: ids, PROG of all families, CROM, BTAB, x of every slice, ROOT configuration
    settle = 600 if D.BOUND else 60
    prog = {s: {0: int(w, 16) if isinstance(w, str) else w for w in ssq['prog'][s][:1]} for s in range(N)}
    for lw in fam.values():
        for s in range(N):
            for i, w in enumerate(lw['prog'][s]):
                w = int(w, 16) if isinstance(w, str) else w
                if w:
                    prog[s][i] = w
    ev = LB.Events()
    lw0 = dict(ssq, prog_stream={s: [dict(eaddr=e, payload=f'{p:x}') for e, p in
                                     D.prog_words([prog[s].get(i, 0) for i in range(max(prog[s]) + 1)])] for s in range(N)})
    t = LB.load_prog_and_x(ev, lw0, np.zeros(4096, dtype=F), LB.T0) + settle      # the row itself comes as the embedding
    for dst, ea, pay in V.crom_table(own, V.crom_map(own), C):
        ev.at(t, LB.P_SWI, D.stream_table_word(1, dst, ea, pay))
        t += 2
    for s, words in M.btab_stream(M.btab_layout(own), {n: W[n]['s'] for n in W}).items():
        for w0, pay in words:
            ev.at(t, LB.P_SWI, D.stream_table_word(2, s, w0, pay))
            t += 2
    t += settle
    for c in ssq['commands']:
        if D.decode_cmd(int(c['cmd'], 16))['kind'] == 3:
            ev.cmd(t, int(c['cmd'], 16))
            t += 1
    # ---- the embedding row over the D2D return chain, then layer 0's x stream from the landed row
    ch = M.Chain(D.slice_map())
    em = M.lower_embed(100, ch)
    for e, (c, _) in ch.used.items():
        ev.cmd(t + e, c)
    for w in range(256):
        ev.at(t + em['word0'] + w, VB.P_DRET, (1 << 519) | (1 << 518) | B.word16(x0[16 * w:16 * w + 16]))
    t += em['word0'] + 256 + settle
    xs = [c for c in fam['resid']['commands'] if c['label'].startswith(('XS', 'STREAM'))]
    if V.PIDX.get('xse') is None:
        t0 = min(c['edge'] for c in xs)
        for c in xs:
            ev.cmd(t + c['edge'] - t0, int(c['cmd'], 16))
        t += max(c['edge'] for c in xs) - t0 + 300
    if os.environ.get('DV_OPT_DROP_NORM_SUM', '') == '1':
        # shorter programme: only layers >= 1 take r from the residual pass before them; layer 0 sends its own norm sum first
        cold = [c for c in ssq['commands'] if D.decode_cmd(int(c['cmd'], 16))['kind'] != 3]
        t0 = min(c['edge'] for c in cold)
        for c in cold:
            ev.cmd(t + settle + c['edge'] - t0, int(c['cmd'], 16))
        t += settle + max(c['edge'] for c in cold) - t0 + 1500
    base = t + settle

    # ---- the layers
    golds, want_x, want_dd, want_ar, x = [], {}, [], {}, x0
    for k in range(a.layers):
        g = golden(x, W, C, isa, root, rng)
        golds.append(g)
        off = base + k * period
        drop = a.mutant == 'ssq_drop' and k == a.layers - 1
        for e in rec['events']:
            c = int(e['cmd'], 16)
            if c >> 112 == 14 or (drop and e['label'].startswith('SSQ')):     # 14 = the die control's own segment base
                continue
            d = D.decode_cmd(c)
            if a.mutant == 'gu_addr' and e['label'].startswith('gu:') and d['sdst'] == V.DST_VM:
                c += (M.vm_regions(own)['GU']['base'] - d['dbase']) << 26
            if a.mutant == 'ps2' and e['label'].startswith('resid2:') and d['kind'] == 1 and d['pidx'] == V.PIDX['res2']:
                c += (V.PIDX['res1'] - V.PIDX['res2']) << 4
            ev.cmd(off + e['edge_w5'], c)
        for n, vin in dict(qkv=g['x'], o=g['att'], gu=g['x1'], down=g['act']).items():
            low = json.loads(json.dumps(mats[n]))
            late = int(a.mutant == 'tile_late' and n == 'gu')
            for d in low['deliveries']:
                d['far'] = [f + off + late for f in d['far']]
            sp = W[n]['split']
            wn = np.roll(W[n]['w'], 16, axis=0) if a.mutant == 'tile_word' and n == 'gu' else W[n]['w']     # data one 16-row word late, valid on time
            MB.drive(ev, low, dict(w=wn, x=vin, parts=B.l6_parts(wn, vin, sp)))
        for key, tv in (('resid1', g['t1']), ('resid2', g['t2'])):
            for w in fam['resid']['ar_return']:
                i = BLOCK * w['block'] + 16 * w['word']
                ev.at(off + keep['shifts'][key] + w['edge'] + int(a.mutant == 'ar_late'), LB.P_ARET, B.ar_word(tv[i:i + 16]))
        for w in fam['attn']['dd_return']:
            ev.at(off + keep['shifts']['attn'] + w['edge'], VB.P_DRET, VB.dr_word(w['beat'], g['att'][16 * w['beat']:16 * w['beat'] + 16]))
        for key, fm, val in (('attn', 'attn', g['att']), ('resid1', 'resid', g['x1']), ('silu', 'silu', g['act']), ('resid2', 'resid', g['x2'])):
            hb = VB.bf16_bits(val)
            for xw in fam[fm]['expected']['x']:
                want_x[off + keep['shifts'][key] + xw['edge_e5']] = (f'layer {k} {key}', xw['eaddr'],
                                                                     sum(int(h) << (16 * i) for i, h in enumerate(hb[xw['eaddr']:xw['eaddr'] + 64])))
        want_dd.append(([off + keep['shifts']['qk'] + w['edge_w5'] for w in fam['qk']['expected']['d2d']], g['d2d']))
        for n in ('o', 'down'):
            yb = B.fbits(g[n])
            for w in mats[n]['expected_ar']:
                want_ar[off + w['edge']] = (f'layer {k} {n}', w['row'], sum(int(yb[w['row'] + i]) << (32 * i) for i in range(16)))
        x = g['x2']
    end = base + a.layers * period + 3000
    log = LB.run(a.work, f'layer_{a.mutant or "m0"}_{a.seed}', ev, end)

    # ---- checks
    errs, ok, n = B2.status_ok2(log), 0, 0

    def check(name, bad, total):
        nonlocal ok, n
        n += 1
        ok += not bad
        if bad:
            errs.append(f'{name}: {len(bad)} of {total} wrong, first {bad[0]}')
    short = os.environ.get('DV_OPT_DROP_NORM_SUM', '') == '1'
    r_want = [B.u32(v) for k, g in enumerate(golds) for v in ((g['r1'],) if k == 0 or not short else ()) + (g['r2'], g['r3'])]
    carry = [(k, hex(B.u32(p['r3'])), hex(B.u32(q['r1']))) for k, (p, q) in enumerate(zip(golds, golds[1:])) if B.u32(p['r3']) != B.u32(q['r1'])]
    if short:
        check('r1 of a later layer = r3 of the layer before (reference)', carry, len(golds) - 1)
    r_from = 0 if short else base
    for s in range(N):
        got = [w & 0xFFFFFFFF for c, w in log.get(f'S{s}SU', []) if (w >> 44) & 7 == 2 and c >= r_from]
        check(f'r in slice {s}', [(i, hex(p), hex(q)) for i, (p, q) in enumerate(zip(got + [0] * 9, r_want)) if p != q] or
              ([('count', len(got))] if len(got) != len(r_want) else []), len(r_want))
    hb, first = VB.bf16_bits(x0), {}
    for c, w in VB.e5_words(log).items():
        if c < base:
            first[w[1]] = w[2]
    if V.PIDX.get('xse') is None:
        check('x stream of the embedding row', [ea for ea in range(0, 4096, 64) if first.get(ea) != sum(int(h) << (16 * i) for i, h in
                                                enumerate(hb[ea:ea + 64]))], 64)
    e5 = {c: w for c, w in VB.e5_words(log).items() if c >= base}
    for lab in dict.fromkeys(v[0] for v in want_x.values()):
        mine = {c: v for c, v in want_x.items() if v[0] == lab}
        check(f'x stream {lab}', [(c - base, v[1], 'missing' if c not in e5 else 'address' if e5[c][1] != v[1] else 'data')
                                  for c, v in mine.items() if c not in e5 or e5[c][1:] != v[1:]], len(mine))
    check('x stream words off the calendar', [(c - base, w[1]) for c, w in e5.items() if c not in want_x], len(e5))
    dd = [w for w in VB.dd_words(log) if w[0] >= base]
    for k, (edges, vals) in enumerate(want_dd):
        lo, hi = min(edges) - 200, max(edges) + 200
        mine = [w for w in dd if lo <= w[0] <= hi]
        got = {(kd, ad): v for _, kd, lst in mine for ad, v in lst}
        check(f'layer {k} q / k / v dates', [p for p in zip(sorted(edges), sorted(w[0] for w in mine)) if p[0] != p[1]] or
              ([len(mine)] if len(mine) != len(edges) else []), len(edges))
        check(f'layer {k} q / k / v values', [(q, hex(v), hex(got.get(q, 0))) for q, v in vals.items() if got.get(q) != v], len(vals))
    ar = {c: w for c, w in log.get('S0AR', []) if c >= base and not (w >> 513) & 1}
    for lab in dict.fromkeys(v[0] for v in want_ar.values()):
        mine = {c: v for c, v in want_ar.items() if v[0] == lab}
        check(f'all-reduce words {lab}', [(c - base, v[1], 'missing' if c not in ar else 'data') for c, v in mine.items()
                                          if c not in ar or ar[c] & ((1 << 512) - 1) != v[2]], len(mine))
    check('all-reduce words off the calendar', [c - base for c in ar if c not in want_ar], len(ar))
    verdict = 'PASS' if ok == n and not errs else 'FAIL'
    print(f'DV_LAYER {verdict} {ok}/{n} layers={a.layers} period={period} seed={a.seed} mutant={a.mutant or 0} bound={int(bool(D.BOUND))} cycles={end}')
    for e in errs[:24]:
        print('   ', e)
    return int(verdict != 'PASS')


if __name__ == '__main__':
    raise SystemExit(main())
