#!/usr/bin/env python3
"""u_vq across the jobs of one die (XS4-RTL 2026-12-26).

u_vq of a leaf holds one mode / index register and reads it while it sends a vector.  A command that comes too early is not reported by
the hardware and gives wrong words.  dv_layer_compile checks the distance inside a layer and writes per leaf, in schedule.json
vq_mode.edges, the edge of the first command (`first`) and the edge from which the next one may come (`free`, null = not known), both on
the time line of the layer BEFORE the rows are rebased to their first issue (prog/calendar.json job layer_issue0, negative when off-path
rows come before the layer entry).  record() shifts them onto the time line of the native rows.  Here the layers are joined: every job of a booking is placed at its real start, and on each leaf of a
die the first command of a job has to come at `free` of every earlier job or later.

A date that is missing is a gap, never "no conflict".  Only the booked jobs are compared: a job that is not booked is reported as a
missing stage position by pipeline_boot.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


def _listed(directory, rel, files):
    """content of an output of the layer, checked against its manifest"""
    raw = (Path(directory) / rel).read_bytes()
    if hashlib.sha256(raw).hexdigest() != files[rel]:
        raise _Differs(rel)
    return json.loads(raw)


class _Differs(Exception):
    pass


def record(directory, native_job_count):
    """(per leaf edges, None) of a compiled layer, or (None, what is missing)"""
    name = 'schedule.json'
    try:
        files = json.loads((Path(directory) / 'manifest.json').read_text())['files']
        vq = _listed(directory, name, files).get('vq_mode')
        name = 'prog/calendar.json'
        cal = _listed(directory, name, files)
    except _Differs as exc:
        return None, f'{exc} differs from the manifest'
    except (OSError, KeyError, TypeError, ValueError, AttributeError) as exc:
        return None, f'{name} not readable or not in the manifest ({type(exc).__name__})'
    if native_job_count != 1:
        return None, 'the edges belong to the whole layer, not to one job of a split layer'
    if not isinstance(vq, dict) or not isinstance(vq.get('edges'), dict) or vq.get('leaves') != len(vq['edges']):
        return None, 'schedule.json has no complete vq_mode.edges (compiled before the u_vq record?)'
    if vq.get('norms_without_date') != []:
        return None, f'norms without a date: {vq.get("norms_without_date")}'
    for leaf, e in vq['edges'].items():
        if not isinstance(e, dict) or type(e.get('first')) is not int or type(e.get('free')) is not int or e['free'] <= e['first']:
            return None, f'{leaf}: first and free edge {e}'
    try:
        t0 = cal['job'][0]['layer_issue0']
    except (KeyError, IndexError, TypeError):
        t0 = None
    if type(t0) is not int:
        return None, 'prog/calendar.json job has no layer_issue0'
    return {leaf: dict(e, first=e['first'] - t0, free=e['free'] - t0) for leaf, e in vq['edges'].items()}, None


def check(jobs):
    """jobs [dict(job=, resource=, clock=, start=, edges=, missing=)], start = edge of native row edge 0 on the counter of the die"""
    gaps = [dict(cause='u_vq_edges_of_a_layer_unknown', job=j['job'], resource=list(j['resource']), detail=j['missing'])
            for j in jobs if j['edges'] is None]
    dies = {}
    for j in jobs:
        if j['edges'] is not None:
            dies.setdefault(tuple(j['resource']), []).append(j)
    for resource, js in sorted(dies.items()):
        if len({j['clock'] for j in js}) > 1:               # edges of different counters cannot be compared
            gaps.append(dict(cause='u_vq_jobs_of_a_die_on_different_clocks', resource=list(resource), jobs=[j['job'] for j in js]))
            continue
        leaves = {}
        for j in js:
            for leaf, e in j['edges'].items():
                leaves.setdefault(leaf, []).append((j['start'] + e['first'], j['start'] + e['free'], j['job']))
        bad = []
        for leaf, v in sorted(leaves.items()):
            v.sort()
            free, owner = v[0][1], v[0][2]
            for first, until, job in v[1:]:
                if first < free:
                    bad.append(dict(leaf=leaf, job=job, first=first, free=free, previous_job=owner))
                if until > free:
                    free, owner = until, job
        if bad:
            gaps.append(dict(cause='u_vq_mode_set_while_the_layer_before_is_sent', resource=list(resource), conflicts=len(bad), first=bad[0]))
    return gaps
