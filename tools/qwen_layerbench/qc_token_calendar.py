#!/usr/bin/env python3
"""qc_token_calendar: the token calendar of the bound QC die from ONE latency table (qc_bound_table.py).

Composes the layer (dv_layer, DV_BOUND_TABLE set by the caller's --table) and maps its stages onto the operations of a
token_path file (opentallas.token_path.v1), so that the die-pair tools read the same figures.  Attention keeps the base file's
window (the KV die's own part); what the link, the embedding fetch and the status way add is NOT in here (see 'left_out').

  python3 qc_token_calendar.py --table table.json --layer-out layer.json --out calendar.json \\
          --base token_path_compiled.json.gz --token-path-out token_path_bound.json.gz
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
LEFT_OUT = ['KV-die pad and STATUS delay', 'elastic link +5', 'embedding fetch window (base 272)', 'QC die lanes native59 <-> die edge',
            'l0_embedding_landing (once a token, before layer 0; not in the windows)']


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def operations(rec):
    """the composed critical path cut at the operations of the token path; the cuts add up to the chained period"""
    st = {s['stage']: s for s in rec['composition']['stages']}

    def one(t):
        h = [s for n, s in st.items() if n.startswith(t)]
        if len(h) != 1:
            raise ValueError(f'stage {t!r}: {len(h)} in the composition')
        return h[0]
    qkv, qk, att, ret, o, a1 = (one(x) for x in ('qkv matvec', 'QK-norm', 'attention (', 'attention return', 'o_proj', 'all-reduce 1'))
    r1, gu, sl, d, a2, r2 = (one(x) for x in ('residual 1', 'gate/up', 'SiLU', 'down matvec', 'all-reduce 2', 'residual 2'))
    q = qkv['cycles']
    period = rec['composition']['chained_period']
    t0 = r2['end'] - period                          # the next layer's start is this layer's start + period
    lanes = (one('die edge @pre_attn:')['cycles'], one('die edge @pre_attn_ret:')['cycles'])       # q, k, v out / result back: QC die
    ops = dict(rmsnorm1=qk['start'] - t0 - q, qkv=q, qknorm_rope=att['start'] + ret['start'] - att['end'] - qk['start'] - lanes[1], attn_kv=att['cycles'], softmax_norm=0,
               o_proj=a1['start'] - ret['start'] + lanes[1], allreduce1=a1['cycles'], attn_tail=0, rmsnorm2=gu['start'] - a1['end'],
               gate_up=d['start'] - gu['start'], down=a2['start'] - d['start'], allreduce2=a2['cycles'], residual=r2['cycles'])
    if sum(ops.values()) != period or min(ops.values()) < 0:
        raise ValueError(f'operations {ops} are not the period {period}')
    return ops, lanes


def head_extra(D, M, BD, LS0=376, LU0=53):
    """what the bound paths add to the measured LM head: go out, station, the outbound chain, the gather, the way back"""
    way = max(D.hr_edges(s) + BD.at('stn_result', s) + BD.run('hop_ch_out', 0, s) for s in range(D.NSLICE))
    lead = BD.mx('hr_to_tap', 'tap_to_head') + BD.get('tile_added')
    coll = BD.get('to_collective') + BD.get('from_collective') + BD.get('collective_ls') - LS0 + max(0, BD.get('collective_lu') - LU0)
    return dict(go_station_out=way, head_and_tile=lead, collective=coll, token_back=BD.get('from_slices_ag') + BD.get('ctlm_cmd'),
                total=way + lead + coll + BD.get('from_slices_ag') + BD.get('ctlm_cmd'))


def token_path(base, ops, attn, head, meta):
    """a new token path: same nodes, new windows"""
    d = json.loads(json.dumps(base))
    t = 0.0
    by = {}
    for n in d['nodes']:
        by.setdefault(n['group'], []).append(n)
    for g in d['groups']:
        ns = by[g['id']]
        g['start'] = t
        for n in ns:
            k = n['id'].split('.', 1)[-1]
            if g['kind'] == 'layer':
                c = attn if k == 'attn_kv' else ops[k]
            elif g['kind'] == 'head':
                c = n['cycles'] + head
            else:
                c = n['cycles']
            if g['kind'] != 'embed':
                n['adders'] = []
                n['base_cycles'] = c
                n['src'] = dict(grade='composed', record=meta['calendar'], pointer='operations.' + k,
                                note='bound QC die latencies, tools/qwen_layerbench/qc_token_calendar.py')
            n.update(cycles=float(c), start=t, end=t + c)
            t += c
        g.update(end=t, cycles=t - g['start'])
        g.pop('measured_cycles', None)
        if g['kind'] == 'layer':
            t += 1                                       # registered hand-off, as the base
    for x in d['nodes'] + d['groups']:
        x['share'] = round(x['cycles'] / t, 6)
    d['totals'] = dict(cycles=t, note='sum of the windows of this file; not a system rate; l0_embedding_landing comes on top')
    d['headline'] = dict(cycles=t, status='composed, not measured', source=meta['calendar'])
    for k in ('classes', 'critical_path', 'adder_items', 'drill', 'notes'):
        d.pop(k, None)
    d['tool'] = 'tools/qwen_layerbench/qc_token_calendar.py'
    d['built_latencies'] = meta['built']
    return d


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--table', required=True)
    ap.add_argument('--layer-out', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--base', required=True)
    ap.add_argument('--token-path-out')
    ap.add_argument('--final', action='store_true', help='mark the outputs FINAL; stops unless qc_bound_table.check_final passes')
    a = ap.parse_args()
    if os.environ.get('DV_BOUND_TABLE', a.table) != a.table:
        ap.error('DV_BOUND_TABLE is set to another table')
    import qc_bound_table as T
    tab = json.loads(Path(a.table).read_text())
    why = T.final_errors(tab)
    if a.final and why:
        raise SystemExit('no final programme from this table: ' + '; '.join(why))
    prog = 'FINAL' if a.final else 'DRAFT'               # a draft is for calculation and simulation, never for a final image
    os.environ['DV_BOUND_TABLE'] = a.table
    import dv_layer as L
    import dv_lower as D
    import dv_lower_mat as M
    rec = L.compose(1)
    rec['programme'] = dict(state=prog, not_final=why)
    Path(a.layer_out).write_text(json.dumps(rec, indent=1) + '\n')
    raw = Path(a.base).read_bytes()
    base = json.loads(gzip.decompress(raw) if a.base.endswith('.gz') else raw)
    ops, lanes = operations(rec)
    c = rec['composition']
    opts = {k: v for k, v in sorted(os.environ.items()) if k.startswith('DV_OPT_')}
    attn = next(n['cycles'] for n in base['nodes'] if n['id'] == 'L1.attn_kv')
    head = head_extra(D, M, D.BOUND)
    l0 = c['l0_cold'] - c['layer_latency']               # embedding words landed + x stream before the first layer
    layer = sum(ops.values()) - ops['attn_kv'] + attn + 1
    emb = next(n['cycles'] for n in base['nodes'] if n['id'] == 'embed')
    hd = next(n['cycles'] for n in base['nodes'] if n['id'] == 'head.lm_head')
    out = dict(schema='opentallas.qwen.qc-token-calendar.v1', status='COMPOSED, NOT MEASURED', programme=prog, not_final=why, table=dict(path=a.table, sha256=sha(a.table)),
               options=opts, operations=ops, attention_window=attn, native_lanes=lanes, layer_cycles=layer, composer=dict(chained=c['chained_period'],
               l0_cold=c['l0_cold']), layer0_extra=l0, head_extra=head, token_cycles_left_out_excluded=emb + hd + head['total'] + l0 + 36 * layer,
               left_out=LEFT_OUT, open=D.BOUND.open, not_bound={n: dict(value=r['value'], status=r['status'], source=r['source'])
                                                              for n, r in tab['values'].items() if r['status'] != 'BIND' or 'added' in r})
    Path(a.out).write_text(json.dumps(out, indent=1) + '\n')
    if a.token_path_out:
        meta = dict(calendar=Path(a.out).name, built=dict(programme=prog, calendar=Path(a.out).name, calendar_sha256=sha(a.out), sources=tab['sources'],
                    table_sha256=sha(a.table), l0_embedding_landing=l0, options=opts, values=tab['values'], left_out=LEFT_OUT, base=dict(path=a.base, sha256=hashlib.sha256(raw).hexdigest())))
        d = token_path(base, ops, attn, head['total'], meta)
        Path(a.token_path_out).write_bytes(gzip.compress(json.dumps(d, indent=1).encode(), mtime=0))
    print(json.dumps({k: out[k] for k in ('layer_cycles', 'operations', 'attention_window', 'native_lanes', 'layer0_extra', 'head_extra', 'token_cycles_left_out_excluded')}))


if __name__ == '__main__':
    main()
