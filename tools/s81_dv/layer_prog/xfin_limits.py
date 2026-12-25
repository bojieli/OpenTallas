"""prog/xfin_limits.json: how early the next finish-core go may come after a programme, and the check where programmes follow each other.

xfin_go.check covers the goes inside one compiled layer.  The last go of a programme binds the first go of the NEXT one in the same way
(cut-off Engram totals, a hidden late core fault), and no hardware checks it.

All cycles are CTL arrivals at the slice, counted from cycle 0 of the programme (one sequencer job; a layer can be several).  A slice without
a go says so with a reason; a missing slice is an error, never a "none"."""
import hashlib
import json
import math
import re
from pathlib import Path

SCHEMA = 'opentallas.s81_dv.xfin_limits.v1'
FILE, SCHEDULE = 'prog/xfin_limits.json', 'schedule.json'
NO_GO = 'no finish-core go in this slice'
GO_KEYS = ('first_go', 'first_mode', 'last_go', 'last_mode', 'next_go_not_before')
SAME = ('die_v_sha256', 'bound_plan_sha256', 'arrivals_sha256', 'defines')        # equal in all programmes of a chain; leaf waits differ per programme


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def finish_defines(names):
    """the defines that move a finish-core date"""
    return sorted(n for n in names if re.fullmatch(r'OT_S81DV_(XF_(DLV|FLV|RLV)[1-8]|ECQ|EOQ|DLQ)', n))


def document(rows, slices, jobs, issue_of, inputs, layer, schedule, not_lowered=()):
    """rows: xfin_go.check(prog); jobs: [(cycle 0 of the job on the layer's axis, {issue cycles of its V rows, same axis})];
    issue_of(slice, arrival): the issue cycle of a go"""
    if set(inputs) != set(SAME) | {'leaf_waits_sha256'}:
        raise ValueError(f'inputs {sorted(inputs)}')
    out = [{s: dict(none=NO_GO) for s in sorted(slices)} for _ in jobs]
    for r in sorted(rows, key=lambda r: r['go']):
        at = [k for k, (_, issues) in enumerate(jobs) if issue_of(r['inst'], r['go']) in issues]
        if len(at) != 1:
            raise ValueError(f'finish-core go at {r["inst"]}, cycle {r["go"]}: issued by {len(at)} jobs, one expected')
        t0, s = jobs[at[0]][0], out[at[0]]
        go = math.floor(r['go']) - t0               # the unbound die has half-cycle links: a go early, a limit late
        new = dict(first_go=go, first_mode=r['mode'], last_go=go, last_mode=r['mode'], next_go_not_before=math.ceil(r['next_go_not_before']) - t0)
        old = s[r['inst']]
        s[r['inst']] = new if 'none' in old else dict(new, first_go=old['first_go'], first_mode=old['first_mode'],
                                                      next_go_not_before=max(new['next_go_not_before'], old['next_go_not_before']))
    return dict(schema=SCHEMA, layer=layer, prog_sha=sha256(schedule), inputs=inputs, not_lowered=sorted(not_lowered),
                programmes=[dict(index=k, count=len(jobs), layer_cycle0=t0, slices=out[k]) for k, (t0, _) in enumerate(jobs)])


def load(out):
    """[(name, inputs, slices)] of the programmes of one compiled layer; stops on an old or incomplete file"""
    out = Path(out)
    d = json.loads((out / FILE).read_text())
    if d.get('schema') != SCHEMA:
        raise ValueError(f'{out / FILE}: schema {d.get("schema")!r}, {SCHEMA} expected')
    if d.get('prog_sha') != sha256(out / SCHEDULE):
        raise ValueError(f'{out / FILE} was made for another {SCHEDULE}')
    if d['not_lowered']:
        raise ValueError(f'{out}: {", ".join(d["not_lowered"])} is not in the programme, so its last finish-core go is not known')
    progs = d['programmes']
    if not progs or [(p['index'], p['count']) for p in progs] != [(k, len(progs)) for k in range(len(progs))]:
        raise ValueError(f'{out / FILE}: programmes missing')
    for p in progs:
        for s, v in p['slices'].items():
            if not isinstance(v, dict) or not (set(v) == {'none'} and isinstance(v['none'], str) and v['none'].strip()
                    or set(v) == set(GO_KEYS) and all(type(v[k]) is int for k in ('first_go', 'last_go', 'next_go_not_before'))
                    and v['first_go'] <= v['last_go'] < v['next_go_not_before']):
                raise ValueError(f'{out / FILE}, programme {p["index"]}, {s}: neither a go with its limit nor a reason why there is none')
    return [(f'{out.name} {d["layer"]} programme {p["index"] + 1}/{p["count"]}', d['inputs'], p['slices']) for p in progs]


def check_chain(programmes, offsets):
    """programmes: entries of load() in the order they run; offsets[k]: EARLIEST start of programme k + 1 minus start of programme k (not the
    priced or usual one), None = unknown.  Raises ValueError on a go that can come too early; returns the limits after the last programme,
    counted from its cycle 0.  A programme without a go hands the older limit on."""
    if len(offsets) != len(programmes) - 1:
        raise ValueError(f'{len(programmes)} programmes need {len(programmes) - 1} offsets, {len(offsets)} given')
    limit = {}
    for k, (name, inputs, slices) in enumerate(programmes):
        if k:
            before, inputs0, slices0 = programmes[k - 1]
            off = offsets[k - 1]
            if type(off) is not int:
                raise ValueError(f'{name}: earliest start unknown')
            bad = [f for f in SAME if f not in inputs or inputs[f] != inputs0.get(f)]
            if bad:
                raise ValueError(f'{before} and {name} were compiled with different {", ".join(bad)}')
            if set(slices) != set(slices0):
                raise ValueError(f'{before} and {name}: slices {sorted(set(slices) ^ set(slices0))} are in one file only')
            limit = {s: (t - off, of) for s, (t, of) in limit.items()}
        for s, v in sorted(slices.items()):
            if 'none' in v:
                continue
            t, of = limit.get(s, (None, None))
            if t is not None and v['first_go'] < t:
                raise ValueError(f'{name}, {s}: first {v["first_mode"]} go at {v["first_go"]} can come {t - v["first_go"]} cycles too early after '
                                 f'the last finish-core go of {of} (limit {t})')
            limit[s] = v['next_go_not_before'], name           # later than this go (load), so later than the older limit too
    return {s: t for s, (t, _) in limit.items()}
