#!/usr/bin/env python3
"""KV-LAG 12-06: the declared register-rank lag of the KV head columns and its consumers, as ONE table.

Problem (class: KV compiler lag consumers).  The even head-column tiles (kv3_hgcol_ea column A, kv3_hgcol_ec column C) and
any front register rank added to them (ea ingress rank, ec rank variant) move the head score / softmax inputs by whole cycles.
Every constant that follows the head score must move with them.  Before this table nobody owned that recompile: the compiler
(kv_static_programme / kv_boot_v36) reads lane depths from the bind and the head front depth only through OT_KV_HEAD_KST.

Declared table (JSON, schema opentallas.kv.rank_declared.v1):
  columns  {name: {net_rank: int >= 0, ...}}   NET front-rank cycles of that head column RELATIVE TO THE FLAT COMPILED COLUMN
                                              (the sealed R5f flat column; lockup latches ot_dp_lk are level latches and
                                              count 0 cycles; the even tiles keep the flat total depth 3 by construction,
                                              gen_hgcol_even.py, so a tile with no added rank declares 0)
Law (the same law as kv_head_kst: edges on the lane -> score path):
  R           = max over the columns of net_rank                 (the K-tree adds all 16 lanes at ONE edge)
  pad[column] = R - net_rank[column]                              (lane stations of the other columns; K-tree lane alignment)
  consumers   = HXK (ECTLK tile parameter, hardened) += R ; D_QK (boot word cfg_cal, attention calendar LMAX .. HUB_PUB) += R ;
                everything the calendar derives from D_QK (LMAX/EXP/Z/HUB_*, PV pair RL / FIRST_INPUT_AGE, F_DLY, PV_LEAD,
                result slot / service pad, token period) is RE-DERIVED by the compile, never edited by hand.
Selected by OT_KV_RANK_DECLARED=<table.json> (kv_head_kst.rank_lag); unset = 0 = byte-identical outputs everywhere.
"""
import json
import sys

SCHEMA = 'opentallas.kv.rank_declared.v1'


def derive(table):
    cols = table.get('columns') or {}
    if not cols:
        raise ValueError('rank table has no columns')
    for n, c in cols.items():
        r = c.get('net_rank')
        if not isinstance(r, int) or isinstance(r, bool) or r < 0:
            raise ValueError(f'column {n}: net_rank must be an integer >= 0, got {r!r}')
    R = max(c['net_rank'] for c in cols.values())
    return dict(R=R, pad={n: R - c['net_rank'] for n, c in cols.items()},
                consumers=dict(HXK_delta=R, D_QK_delta=R, ktree_lane_pad={n: R - c['net_rank'] for n, c in cols.items()}))


def load(path):
    t = json.load(open(path))
    if t.get('schema') != SCHEMA:
        raise ValueError(f'{path}: schema {t.get("schema")!r} is not {SCHEMA}')
    d = derive(t)
    d['table'] = t
    return d


if __name__ == '__main__':
    print(json.dumps(load(sys.argv[1]), indent=1))
