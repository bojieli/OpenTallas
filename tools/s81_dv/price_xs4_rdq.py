#!/usr/bin/env python3
"""SVC-ARCH (12-05, FABLE-REVIEW-R2 N17): price of the DSDV x-buffer read stage OT_S81SL_XS4_RDQ in the static token
schedule.  The RDQ form of ot_s81sl_xs4 delivers xw_v / xw_d / fault RDQ_N = 2 edges later than the default form
(rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xs4.sv; tools/s81_slice/xs4_equiv.sh rdq, 21/21 cases, mutant fails); with
OT_S81SL_XS4_WREG the write port adds 1 more.  Law = the one cal2 booked for the same x path (XG5_X,
results/token_pass/cal2_s81_1020/fold_cal2.py node_delta): every FIELD op instance of the token DAG reads its x through
the slice x buffer once, so each critical field node moves by the stage depth.  Static schedule: a fixed number of
edges per node, no valid / ready.

Outputs (MODEL grade: exact arithmetic on the committed DAG and composer records; not an RTL token measurement):
  per workload  critical field nodes, added edges a token (AR) / a verify step (MTP), largest added edges of one layer
                (the per-stage window bound dv_mu_calendar --edge-deltas consumes), T and tok/s before / after
  edge_deltas   the dv_mu_calendar --edge-deltas record of this delta alone (add it to the running ledger's record)

  price_xs4_rdq.py [--edges 2] [--out DIR]     # writes price.json + edge_deltas_xs4_rdq.json
  price_xs4_rdq.py --check                     # recompute and compare with the committed record
"""
import argparse
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DAGS = {'ar': ROOT / 'results/arch/token_path_20261009/ds_rom.json',
        'mtp': ROOT / 'results/arch/token_path_20261009/ds_rom_mtp.json'}
COMPOSE = ROOT / 'results/token_pass/tok_s81_1_1028/composer_s11/compose_1u.json'
OUT = ROOT / 'results/token_pass/xs4_rdq_price_1205'
RDQ_N = 2          # ot_s81sl_xs4 RDQ: macro read landing flop + hop flop
WREG_N = 1         # OT_S81SL_XS4_WREG write-port stage (rdqw = +3), priced as a sensitivity only
SCHEMA = 'opentallas.s81_dv.xs4_rdq_price.v1'


def layer_of(nid):
    m = re.match(r'^(?:V\.)?L(\d+)\.', nid)
    return int(m.group(1)) if m else None


def count(dag, edges):
    """critical field nodes of one DAG record -> totals (the fold_cal2 count() law for one delta)"""
    per_layer, by_op, n = collections.Counter(), collections.Counter(), 0
    for nd in dag['nodes']:
        if not nd.get('critical') or nd.get('cls') != 'field':
            continue
        n += 1
        by_op[re.sub(r'^(V\.)?(L\d+|mtp\.\d+)\.', '', nd['id'])] += 1
        L = layer_of(nd['id'])
        if L is not None:
            per_layer[L] += edges
    return dict(field_nodes=n, edges=n * edges, per_layer_max=max(per_layer.values()),
                per_layer_mean=round(sum(per_layer.values()) / len(per_layer), 2), layers=len(per_layer),
                by_op=dict(sorted(by_op.items())))


def price(edges=RDQ_N, dags=None, compose=None):
    dags = dags or {k: json.loads(p.read_text()) for k, p in DAGS.items()}
    comp = compose or json.loads(COMPOSE.read_text())
    f = comp['clock_hz']
    rec = dict(schema=SCHEMA, delta='XS4_RDQ', edges_per_field_node=edges,
               law='every critical field op instance + edges (cal2 XG5_X law, fold_cal2.node_delta)',
               grade='MODEL (static count on the committed DAG; RTL: xs4_equiv.sh rdq 21/21, mutrdq fails)',
               composer=str(COMPOSE.relative_to(ROOT)), workloads={})
    for wl, dag in dags.items():
        c = count(dag, edges)
        w = comp['workloads'][wl]
        t0 = w['T_cycles']; t1 = t0 + c['edges']
        per = w.get('per_accepted_cycles')
        tok0 = w['tok_s']
        tok1 = tok0 * t0 / t1          # tok/s scales with 1 / T for both workloads (MTP: accepted tokens a step unchanged)
        c.update(T_before=t0, T_after=round(t1, 1), pct=round(100.0 * (t0 / t1 - 1.0), 4), tok_s_before=tok0,
                 tok_s_after=round(tok1, 2), tok_s_delta=round(tok1 - tok0, 3),
                 sensitivity_with_wreg_edges=c['field_nodes'] * (edges + WREG_N))
        if per:
            c['per_accepted_cycles_after'] = round(per * t1 / t0, 1)
        rec['workloads'][wl] = c
    rec['clock_hz'] = f
    return rec


def edge_deltas(rec):
    ps = max(w['per_layer_max'] for w in rec['workloads'].values())
    return dict(schema='opentallas.s81_cal1.edge_deltas.v1', variant='xs4_rdq',
                note='XS4_RDQ alone: add per_stage_edges / T deltas to the ledger record in use (cal2 edge_deltas_s<N>.json)',
                per_stage_edges=ps, T_delta_edges={wl: w['edges'] for wl, w in rec['workloads'].items()},
                by_delta={'XS4_RDQ': {wl: w['edges'] for wl, w in rec['workloads'].items()}})


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--edges', type=int, default=RDQ_N)
    ap.add_argument('--out', default=str(OUT))
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args(argv)
    rec = price(a.edges); ed = edge_deltas(rec)
    out = Path(a.out)
    if a.check:
        ok = json.loads((out / 'price.json').read_text()) == rec and json.loads((out / 'edge_deltas_xs4_rdq.json').read_text()) == ed
        print('XS4_RDQ_PRICE check', 'PASS' if ok else 'FAIL')
        return 0 if ok else 1
    out.mkdir(parents=True, exist_ok=True)
    (out / 'price.json').write_text(json.dumps(rec, indent=1, sort_keys=True) + '\n')
    (out / 'edge_deltas_xs4_rdq.json').write_text(json.dumps(ed, indent=1, sort_keys=True) + '\n')
    for wl, w in rec['workloads'].items():
        print(f"{wl}: {w['field_nodes']} critical field nodes x {a.edges} = +{w['edges']} edges; T {w['T_before']} -> "
              f"{w['T_after']} ({w['pct']} %), tok/s {w['tok_s_before']} -> {w['tok_s_after']}; per-layer max +{w['per_layer_max']}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
