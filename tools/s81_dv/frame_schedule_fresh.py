#!/usr/bin/env python3
"""frame_schedule_fresh.py -- S81-CALVIEW 12-03: source-pin freshness of every committed column frame schedule.

A frame schedule (schema opentallas.s81.frame_schedule.v1) records the SHA-256 of every source it was extracted from, and
its consumer (frame_return_plan.plan_phase) refuses one whose sources moved.  Nothing ran that comparison on the committed
files: col_h9 / col_h10 / the qbank pin-cycle twin stayed stale from 11-11 to 12-03 and `frame_bench.py gen` refused them.
This is the same comparison as an automatic check over the committed set:

  current   every committed schedule under ROOTS, unless listed as a snapshot: every recorded source hash == the tree
  snapshot  a dated record of an older source revision (frame_schedule_snapshots.json: file sha256 + why).  It is not
            re-hashed against the tree, but its own bytes must not change, and its consumer still refuses it while stale
  required  REQUIRED must exist and must be current (they are the compiler's default calendars and the pin-cycle twin)

Run-record copies under results/token_pass and results/rtl are outputs of single runs, outside ROOTS.

usage: frame_schedule_fresh.py [--repo DIR]      exit 1 on any finding
"""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = 'opentallas.s81.frame_schedule.v1'
ROOTS = ('results/arch', 'physical/die_plan/s81')
SNAPSHOTS = 'tools/s81_dv/frame_schedule_snapshots.json'
REQUIRED = ('results/arch/s81_dv_1016/frame_l4_cluster/compiler/col_h9_schedule.json',
            'results/arch/s81_dv_1016/frame_l4_cluster/compiler/col_h10_schedule.json',
            'results/arch/s81_slice4_pincycles_1111/qbpc/col_h9_schedule.json')


def sha(path):
    p = Path(path)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None


def stale_sources(schedule, root):
    """[(source, recorded, now or None)] of one loaded schedule against the tree at root"""
    out = []
    for f, h in sorted(schedule['source_sha256'].items()):
        now = sha(Path(root) / f)
        if now != h:
            out.append((f, h, now))
    return out


def discover(root):
    """{repo-relative path: loaded schedule} under ROOTS"""
    out = {}
    for top in ROOTS:
        for d, dirs, files in os.walk(Path(root) / top):
            for f in files:
                if not (f.endswith('.json') and 'schedule' in f):
                    continue
                p = Path(d) / f
                raw = p.read_bytes()
                if SCHEMA.encode() not in raw:
                    continue
                j = json.loads(raw)
                if isinstance(j, dict) and j.get('schema') == SCHEMA:
                    out[p.relative_to(root).as_posix()] = j
    return out


def check(root=ROOT, snapshots=None):
    """-> [finding]"""
    root = Path(root)
    snap = json.loads((root / SNAPSHOTS).read_text())['snapshots'] if snapshots is None else snapshots
    found = discover(root)
    bad = [f'{r}: required current schedule is missing' for r in REQUIRED if r not in found]
    bad += [f'{r}: a required current schedule cannot be listed as a snapshot' for r in REQUIRED if r in snap]
    for rel, j in sorted(found.items()):
        if rel in snap:
            if sha(root / rel) != snap[rel]['sha256']:
                bad.append(f'{rel}: listed snapshot changed (its recorded file sha256 differs): re-extract it and drop the '
                           'snapshot entry, or restore it')
            continue
        st = stale_sources(j, root)
        if st:
            bad.append(f'{rel}: {len(st)} of {len(j["source_sha256"])} recorded source hashes differ from the tree: '
                       + ', '.join(f'{f} ({h[:12]} -> {str(n)[:12]})' for f, h, n in st[:6])
                       + ' ; re-extract (tools/s81_dv/frame_schedule.py SPEC --out FILE) and review the content diff')
    return bad


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--repo', default=str(ROOT))
    a = ap.parse_args(argv)
    bad = check(a.repo)
    for b in bad:
        print('FAIL S81-FRAME-SCHEDULE-FRESH', b)
    if not bad:
        n = len(discover(Path(a.repo)))
        s = len(json.loads((Path(a.repo) / SNAPSHOTS).read_text())['snapshots'])
        print(f'PASS S81-FRAME-SCHEDULE-FRESH {n} committed schedules ({s} listed snapshots)')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
