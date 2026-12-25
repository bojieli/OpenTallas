#!/usr/bin/env python3
"""KV-CAL-C 12-03: recompile the opt-in embedding-wait frames F = 2..5 from the committed inputs (frame_inputs.json, the KV
image of record) with their recorded filler starts, run kv_gap_table / check_kv_programme and an independent residue-mod-H
paint of every booked window, and measure on the as-built F = 5 frame of record and on each corrected frame:
  fires off a reserved command edge, filler layer-0 commands before the embedding lands, token runs with another user's KV
  writer / KV attention inside the embedding fetch window.
    check_frames.py [--out frames.json]"""
import argparse, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from qwen_static_schedule import mu_calendar as M, mu_opcal as O      # noqa: E402

# model compute op windows; the link-window frames (the candidate) are check_link_frame.py's
STARTS = {2: (7901, 583798, 586375), 3: (2003, 297445, 592887), 4: (2003, 297445, 592887), 5: (2003, 297445, 592887)}


def paint(cal):
    """independent of the reservation classes: every window of every unit, residue by residue"""
    H, per, bad = cal['H'], {}, 0
    for u, seq in cal['schedule'].items():
        for _, t0, b in seq:
            for r, iv in b['windows'].items():
                owner = per.setdefault(r, {})
                for a, e in iv:
                    for c in range(t0 + a, t0 + e):
                        c %= H
                        if c in owner and not (r in M.SELF_OK and owner[c] == u):
                            bad += 1
                        owner[c] = u
    return dict(resources=len(per), booked_edges=sum(map(len, per.values())), colliding_edges=bad)


def measures(cal, rows, gaps, wait, es):
    H, pb = cal['H'], O.playback(cal)
    res = {((t0 + a) % H, u) for u, s in cal['schedule'].items() for _, t0, b in s for a, _e in b['windows'].get('cp.cmd', [])}
    l0 = [(t0, u) for u, s in cal['schedule'].items() for n, t0, _ in s if n in ('L0', 'L0.rmsnorm1+qkv')]
    early = sorted({(u, (t - t0) % H) for t0, u in l0 if u for t, v, _ in pb['fires'] if v == u and (t - t0) % H < wait})
    _, _, _, _, begins = M.kv_programme_events(rows, gaps, M.kv_frame_starts(cal), H, detail=True)
    runs = [(b, u) for u, _, s, b in begins if s == 1]

    def inside(lo, hi):
        n = 0
        for b0, u in runs:
            a, e = b0 + es[0], b0 + es[1]
            n += any(v != u and ((b + lo(s) - a) % H < e - a or (a - b - lo(s)) % H < hi(s) - lo(s)) for v, _, s, b in begins)
        return n
    return dict(command_fires=len(pb['fires']), fires_off_reserved_edges=sum(1 for t, u, _ in pb['fires'] if (t % H, u) not in res),
                filler_l0_commands_before_embedding_lands=early, token_runs=len(runs),
                token_runs_with_other_user_kv_writer_in_fetch=inside(lambda s: rows[s - 1]['writer_start'],
                                                                     lambda s: rows[s - 1]['expected_quiet']),
                token_runs_with_other_user_kv_attention_in_fetch=inside(lambda s: rows[s - 1]['attention_issue'],
                                                                        lambda s: rows[s - 1]['attention_run'] + M.KV_ATT_END + 1))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default=str(HERE / 'frames.json'))
    a = ap.parse_args()
    d = json.loads((HERE / 'frame_inputs.json').read_text())
    M.KV_PHASE.update(d['PHASE']); M.KV_ATT_END = d['ATT_END']
    img = [int(x, 16) for x in (ROOT / d['kv_image']).read_text().split()]
    rows = M.kv_rows_from_image(img[:M.KV_LP_GAP0] + [img[-1]])
    ew, out = d['emb_wait'], {}

    def one(F, wait):
        cal = O.compile_frame(F, p=M.kv_frame_params(rows, wait), starts=list(STARTS[F]), filler_tokens=1)
        gaps, _ = M.kv_gap_table(cal)
        chk = M.check_kv_programme(rows, gaps, M.kv_frame_starts(cal), cal['H'])
        pb = O.playback(cal)
        return cal, gaps, dict(F=F, starts=list(STARTS[F]), H=cal['H'], T=cal['T'], tokens_per_frame=cal['tokens_per_frame'],
                               latency_user_tok_s=round(cal['users'][0]['tok_s'], 1),
                               aggregate_tok_s=round(cal['aggregate_tok_s'], 1), kv_gap_table='ok', check_kv_programme=chk,
                               residue_paint=paint(cal), leaf_entries=len(O.leaf_list(cal, pb)),
                               **measures(cal, rows, gaps, ew['edges'], ew['kv_es']))
    cal, gaps, r = one(5, None)
    r['image_equals_record'] = M.kv_layer_image_mu(img[:M.KV_LP_GAP0] + [img[-1]], gaps) == img
    out['as_built_F5_record'] = r
    for F in (2, 3, 4, 5):
        cal, gaps, r = one(F, ew)
        r['emb_wait_checked'] = cal['emb_wait_checked']; r['leaf_anchor'] = cal['leaf_anchor']
        r['check_kv_embedding_fetch'] = M.check_kv_embedding_fetch(rows, gaps, M.kv_frame_starts(cal), cal['H'], ew['kv_es'])
        r['kv_gap_nonzero_per_user'] = [sum(1 for g in row if g) for row in gaps]
        out[f'emb_wait_F{F}'] = r
    Path(a.out).write_text(json.dumps(out, indent=1) + '\n')
    for k, r in out.items():
        print(k, r['H'], r['latency_user_tok_s'], r['aggregate_tok_s'], 'paint', r['residue_paint']['colliding_edges'],
              'offres', r['fires_off_reserved_edges'], 'early', len(r['filler_l0_commands_before_embedding_lands']),
              'writer', r['token_runs_with_other_user_kv_writer_in_fetch'], 'att', r['token_runs_with_other_user_kv_attention_in_fetch'], '/', r['token_runs'])


if __name__ == '__main__':
    main()
