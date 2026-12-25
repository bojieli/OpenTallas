#!/usr/bin/env python3
"""CPU priority by flow stage for RUNNING containers (OWNER 12-06: nothing from stage 2/3 delays stage 1).

A container whose LIVE processes are stage-2/3 work (hold repair, timing ECO / STA, merged DRC, GDS packing, LEC) and
no stage-1 work gets a low --cpu-shares (`docker update`, no restart, no quota: on an idle host it still uses every
core). A container this tool lowered gets its old weight back on a later pass once its processes are stage 1 again
(one kit container runs several stages). Decided from the process arguments only, never from names of lane
directories or bind mounts. Dry run unless --apply; --revert restores everything it lowered.
"""
import argparse, json, os, re, subprocess, sys, time
from pathlib import Path

LOW = int(os.environ.get('OT_STAGE_LOW_SHARES', '1024'))     # OWNER 12-08: stage 2/3 get the same CPU priority as builds
HIGH = int(os.environ.get('OT_STAGE_ROUTE_SHARES', '4096'))   # FLEET-LOAD 12-06: a live detail route (the stage-1 product); 0 = off
ROUTE = re.compile(r'^\S*openroad\s.*(detail_route\.tcl|-metrics\s\S*5_2_route)')
STATE = Path(os.environ.get('OT_STAGE_SHARES_STATE', str(Path.home() / '.local/state/ot-stage-shares.json')))
# stage-2/3 work, matched against one process argument line
LATE = [
    ('drc', re.compile(r'(^|/)klayout\s.*(\.lydrc|merged_gds_drc)|witness_parent\.tcl|/merged_net\S*\.py')),
    ('gds', re.compile(r'def2stream\.py')),
    ('lec', re.compile(r'^\S*python3?\s+(-\S+\s+)*\S*/lec\.py\s|^\S*yosys\s.*/lecout/')),
    ('hold/timing', re.compile(r'^\S*openroad\s.*(pregrt_ff_hold|tt_setup_repair|hold_after_tt|eco2_session|timing_common|postcts_gate|grt_policy_ff)\S*\.tcl')),
]
# stage-1 work: any of these in the same container keeps it at normal priority
EARLY = re.compile(r'^\S*openroad\s.*(detail_route|global_route|global_place|detail_place|resize|cts|floorplan|macro_place|io_placement|'
                   r'pdn|tapcell|route|drt|short_scan|fill|final_report)\S*\.(tcl|py)|^\S*openroad\s.*-metrics\s\S*5_2_route|'
                   r'^\S*yosys\s(?!.*/lecout/)')


def classify(name, procs):
    """stage-2/3 kind of a container, or None (stage 1 / unknown: left alone)."""
    if any(EARLY.search(p) for p in procs):
        return None
    if re.match(r'so_\d+_(tt|ff)_', name):
        return 'hold/timing'
    for kind, rx in LATE:
        if any(rx.search(p) for p in procs):
            return kind
    return None


def plan(rows, lowered):
    """rows: [(id, name, shares, procs)]; lowered: {id: previous shares}. -> [(op, id, name, shares, kind)]"""
    out = []
    for cid, name, shares, procs in rows:
        kind = classify(name, procs)
        if kind and 0 < shares < LOW:                    # only raise: die / crit weights and the default stay
            out.append(('lower', cid, name, shares, kind))
        elif not kind and cid in lowered and any(EARLY.search(p) for p in procs):
            out.append(('restore', cid, name, lowered[cid], 'stage1'))
    return out


def route_plan(rows, raised):
    """CPU weight of containers with a live detail route.  Only a container at the default weight (0 / 1024) is raised (die / crit / low
    keep theirs); a raised one goes back when its route has ended."""
    out = []
    for cid, name, shares, procs in rows:
        routing = HIGH > 0 and any(ROUTE.search(p) for p in procs)
        if routing and cid not in raised and shares in (0, 1024):
            out.append(('raise', cid, name, shares, 'detail_route'))
        elif not routing and cid in raised and procs:
            out.append(('unraise', cid, name, raised[cid], 'route ended'))
    return out


def docker(*a):
    return subprocess.run(['docker', *a], capture_output=True, text=True, timeout=180)


def running():
    ids = docker('ps', '-q', '--no-trunc').stdout.split()
    if not ids:
        return []
    rows = []
    fmt = '{{.Id}}\t{{.Name}}\t{{.HostConfig.CpuShares}}'
    for line in docker('inspect', '-f', fmt, *ids).stdout.splitlines():
        cid, name, shares = line.split('\t')
        top = docker('top', cid, '-eo', 'pid,args').stdout.splitlines()[1:]
        rows.append((cid, name.lstrip('/'), int(shares or 0), [t.split(None, 1)[1] for t in top if len(t.split(None, 1)) > 1]))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--revert', action='store_true')
    a = ap.parse_args(argv)
    try:
        lowered = json.loads(STATE.read_text())
    except (OSError, ValueError):
        lowered = {}
    rstate = STATE.with_suffix('.raised.json')
    try:
        raised = json.loads(rstate.read_text())
    except (OSError, ValueError):
        raised = {}
    rows = running()
    live = {r[0] for r in rows}
    raised = {k: v for k, v in raised.items() if k in live}
    lowered = {k: v for k, v in lowered.items() if k in live}
    if a.revert:
        acts = [('restore', r[0], r[1], lowered[r[0]], 'revert') for r in rows if r[0] in lowered]
        acts += [('unraise', r[0], r[1], raised[r[0]], 'revert') for r in rows if r[0] in raised]
    else:
        acts = plan(rows, lowered) + route_plan(rows, raised)
    done = {'lower': 0, 'restore': 0, 'raise': 0, 'unraise': 0}
    for op, cid, name, shares, kind in acts:
        want = LOW if op == 'lower' else HIGH if op == 'raise' else (shares or 1024)   # 0 = never set = weight of 1024
        print(f'{op} {cid[:12]} {name[:40]} {kind} -> {want}')
        if not (a.apply or a.revert):
            continue
        r = docker('update', f'--cpu-shares={want}', cid)
        if r.returncode:
            print(f'  FAILED: {r.stderr.strip()[:200]}')
            continue
        done[op] += 1
        if op == 'lower':
            lowered.setdefault(cid, shares)
        elif op == 'restore':
            lowered.pop(cid, None)
        elif op == 'raise':
            raised.setdefault(cid, shares)
        else:
            raised.pop(cid, None)
    if a.apply or a.revert:
        STATE.parent.mkdir(parents=True, exist_ok=True)
        STATE.write_text(json.dumps(lowered))
        rstate.write_text(json.dumps(raised))
    print(f'{time.strftime("%F %T")} containers={len(rows)} lowered={done["lower"]} restored={done["restore"]} '
          f'held_low={len(lowered)} raised={done["raise"]} held_high={len(raised)} apply={a.apply or a.revert}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
