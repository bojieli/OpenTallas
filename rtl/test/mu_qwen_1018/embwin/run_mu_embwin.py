#!/usr/bin/env python3
"""KV-CAL-C 12-03: exactness gate of the opt-in embedding wait (mu_opcal emb_wait) on the smallest vehicle that holds the
mechanism (tb_mu_embwin.sv: the compute die's embedding word provider + one shared integer matrix unit).

    run_mu_embwin.py --inputs <candidate dir>/frame_inputs.json --work DIR [--verilator PATH]

The edges come from the compiled frame (compile_frame with the recorded starts and emb_wait on the KV image of record)
and from the recorded link-calendar arrivals: user A = a token start whose embedding wait contains another user's matrix
station command; user B = that user.  Runs (one binary):
  solo_a, solo_b   each user alone on its compiled edges (the non-overlapped reference)
  overlap          both, as compiled: A's and B's results must equal the solo runs bit for bit, A's row read back must
                   equal the source row, no fault                                                          -> PASS
  overlap_stream   B's long op during the arrival of A's row words (against solo_b_stream)               -> PASS
  mut_me_overlap   B's station edge 3 edges after A's, in A's issue loop (the unit drops it)              -> must FAIL
  mut_me_overlap_drain  B's station edge 20 edges after A's, inside A's busy edges (A's argmax is lost)   -> must FAIL
  mut_emb_overlap  B's embedding fill_begin while A's row is not yet consumed                              -> must FAIL
  mut_old_image    A's row read and matrix op at the as-built offsets (unit start + 8 / + 23, no wait)     -> must FAIL
"""
import argparse, json, random, struct, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / 'tools'))
from qwen_static_schedule import mu_calendar as M, mu_opcal as O      # noqa: E402

SRC = ['rtl/lib/ot_rst_relay.sv', 'rtl/qwen_split/qfd_embedding_word_provider.sv',
       'rtl/qwen_sys/static_embedding_20261014/qkd_embedding_static_preload_face.sv',
       'rtl/qwen_sys/static_embedding_20261014/qkd_embedding_static_core_store.sv',
       'physical/asap7_memory_macros/ot_sram_1r1w_64x512_m1_r2c2/ot_sram_1r1w_64x512_m1_r2c2.v',
       'rtl/hdc/ot_hdc_matvec.sv', 'rtl/hdc/ot_hdc_fpu.sv', 'rtl/hdc/ot_hdc_fp32_mul_pipe.sv', 'rtl/hdc/ot_hdc_fastfp.sv',
       'rtl/hdc/ot_hdc_delay.sv', 'rtl/hdc/ot_hdc_sfu.sv', 'rtl/proto/ot_fp32_add_rne_pipe.sv',
       'rtl/test/mu_qwen_1018/embwin/tb_mu_embwin.sv']
ME_REAL = 167                      # the model's real qkv matrix busy edges (mu_calendar.LAYER_WINDOWS)
K_STREAM = 12                      # K of B's long op (its duration is measured and must not exceed ME_REAL)


def frame(inp):
    d = json.loads(Path(inp).read_text())
    M.KV_PHASE.update(d['PHASE']); M.KV_ATT_END = d['ATT_END']
    img = [int(x, 16) for x in (ROOT / d['kv_image']).read_text().split()]
    su = img[:M.KV_LP_GAP0] + [img[-1]]
    rows = M.kv_rows_from_image(su)
    p = M.kv_frame_params(rows, d['emb_wait'])
    if d.get('op_latency'):                       # the pair link calendar's compute op windows (KV-CAL-B opt-in)
        p['op_latency'] = d['op_latency']
    cal = O.compile_frame(d['F'], p=p, starts=d['starts'], filler_tokens=d['filler_tokens'])
    gaps, _ = M.kv_gap_table(cal)
    M.check_kv_programme(rows, gaps, M.kv_frame_starts(cal), cal['H'])
    return d, cal


def pick(cal, W):
    """(A, t0, B, fire offset): another user's matrix station command inside A's wait, the one nearest A's row arrival"""
    H, pb = cal['H'], O.playback(cal)
    best = None
    for u, seq in cal['schedule'].items():
        for n, t0, b in seq:
            if M.EMB_ROW not in b['windows']:
                continue
            for t, v, w in pb['fires']:
                off = (t - t0) % H
                if v != u and w & 1 and (w >> 1) & 7 == 2 and off < W - 20:
                    key = (abs(off - (W - 80)), u, t0)
                    if best is None or key < best[0]:
                        best = (key, u, t0, v, off, n)
    if best is None:
        raise SystemExit('no other-user matrix station command inside any embedding wait in this frame')
    _, u, t0, v, off, n = best
    s_a = sorted((t - t0) % H for t, x, w in pb['fires'] if x == u and (t - t0) % H < W + 300)
    return u, t0, v, off, s_a


