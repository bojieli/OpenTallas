#!/usr/bin/env python3
"""RD-SVC-LO-RS link slicing dates in lower_svc (OT_SVC_DN_SL / OT_SVC_RO_SL).  The job is a frame-shape stand-in (no
fixtures): the schedule reads only the frame lengths.  N = 1 is pinned to the dates of the unsliced schedule."""
import collections
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
for _k in ('OT_SVC_DN_SL', 'OT_SVC_RO_SL'):
    os.environ.pop(_k, None)
import lower_svc as L  # noqa: E402


def job(T=128):
    j = L.Job.__new__(L.Job)
    j.T, j.tag, j.mutant, j.pio_extra, j.allq, j.so = T, 0, None, 0, True, True
    j.hs, j.npass, j.cycles = 8, 2, None
    j.timing_profile, j.compressed = 'closing_allq_stages2', False      # the 8-head stage-set calendar
    j.timing = L.SERVICE_TIMING[j.timing_profile]
    fr = [('CFG', [0]), ('OWN_ROW', [0] * 17), ('WIN_LOAD', [0]), ('SOT', [0] * 3)]
    j.fpass = {}
    for k in range(2):
        sfx = '' if k == 0 else f'.{k}'
        pf = [(f'ATTN_Q{k}', [0] * 129), ('SMJ' + sfx, [0] * 3), ('GO' + sfx, None)]
        for nm, _ in pf:
            j.fpass[nm] = (k, k)
        fr += pf
    fr += [('SMJ_SO', [0] * 6)] + [(f'SMJ_OP{i}', [0] * 33) for i in range(16)]
    j.frames = fr
    return j


def run(dn, ro):
    """the 8-head stage-set calendar; the module's stage dates and link slicing are put back (other tests share it)"""
    stages = L.SVC_STAGES
    L.set_stage_dates(2)
    try:
        L.set_link_slicing(dn, ro)
        return job().schedule(1000, 1000, 1000, 40, 40)
    finally:
        L.set_stage_dates(stages)
        L.set_link_slicing(1, 1)


def check(s, dn, ro):
    cyc = [c for c, _ in s['words']]
    gap = min(b - a for a, b in zip(cyc, cyc[1:]))
    assert gap >= dn, (dn, ro, gap)
    for p in s['passes']:
        assert p['pv_last'] - p['pv_first'] == (p['npv'] - 1) * ro
    assert s['done'] == s['passes'][-1]['pv_last'] + L.JD_LAT


def test_off_and_on():
    base = run(1, 1)
    check(base, 1, 1)
    assert L.p_link_extra(33, 8) == 0
    for dn, ro in ((4, 1), (4, 4), (2, 2), (8, 8)):
        s = run(dn, ro)
        check(s, dn, ro)
        assert s['done'] > base['done']
        a, b = s['passes'][0], base['passes'][0]
        L.set_link_slicing(dn, ro)
        extra = L.p_link_extra(33, 8)
        L.set_link_slicing(1, 1)
        assert (a['po'] - a['pio']) - (b['po'] - b['pio']) == extra > 0
    L.set_link_slicing(1, 1)


def test_sot_booking_pw1():
    """the booking dates everything relative to the entry pin edge of SOT payload word 1 (third SOT word): it must be
    the edge the programme really sends that word on (16-slice golden, DN=4: +2 gave UPF faults)"""
    for dn in (1, 2, 4):
        stages = L.SVC_STAGES
        L.set_stage_dates(2)
        try:
            L.set_link_slicing(dn, 1)
            j = job()
            j.owner = 0x40000
            s = j.schedule(1000, 1000, 1000, 40, 40)
            assert L.sot_booking_for(j, s)['pw1'] == s['frame_words']['SOT'][2][0], dn
        finally:
            L.set_stage_dates(stages)
            L.set_link_slicing(1, 1)


def test_dated_reference_not_stretched_twice():
    """a lane table that moves nothing: the reference dated_schedule checks against must equal the programme (with
    OT_SVC_RO_SL it sat RO + 2 later, so every dated sliced programme was refused)"""
    seen = {}
    real = L.svc_cycles.check_schedule
    L.svc_cycles.check_schedule = lambda table, ref, got: seen.update(ref=ref, got=got)
    stages = L.SVC_STAGES
    L.set_stage_dates(2)
    try:
        for dn, ro in ((1, 1), (4, 1), (4, 4)):
            L.set_link_slicing(dn, ro)
            j = job()
            j.cycles = dict(adds=collections.defaultdict(int))
            j.cycles_table = None
            L.dated_schedule(j, 1000, 1000, 1000, 40, 40)
            assert [p['pv'] for p in seen['ref']] == [p['pv'] for p in seen['got']], (dn, ro)
    finally:
        L.svc_cycles.check_schedule = real
        L.set_stage_dates(stages)
        L.set_link_slicing(1, 1)


def test_bad_values():
    for dn, ro in ((9, 1), (2, 4)):
        try:
            L.set_link_slicing(dn, ro)
        except ValueError:
            continue
        raise AssertionError((dn, ro))
    L.set_link_slicing(1, 1)


def table():
    base = run(1, 1)
    for dn, ro in ((1, 1), (4, 1), (4, 4), (2, 2)):
        s = run(dn, ro)
        d = lambda r: r['done'] - 1000
        print(f"DN={dn} RO={ro} job_cycles={d(s)} ratio={d(s) / d(base):.2f} go0={s['passes'][0]['go'] - 1000} "
              f"pio_po={s['passes'][0]['po'] - s['passes'][0]['pio']} drain={s['passes'][0]['pv_last'] - s['passes'][0]['pv_first']}")
    L.set_link_slicing(1, 1)


if __name__ == '__main__':
    test_off_and_on(); test_sot_booking_pw1(); test_dated_reference_not_stretched_twice(); test_bad_values(); table(); print('PASS')
