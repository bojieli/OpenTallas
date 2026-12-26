#!/usr/bin/env python3
"""frame_seq.py COMPILE_DIR OUT_TXT : launch sequence the PC controllers see over one frame of the interleaved users, from the compiled target 1 image"""
import sys, json, collections
from pathlib import Path
T = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(T)]
from tools.qwen_static_schedule import mu_calendar as MC
for d in sys.argv[1:2]:
    d = Path(d); w = [int(x, 16) for x in (d / 'target1.hex').read_text().split()]; f = json.load(open(d / 'report.json'))['mu_frame']
    rows = MC.kv_rows_from_image(w[:326] + [MC.KV_LP_SEAL]); gaps = [w[326 + 36 * u:326 + 36 * u + 36] for u in range(4)]
    H, T0, st = f['H'], f['T'], f['first_starts']
    starts = [(st[0] + k * T0, 0) for k in range(f['tokens_per_frame']['0'])] + [(st[u], u) for u in (1, 2, 3)]
    ev = []
    for s0, u in starts:
        b = s0
        for s in range(36):
            b += gaps[u][s]
            for r in ('ctrl_go', 'kgo', 'vgo', 'writer_start', 'expected_quiet'):
                if r in rows[s]: ev.append((b + rows[s][r], u, s + 1, r))
            b += rows[s].get('stage_end', rows[s].get('end', rows[s].get('stage_cycles', 0)))
    ev.sort(); go = [e for e in ev if e[3] == 'ctrl_go']; dt = [(y[0] - x[0], x[1:3], y[1:3]) for x, y in zip(go, go[1:] + [(go[0][0] + H,) + go[0][1:]])]
    c = collections.Counter(a for a, _, _ in dt)
    al = [e for e in ev if e[3] in ('ctrl_go', 'kgo', 'vgo')]; near = sorted((y[0] - x[0], x[1:], y[1:]) for x, y in zip(al, al[1:]) if x[1:3] != y[1:3])[:4]
    ex = [(y[0] - x[0], x[1:], y[1:]) for x, y in zip(al, al[1:]) if x[3] == 'ctrl_go' and x[1:3] != y[1:3]]
    print(d.name, 'rows keys', list(rows[0])[:12], 'words', len(w), '\n ctrl_go per frame', len(go), 'spacing min/max', min(c), max(c), 'most common', c.most_common(6), '\n smallest', sorted(dt)[:4],
          '\n closest launches of different layers', near, '\n another layer launches between ctrl_go and its kgo:', len(ex), ex[:3])
    Path(sys.argv[2]).write_text(''.join(f'{e[0]} {e[1]} {e[2]}\n' for e in go))
