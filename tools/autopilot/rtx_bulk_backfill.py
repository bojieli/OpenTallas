#!/usr/bin/env python3
"""TOOLFIX-K one-off: units exported BEFORE the bulk_pending rule (c1x, t72 ...) are `done` on the hub without `bulk_pending`, so they are not in pending_rtx.json and the rtx pull
answers "already in rtx INDEX" for them for ever, although part of their bulk never landed.  Two steps, both DRY unless --write is given:

  1. on the ARCHIVE HOST (reads the ledger copy and the rtx store, writes nothing):
       python3 -I rtx_bulk_backfill.py scan --ledger LEDGER.json [--rtx-root ROOT] > scan.json
     -> {"<die>/<unit>": [bulk files not in the unit dir (and not recorded finished)]} for every `done` unit that has file shas.
  2. on the HUB (takes drain.lock; prints what it would do; --write sets u['bulk_pending'], keeps a ledger backup, rewrites ledger.json and pending_rtx.json through save_ledger):
       python3 -I rtx_bulk_backfill.py apply --scan scan.json [--state DIR] [--write]
     Only units that are `done`, have no bulk_pending, and whose listed names are files of the unit are touched.  The next pull resumes them (resumable, bounded).

Reads like auto_export.py: ledger units have key '<host>:<odb path>', and u['die'] / u['unit'] name the rtx dir; the shas are the hub's."""
import argparse
import fcntl
import json
import os
import shutil
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE  # noqa: E402


def scan(ledger, rtx_root):
    out = {}
    for key, u in sorted((ledger.get('units') or {}).items()):
        if u.get('state') != 'done' or u.get('bulk_pending') or not (u.get('shas') and u.get('unit') and u.get('die')):
            continue
        dest = os.path.join(rtx_root, u['die'], u['unit'])
        if not os.path.isdir(dest):
            continue
        soft = set(u.get('kit_binding_files') or ())
        left = [f for d, f in u.get('files') or () if AE.is_bulk(f) and not AE.bulk_file_done(dest, f, None if f in soft else u['shas'].get(f))]
        if left:
            out['%s/%s' % (u['die'], u['unit'])] = left
    return out


def apply(state, scanned, write=False):
    """-> [(die/unit, names, applied?)]; --write needs the drain lock (a running drain: nothing is written, say so)"""
    AE.STATE = state
    lock = open(os.path.join(state, 'drain.lock'), 'w')
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        raise SystemExit('a drain holds %s/drain.lock: retry after it ends' % state)
    L = AE.load_ledger()
    by_name = {'%s/%s' % (u.get('die'), u.get('unit')): u for u in (L.get('units') or {}).values()}
    rows = []
    for name, names in sorted(scanned.items()):
        u = by_name.get(name)
        have = {f for d, f in (u or {}).get('files') or ()}
        ok = bool(u) and u.get('state') == 'done' and not u.get('bulk_pending') and bool(names) and set(names) <= have
        rows.append((name, names, ok))
        if ok and write:
            u['bulk_pending'] = list(names)
    if write and any(r[2] for r in rows):
        p = os.path.join(state, 'ledger.json')
        shutil.copy(p, '%s.bak-bulk-%d' % (p, int(time.time())))
        AE.save_ledger(L)
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('scan')
    s.add_argument('--ledger', required=True)
    s.add_argument('--rtx-root', default=AE.RTX_ROOT)
    a_ = sub.add_parser('apply')
    a_.add_argument('--scan', required=True)
    a_.add_argument('--state', default=AE.STATE)
    a_.add_argument('--write', action='store_true')
    a = ap.parse_args(argv)
    if a.cmd == 'scan':
        with open(a.ledger) as f:
            print(json.dumps(scan(json.load(f), a.rtx_root), indent=1, sort_keys=True))
        return 0
    with open(a.scan) as f:
        scanned = json.load(f)
    rows = apply(a.state, scanned, a.write)
    for name, names, ok in rows:
        print('%s %s: %s' % (('SET' if a.write else 'WOULD SET') if ok else 'SKIP', name, ', '.join(names)))
    print('%d unit(s); %s' % (sum(1 for r in rows if r[2]), 'written' if a.write else 'dry run, nothing written (--write to apply)'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
