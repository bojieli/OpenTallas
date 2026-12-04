#!/usr/bin/env python3
"""exact_asbuilt.py (AUTOLOOP, DIECOMP v1.4: lag is MEASURED, not predicted): the as-built layer of exact_check.

A cut that changes cycles is exact only against the die lag.json READ BACK from the re-bound die (exact.x_measured_lag,
written by the family's rebind step in x_prepare, before its consumers; schema diecomp.lag.v1, tools/diecomp/kv_lag.py
readback), or when the adapter declares x_asbuilt.leaf_internal (the stage is inside the leaf: no die lane moves).
  neither                      -> one UNOBSERVED cell per lag entry (PREDICTED-LAG): CHECK-BLIND at best, never PASS
  read-back absent / unusable  -> FAIL (declared but not written, labels that disagree with the ages, another request)
  a requested lane unmoved     -> FAIL
  every lane that MOVED, requested or not, needs its own must-fail mutation, else its cell is UNOBSERVED.  Counted:
    exact.mutations[] with x_lane == lane (or a name ending ":<lane>") whose run FAILED,
    a bench log line "MOVED_LANE <lane> FAIL", or exact.x_lane_mutation (argv with {lane}) run here and failing.
The record read is copied to OUT/measured_lag.json."""
import re
import shutil
from pathlib import Path

import cutreq as C

PREDICTED = 'PREDICTED-LAG (no as-built read-back from a re-bound die)'


def cell(entry, member, consumer, seen):
    return dict(entry=entry, member=member, consumer=consumer, fed=True, observed_by=seen, status='OBSERVED' if seen else 'UNOBSERVED')


def judge(ctx, lags, layers, muts, run_bench):
    """-> (layer dict, coverage cells)"""
    changing = sorted(s for s, v in lags.items() if v['delta_cycles'] or v['rate'] > 1 or v['access_cycles'] > 1)
    leaf = C.leaf_internal(ctx.resp)
    where = ctx.exact.get('x_measured_lag')
    if leaf and not where:
        return dict(verdict='PASS', errors=[], mode='leaf-internal', leaf_internal=leaf), []
    if not where:
        return (dict(verdict='PASS', errors=[], mode='predicted' if changing else 'no-cycle-change'),
                [cell(s, '*', PREDICTED, []) for s in changing])
    path = Path(ctx.path(where))
    try:
        req_lag = ctx.exact.get('lag_table')
        m = C.read_measured_lag(path, ctx.resp.get('die'), Path(ctx.path(req_lag)) if req_lag else None)
    except C.CutError as e:
        return dict(verdict='FAIL', errors=['READBACK: %s' % str(e)[:600]], mode='bad'), []
    shutil.copyfile(path, Path(ctx.out) / 'measured_lag.json')
    moved, requested = m['moved'], set(m['requested'])
    requested |= {str(x) for r in ctx.resp.get('results', []) if r.get('status') in ('APPLIED', 'WIDENED') for x in r.get('x_lanes', [])}
    errs = ['REQUESTED-NOT-MOVED: lane %s did not move in the re-bound die' % x for x in sorted(requested) if x not in moved]
    seen = {x: [] for x in moved}
    for spec in ctx.exact.get('mutations') or []:
        for lane in moved:
            if str(spec.get('x_lane', '')) == lane or spec.get('name', '').endswith(':' + lane):
                if any(r.get('name') == spec['name'] and r.get('verdict') == 'FAIL' for r in muts):
                    seen[lane].append('mutation ' + spec['name'])
    logs = [r.get('log') for r in list(muts) + list((layers.get('bench') or {}).get('runs') or [])]
    for f in sorted({str(x) for x in logs if x}):
        if Path(f).is_file():
            for lane, v in re.findall(r'^MOVED_LANE (\S+) (\S+)', Path(f).read_text(errors='replace'), re.M):
                if v == 'FAIL' and lane in seen:
                    seen[lane].append('log ' + Path(f).name)
    template = ctx.exact.get('x_lane_mutation')
    for lane in sorted(moved):
        if not seen[lane] and template:
            if run_bench(ctx, 'lane-mutation:%s' % lane, [str(a).replace('{lane}', lane) for a in template])['verdict'] == 'FAIL':
                seen[lane].append('x_lane_mutation')
    cells = [cell('asbuilt', lane, 'lane-mutation' + ('' if lane in requested else ' (moved, not requested)'), seen[lane])
             for lane in sorted(moved)]
    return dict(verdict='FAIL' if errs else 'PASS', errors=errs, mode='measured', moved=moved, requested=sorted(requested),
                source=m['source']), cells
