#!/usr/bin/env python3
"""KV-CAL-C 12-03: the opt-in embedding wait composed with the pair link calendar's compute op windows (KV-CAL-B
op_latency): compile F = 2 (frame_inputs.json), 3, 4 and 5 with their recorded starts, then KV-CAL-B's own cross-die checks
(mu_qc_cal check_link, check_unit_windows, check_layer_commands) on them and on the model-window F = 3 frame."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from qwen_static_schedule import mu_calendar as M, mu_opcal as O, mu_qc_cal as Q      # noqa: E402

MODEL_F3 = [2003, 297445, 592887]     # model op windows (mu_calendar.LAYER_WINDOWS), the default search
# op_latency frames F = 3 / 4 / 5: kv_frame_search defaults (seed 1, 400 tries, spread 3000); F = 2: frame_inputs.json
LINK_MORE = {F: [2003, 297445, 592887] for F in (3, 4, 5)}


def main():
    d = json.loads((HERE / 'frame_inputs.json').read_text())
    q = Q.load()
    M.KV_PHASE.update(d['PHASE']); M.KV_ATT_END = d['ATT_END']
    img = [int(x, 16) for x in (ROOT / d['kv_image']).read_text().split()]
    rows = M.kv_rows_from_image(img[:M.KV_LP_GAP0] + [img[-1]])
    pair = q['pair']['program']['windows']['L1_35']
    ol = {ours: int(pair[theirs]) for theirs, ours in Q.PAIR_OPS}
    out = {}
    assert ol == d['op_latency']
    todo = [('model_windows_F3', {}, 3, MODEL_F3), ('link_windows_F2', dict(op_latency=ol), 2, d['starts'])]
    todo += [(f'link_windows_F{F}', dict(op_latency=ol), F, s) for F, s in sorted(LINK_MORE.items())]
    for name, extra, F, starts in todo:
        p = dict(M.kv_frame_params(rows, d['emb_wait']), **extra)
        cal = O.compile_frame(F, p=p, starts=starts, filler_tokens=1)
        gaps, _ = M.kv_gap_table(cal)
        st = M.kv_frame_starts(cal)
        M.check_kv_programme(rows, gaps, st, cal['H'])
        M.check_kv_embedding_fetch(rows, gaps, st, cal['H'], d['emb_wait']['kv_es'])
        pb = O.playback(cal)
        begins = {(u, k, s): b for u, k, s, b in M.kv_programme_events(rows, gaps, st, cal['H'], detail=True)[4]}
        lf, lr = Q.check_link(cal, q)
        uf = Q.check_unit_windows(cal, 0)
        cf, n, waits = Q.check_layer_commands(cal, pb, begins, d['emb_wait']['edges'])
        out[name] = dict(F=F, starts=starts, H=cal['H'], aggregate_tok_s=round(cal['aggregate_tok_s'], 1),
                         latency_user_tok_s=round(cal['users'][0]['tok_s'], 1), op_latency=extra.get('op_latency'),
                         check_link=lf or 'PASS', link_record=lr, check_unit_windows=uf or 'PASS',
                         check_layer_commands=cf[:4] or 'PASS', layer_commands_checked=n, layer_commands_waiting=waits)
    (HERE / 'link_windows.json').write_text(json.dumps(out, indent=1) + '\n')
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
