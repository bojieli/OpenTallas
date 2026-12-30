"""Stop: a finish-core go must not cut off the totals of the Engram job before it, nor hide a late fault of the job before it.

A go (CTL target 1, NORM or ENG) clears the ENG collector of ot_s81dv_norm.  Totals that have not left by then are lost, without a fault bit
(ot_s81dv_norm.sv, 'rf <= 0' on go_c), so this check is the only guard.  It stops, it does not warn.

Rule (16 real finish cores on the ring, all go distances 521..548, lane SVC-RTL 12-25), both dates at the finish core:
    next go >= last_total - 4, plus 1 with OT_S81DV_ECQ
last_total = the last total of the core WITHOUT options.  XF_DLV, RLV and EOQ delay the totals and the clear alike, so the rule keeps this
date with them; ECQ delays the totals only.
OT_S81DV_EJQ (registered ENG inject) delays the totals by 2 and a go clears its two stages: both rules take 2 more.  The go boundary with
EJQ is not measured; 2 is the added depth of the totals, applied to the late-fault rule too (only stricter).

Late fault (lane XS4-RTL 12-25): a go also hides faults of the job before it that are still on their way out of the cores; the stages
OT_S81DV_XF_FLV<n> make that way n cycles longer.  A fault that rises with the last result comes out only if (same dates as above, last result
= last total or rstd)
    next go >= last_result - 2 + (DLV - 1) + DLQ + FLV, plus 1 with OT_S81DV_ECQ after an ENG go.
Measured in the bench of the 16 finish cores (fault raised at the last result; one cycle earlier the fault is gone for good).  RLV and EOQ sit
behind the cores and do not count.  This is later than the rule for the totals.  Measured after a
NORM go too, with rstd as the last result; the check takes the compiler's own rstd date for it (last NORMR of the norm + the XFIN dates).

The step that schedules an ENG go states the date: prog.eng_totals.append(dict(inst=<slice>, go=<CTL arrival of the go>,
go_to_core=<edges from the CTL arrival to the core>, last_total=<cycle>)).  An ENG go without such a date is refused, never passed."""
import json
import os
import re
from pathlib import Path

from .slice_source import bind_defines, bound_defines_by_slice

CLEAR = 4               # the last total may still be this many cycles away when the next go arrives (measured, without options)
ECQ = 'OT_S81DV_ECQ'
EJQ = 'OT_S81DV_EJQ'
LAST_CORE = 2           # a core's last result leaves it this many cycles before the last total / rstd (measured, DLV 1)
LATE = 'the next finish-core go hides a late core fault: '
NORM_SPAN = 256         # the 16 slices' NORMRs of one norm lie within this many cycles of a slice's go


def go_mode(payload):
    """None = no finish-core go, else 'ENG' / 'NORM' (dv_layer_compile.ctl_payload / xfin_go)"""
    if payload >> 16 & 0x1F != 1:
        return None
    return 'ENG' if payload >> (26 + 32) & 1 else 'NORM'


def defined():
    """bare names from any place that can set one: the define list, the selected manifest, a plan row.  One slice is enough: all share the ring dates"""
    got = set(bind_defines())
    for row in bound_defines_by_slice().values():
        got |= set(row)
    root, manifest = os.environ.get('OT_S81_SELECTED_SOURCE_ROOT'), os.environ.get('OT_S81_SELECTED_ASBUILT_MANIFEST')
    if root and manifest:
        got |= set(json.loads((Path(root) / manifest).read_text()).get('defines', []))
    return {d.removeprefix('-D').removeprefix('+define+').split('=')[0] for d in got}


def stages(family, names):
    """the largest <n> of OT_S81DV_XF_<family><n>, 0 = not set (slice_source refuses values that differ between the slices)"""
    return max([int(m[1]) for n in names if (m := re.fullmatch(f'OT_S81DV_XF_{family}([1-8])', n))], default=0)


def norm_rstd(prog, tag, go):
    """rstd without options of the norm whose go arrives at that cycle: its last NORMR over all slices + the compiler's dates; None = no NORMR"""
    import dv_layer_compile as D
    name = str(tag).split('.XFIN_GO')[0] + '.NORMR.'
    last = [e['cycle'] for e in prog.events if e.get('kind') == 'CTL' and e.get('dir') == 'in' and str(e.get('tag')).startswith(name)
            and abs(e['cycle'] - go) <= NORM_SPAN]
    return max(last) + D.BEAT['go_to_partial_normr'] + D.XFIN['dl'] + D.XFIN['collector'] + D.XFIN['last_partial_to_rstd'] if last else None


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
    """raise ValueError on a violation or a missing date; returns one row per go (mode ENG / NORM): the last one of a slice binds the next programme too"""
    dates = {(d['inst'], d['go']): d for d in getattr(prog, 'eng_totals', [])}
    seqs = goes(prog)
    names = defined()
    flv = stages('FLV', names)
    core = -LAST_CORE + max(stages('DLV', names), 1) - 1 + ('OT_S81DV_DLQ' in names) + flv     # last result -> first go that hides none of its faults
    if dates and not any(m == 'ENG' for s in seqs.values() for _, m, _ in s):
        raise ValueError(f'date of an Engram total without its go: {sorted(dates)[:4]}')
    extra = int(ECQ in names) + 2 * (EJQ in names)
    out, bad, late = [], [], []
    for inst, seq in sorted(seqs.items()):
        for (t, mode, tag), n in zip(seq, seq[1:] + [None]):
            limit = None
            if mode == 'NORM':
                rstd = norm_rstd(prog, tag, t)
                if rstd is None:
                    raise ValueError(f'norm go {tag} at {inst}, cycle {t}: no NORMR near it, so the date of its last core fault is not known')
                hide = rstd + core                  # the way from the CTL arrival to the core only makes the go later
            else:
                d = dates.pop((inst, t), None)
                if d is None:
                    raise ValueError(f'Engram go {tag} at {inst}, cycle {t}: no date of its last total (prog.eng_totals), so the next go cannot be checked')
                if not t + d['go_to_core'] < d['last_total']:
                    raise ValueError(f'Engram go {tag} at {inst}, cycle {t}: its last total is dated {d["last_total"]}, not after the go')
                limit = d['last_total'] - CLEAR + extra - d['go_to_core']
                hide = d['last_total'] + core + extra - d['go_to_core']
            out.append(dict(inst=inst, go=t, mode=mode, next_go_not_before=max(limit or hide, hide)))
            if n is None:
                continue
            if limit is not None and n[0] < limit:
                bad.append(f'{inst}: {n[1]} go {n[2]} arrives at {n[0]}, {limit - n[0]} too early (limit {limit}, ECQ {"on" if ECQ in names else "off"}{", EJQ on" if EJQ in names else ""})')
            elif n[0] < hide:
                late.append(f'{inst}: {n[1]} go {n[2]} arrives at {n[0]}, {hide - n[0]} too early after {dict(ENG="Engram", NORM="norm")[mode]} go {tag} (limit {hide})')
    if dates:
        raise ValueError(f'date of an Engram total without its go: {sorted(dates)[:4]}')
    if bad:
        raise ValueError('the next finish-core go cuts off Engram totals: ' + '; '.join(bad[:4]))
    if late:
        raise ValueError(LATE + '; '.join(late[:4]))
    return out
