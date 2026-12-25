"""Stop: a finish-core go must not cut off the totals of the Engram job before it.

A go (CTL target 1, NORM or ENG) clears the ENG collector of ot_s81dv_norm.  Totals that have not left by then are lost, without a fault bit
(ot_s81dv_norm.sv, 'rf <= 0' on go_c), so this check is the only guard.  It stops, it does not warn.

Rule (16 real finish cores on the ring, all go distances 521..548, lane SVC-RTL 12-25), both dates at the finish core:
    next go >= last_total - 4, plus 1 with OT_S81DV_ECQ
last_total = the last total of the core WITHOUT options.  XF_DLV, RLV and EOQ delay the totals and the clear alike, so the rule keeps this
date with them; ECQ delays the totals only.

The step that schedules an ENG go states the date: prog.eng_totals.append(dict(inst=<slice>, go=<CTL arrival of the go>,
go_to_core=<edges from the CTL arrival to the core>, last_total=<cycle>)).  An ENG go without such a date is refused, never passed."""
import json
import os
from pathlib import Path

from .slice_source import bind_defines, bound_defines_by_slice

CLEAR = 4               # the last total may still be this many cycles away when the next go arrives (measured, without options)
ECQ = 'OT_S81DV_ECQ'


def go_mode(payload):
    """None = no finish-core go, else 'ENG' / 'NORM' (dv_layer_compile.ctl_payload / xfin_go)"""
    if payload >> 16 & 0x1F != 1:
        return None
    return 'ENG' if payload >> (26 + 32) & 1 else 'NORM'


def ecq_on():
    """ECQ in any place that can set it: the define list, the selected manifest, a plan row.  One slice is enough: all share the ring dates"""
    got = set(bind_defines())
    for row in bound_defines_by_slice().values():
        got |= set(row)
    root, manifest = os.environ.get('OT_S81_SELECTED_SOURCE_ROOT'), os.environ.get('OT_S81_SELECTED_ASBUILT_MANIFEST')
    if root and manifest:
        got |= set(json.loads((Path(root) / manifest).read_text()).get('defines', []))
    return any(d.removeprefix('-D').removeprefix('+define+').split('=')[0] == ECQ for d in got)


def goes(prog):
    """{slice: sorted [(CTL arrival, mode, tag)]} from the CTL events the slices receive"""
    out = {}
    for e in prog.events:
        if e.get('kind') != 'CTL' or e.get('dir') != 'in' or not str(e['inst']).startswith('u_s_'):
            continue
        payload = int(e['payload186'], 16) if e.get('payload186') is not None else prog.templates[int(e['payload'].split()[1].rstrip(';'))]
        mode = go_mode(payload)
        if mode:
            out.setdefault(e['inst'], []).append((e['cycle'], mode, e.get('tag')))
    return {k: sorted(v, key=lambda x: x[0]) for k, v in out.items()}


def check(prog):
    """raise ValueError on a violation or a missing date; returns the rows checked: the last one of a slice binds the next programme too"""
    dates = {(d['inst'], d['go']): d for d in getattr(prog, 'eng_totals', [])}
    seqs = goes(prog)
    if not any(m == 'ENG' for s in seqs.values() for _, m, _ in s):
        if dates:
            raise ValueError(f'date of an Engram total without its go: {sorted(dates)[:4]}')
        return []
    extra = int(ecq_on())
    out, bad = [], []
    for inst, seq in sorted(seqs.items()):
        for i, (t, mode, tag) in enumerate(seq):
            if mode != 'ENG':
                continue
            d = dates.pop((inst, t), None)
            if d is None:
                raise ValueError(f'Engram go {tag} at {inst}, cycle {t}: no date of its last total (prog.eng_totals), so the next go cannot be checked')
            if not t + d['go_to_core'] < d['last_total']:
                raise ValueError(f'Engram go {tag} at {inst}, cycle {t}: its last total is dated {d["last_total"]}, not after the go')
            limit = d['last_total'] - CLEAR + extra - d['go_to_core']
            out.append(dict(inst=inst, go=t, next_go_not_before=limit))
            if i + 1 < len(seq) and seq[i + 1][0] < limit:
                n = seq[i + 1]
                bad.append(f'{inst}: {n[1]} go {n[2]} arrives at {n[0]}, {limit - n[0]} too early (limit {limit}, ECQ {"on" if extra else "off"})')
    if dates:
        raise ValueError(f'date of an Engram total without its go: {sorted(dates)[:4]}')
    if bad:
        raise ValueError('the next finish-core go cuts off Engram totals: ' + '; '.join(bad[:4]))
    return out