def fp(rng):
    return struct.unpack('<I', struct.pack('<f', rng.uniform(-4.0, 4.0)))[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--inputs', required=True); ap.add_argument('--work', required=True)
    ap.add_argument('--verilator', default='verilator'); ap.add_argument('--seed', type=int, default=1203)
    a = ap.parse_args()
    work = Path(a.work); work.mkdir(parents=True, exist_ok=True)
    d, cal = frame(a.inputs)
    W = d['emb_wait']['edges']
    ua, t0, ub, off_b, a_fires = pick(cal, W)
    t_read, t_goa = a_fires[0], a_fires[1]               # A's first L0 command (SU) and its qkv station command
    assert t_read == W + 8 and t_goa == W + 23, (t_read, t_goa)
    arr = d['row_arrivals']                              # compute-die provider face edges: header, 64 code, 8 RoPE
    assert len(arr) == 73 and max(arr) < t_read
    rng = random.Random(a.seed)
    row = [sum(fp(rng) << (32 * i) for i in range(16)) for _ in range(64)]
    row += [rng.getrandbits(16)] + [rng.getrandbits(512) for _ in range(8)]
    (work / 'row.hex').write_text(''.join(f'{x:0128x}\n' for x in row))
    (work / 'arr.hex').write_text(''.join(f'{x:x}\n' for x in arr))
    tok_a, tok_b, epoch = 0x1100 + 7 * ua, 0x2345, 0x00A5
    nout, k = 18, 2
    qkv_me = [a for a, _ in M.layer_block(cal['inputs'], l0=True)['windows']['me']][0]       # A's first real ME edge
    late = qkv_me - ME_REAL
    assert 0 < late < arr[0]
    base = dict(ncyc=t_goa + 900, do_a=1, do_b=1, fill=3, read=t_read, goa=t_goa, gob=off_b, tok_a=tok_a, epoch=epoch,
                fill2=0, tok_2=tok_b, nout_a=nout, nout_b=nout, k_a=k, k_b=k, send0=arr[0])
    runs = dict(solo_a=dict(base, do_b=0), solo_b=dict(base, do_a=0), overlap=base,
                mut_me_overlap=dict(base, gob=t_goa + 3), mut_me_overlap_drain=dict(base, gob=t_goa + 20), mut_emb_overlap=dict(base, fill2=W - 40),
                mut_old_image=dict(base, read=8, goa=23),
                # B at the latest start whose booked 167 real edges still end before A's booked qkv edges, with a long
                # op: B's matrix unit is busy on the very edges A's row words arrive and are written
                solo_b_stream=dict(base, do_a=0, gob=late, k_b=K_STREAM),
                overlap_stream=dict(base, gob=late, k_b=K_STREAM))
    exe = work / 'obj' / 'Vtb_mu_embwin'
    r = subprocess.run([a.verilator, '--binary', '--timing', '-O2', '-j', '4', '-Wno-fatal', '-Wno-lint', '-Wno-style',
                        '-Wno-TIMESCALEMOD', '-Wno-WIDTHCONCAT', '--x-assign', '0', '--x-initial', '0', '--top-module',
                        'tb_mu_embwin', '-Mdir', str(work / 'obj')] + [str(ROOT / s) for s in SRC],
                       capture_output=True, text=True)
    (work / 'build.log').write_text(r.stdout + r.stderr)
    if r.returncode or not exe.exists():
        sys.exit('BUILD FAILED\n' + (r.stdout + r.stderr)[-4000:])
    order = ['ncyc', 'do_a', 'do_b', 'fill', 'read', 'goa', 'gob', 'tok_a', 'epoch', 'fill2', 'tok_2', 'nout_a',
             'nout_b', 'k_a', 'k_b', 'send0']
    res = {}
    for name, plan in runs.items():
        (work / f'{name}.plan').write_text(''.join(f'{plan[x]:x}\n' for x in order) + '0\n' * 16)
        log = work / f'{name}.log'
        r = subprocess.run([str(exe), f'+PLAN={work}/{name}.plan', f'+ROW={work}/row.hex', f'+ARR={work}/arr.hex',
                            f'+LOG={log}'], capture_output=True, text=True)
        if r.returncode:
            sys.exit(f'RUN FAILED {name}: {r.stdout[-2000:]}{r.stderr[-2000:]}')
        o = dict(A=[], B=[], R=[], S=[], done=[], go=[], fault=[], W=[], end=None)
        for ln in log.read_text().split('\n'):
            p = ln.split()
            if not p: continue
            c = int(p[0])
            if p[1] == 'O':
                ad = int(p[2], 16)
                o['A' if (ad >> 16) == 1 else 'B'].append((c, ad, p[3], p[4]))
            elif p[1] == 'R': o['R'].append((c, int(p[2]), int(p[3], 16)))
            elif p[1] == 'S': o['S'].append((c, int(p[2], 16)))
            elif p[1] == 'DONE': o['done'].append((c, p[2], int(p[3]), p[4]))
            elif p[1] == 'GO': o['go'].append((c, p[2], p[4]))
            elif p[1] in ('PFAULT', 'MFAULT'): o['fault'].append((c, p[1]))
            elif p[1] == 'W': o['W'].append(c)
            elif p[1] == 'END': o['end'] = p[2:]
        res[name] = o
    ref_a, ref_b = res['solo_a'], res['solo_b']
    ROPE_BASE = 9723904
    want_r = [(tok_a * 64 + i, row[i]) for i in range(64)] + [(ROPE_BASE + tok_a * 8 + i, row[65 + i]) for i in range(8)]

    def outs(o, u):
        return [x[1:] for x in o[u]]

    def judge(o):
        bad = []
        if o['fault']: bad.append(f'fault {o["fault"][:3]}')
        if [x[1:] for x in o['R']] != want_r: bad.append(f'A row read back != source ({len(o["R"])} reads)')
        if [x[1] for x in o['S']] != [row[64]]: bad.append('A scale read != source')
        for u, ref in (('A', ref_a), ('B', ref_b)):
            if outs(o, u) != outs(ref, u): bad.append(f'{u} matrix results differ from the solo run ({len(o[u])} vs {len(ref[u])} writes)')
        am = lambda x: sorted(y[1:] for y in x['done'])
        if am(o) != sorted(am(ref_a) + am(ref_b)): bad.append(f'argmax differs: {am(o)} vs {am(ref_a) + am(ref_b)}')
        return bad
    fails = []
    for n, u in (('solo_a', 'A'), ('solo_b', 'B')):
        o = res[n]
        if o['fault'] or not o[u] or len(o['done']) != 1: fails.append(f'{n}: fault/empty reference {o["fault"]} {len(o[u])}')
    if [x[1:] for x in ref_a['R']] != want_r: fails.append('solo_a row read != source')
    dur = {u: res[n]['done'][0][0] - res[n]['go'][0][0] for n, u in (('solo_a', 'A'), ('solo_b', 'B')) if res[n]['done']}
    if any(v > ME_REAL for v in dur.values()): fails.append(f'matrix op longer than the booked real busy edges: {dur}')
    ov = judge(res['overlap'])
    if ov: fails.append(f'overlap: {ov}')
    # the streaming overlap, against its own solo run of B
    o, rb = res['overlap_stream'], res['solo_b_stream']
    sb = []
    if o['fault'] or rb['fault']: sb.append(f'fault {o["fault"][:3]} {rb["fault"][:3]}')
    if [x[1:] for x in o['R']] != want_r: sb.append('A row read back != source')
    if outs(o, 'A') != outs(ref_a, 'A') or outs(o, 'B') != outs(rb, 'B') or not rb['B']: sb.append('results differ from solo')
    if sorted(y[1:] for y in o['done']) != sorted([y[1:] for y in ref_a['done']] + [y[1:] for y in rb['done']]):
        sb.append('argmax differs')
    bdur = rb['done'][0][0] - rb['go'][0][0] if rb['done'] else None
    gs = [x[0] for x in o['go'] if x[1] == '020000']
    during = sum(1 for c in o['W'] if gs and bdur and gs[0] <= c <= gs[0] + bdur)
    if bdur is None or bdur > ME_REAL or during == 0: sb.append(f'no streaming overlap: duration {bdur}, row words {during}')
    if sb: fails.append(f'overlap_stream: {sb}')
    stream = dict(b_go=gs[0] if gs else None, b_edges=bdur, row_words_during_b_busy=during, b_result_writes=len(rb['B']), fails=sb)
    muts = {n: judge(res[n]) for n in runs if n.startswith('mut_')}
    for n, b in muts.items():
        if not b: fails.append(f'{n} NOT CAUGHT')
    go_b = [x for x in res['overlap']['go'] if x[1] == '020000']
    b_busy = (go_b[0][0], go_b[0][0] + dur.get('B', 0)) if go_b else None
    arrivals = res['overlap']['W']
    summ = dict(schema='opentallas.qwen.mu_embwin_bench.v1', verdict='PASS' if not fails else 'FAIL', fails=fails,
                frame=dict(F=d['F'], H=cal['H'], starts=d['starts']),
                user_a=dict(user=ua, unit_start=t0, wait=[0, W], read_at=t_read, matrix_go_at=t_goa,
                            row_arrivals=[min(arrivals), max(arrivals)] if arrivals else None, result_writes=len(ref_a['A'])),
                user_b=dict(user=ub, matrix_go_at=off_b, busy=b_busy, result_writes=len(ref_b['B']),
                            row_words_during_busy=sum(1 for c in arrivals if b_busy and b_busy[0] <= c <= b_busy[1])),
                matrix_op_edges=dur, overlap_stream=stream, mutants={n: b[:3] for n, b in muts.items()})
    (work / 'summary.json').write_text(json.dumps(summ, indent=1) + '\n')
    print(json.dumps(summ, indent=1))
    print('MU_EMBWIN_' + summ['verdict'])
    return 0 if not fails else 1


if __name__ == '__main__':
    sys.exit(main())
