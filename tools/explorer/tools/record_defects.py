#!/usr/bin/env python3
"""record_defects: which exported records carry a known defect, from the count's own lists on the hub (read only; prints JSON).

    ssh <hub> python3 -I - < record_defects.py > <explorer state>/record_defects.json

Sources: COUNT-DO-NOT-COUNT.tsv HOLD rows marked KNOWN-DEFECT[<class>] (matched to INDEX records the way the count matches them,
count_hourly.dnc_held_units, plus rtx-pro export directories) and COUNT-REVOKED.tsv (revoked routed databases).  The explorer shows
them as a field of the record; nothing is hidden or rewritten."""
import json
import os
import pathlib
import re
import sys
import tempfile
import time

KD = re.compile(r'KNOWN-DEFECT\[([^\]]+)\]:?\s*(.*)', re.S)


def defects(coord, index_tsv, held_units, revoked):
    """held_units(coord_dir, index_lines) -> record ids held; revoked = set of ODB sha256.  -> {'<die>/<unit>': dict}"""
    lines = (index_tsv or '').splitlines()[1:]
    rows = [ln.split('\t') for ln in lines]
    rows = [f for f in rows if len(f) > 7 and (f[5] or f[4]).count('/') > 1]
    unit = lambda f: '%s/%s' % (f[0], (f[5] or f[4]).split('/')[-2])
    by_class = {}
    try:
        tsv = (pathlib.Path(coord) / 'lanes' / 'COUNT-DO-NOT-COUNT.tsv').read_text().splitlines()
    except OSError:
        tsv = []
    for ln in tsv:
        f = ln.split('\t')
        if ln.startswith('#') or len(f) < 3 or f[1].strip() != 'HOLD':
            continue
        m = KD.search(f[2])
        if m:
            by_class.setdefault(m[1], []).append((ln, f[0].strip(), m[2].split(' | ')[0][:300]))
    out = {}

    def add(f, cls, text):
        e = out.setdefault(unit(f), dict(die=f[0], element=f[1], kind=f[2], record=f[3], odb_sha256=f[7], defects=[]))
        if all(d['class'] != cls for d in e['defects']):
            e['defects'].append(dict({'class': cls, 'text': text}))
    for cls, held in by_class.items():
        with tempfile.TemporaryDirectory() as tmp:
            (pathlib.Path(tmp) / 'lanes').mkdir()
            (pathlib.Path(tmp) / 'lanes' / 'COUNT-DO-NOT-COUNT.tsv').write_text(''.join(h[0] + '\n' for h in held))
            os.symlink(os.path.join(os.path.abspath(coord), 'signed-store'), os.path.join(tmp, 'signed-store'))
            # an INDEX:<die>/<element>/ merged-DRC hold resolves to records only through the verdict ledger
            os.symlink(os.path.join(os.path.abspath(coord), 'lanes', 'MERGED-DRC.tsv'), os.path.join(tmp, 'lanes', 'MERGED-DRC.tsv'))
            ids = held_units(pathlib.Path(tmp), lines)
        dirs = {d.split(':', 1)[1].rstrip('/'): t for _, d, t in held if d.startswith('rtx-pro:')}
        for f in rows:
            here = os.path.dirname(f[5]) if len(f) > 5 and f[5] else ''
            if f[3] in ids or here in dirs:
                add(f, cls, dirs.get(here) or held[0][2])
    # COORD 12-03: a record left pending because its merged-DRC PASS judged another core build leaves the count: say so
    gate = getattr(sys.modules.get(getattr(held_units, '__module__', '') or ''), 'merged_drc_gate', None)
    ledger = pathlib.Path(coord) / 'lanes' / 'MERGED-DRC.tsv'
    pending = gate.voided_pending(ledger) if gate is not None and hasattr(gate, 'voided_pending') else set()
    for f in rows:
        if f[7] in pending or (f[3] and f[3] in pending):
            add(f, 'C-MERGED-DRC', 'merged DRC pending: its PASS judged another core build than the bound view was cut from '
                '(lanes/MERGED-DRC.tsv NONEXACT row); not counted')
    for f in rows:
        if f[7] in revoked:
            add(f, 'REVOKED', 'routed database revoked by the count (lanes/COUNT-REVOKED.tsv)')
    return out


def main():
    coord = pathlib.Path(os.environ.get('COUNT_COORD', os.path.expanduser('~/coord')))
    sys.path.insert(0, str(coord / 'tools'))
    import count_hourly
    from signed_store import revoked_odb_shas
    listing = os.environ.get('AGIDOCK_ARCHIVE_INDEX', os.path.expanduser('~/.local/state/fleet-viz/agidock_archive_index.json'))
    with open(listing) as f:
        tsv = json.load(f).get('agidock_index_tsv')
    json.dump(dict(schema='opentallas.explorer.record_defects.v1', generated=time.time(),
                   units=defects(coord, tsv, count_hourly.dnc_held_units, revoked_odb_shas(coord))), sys.stdout, separators=(',', ':'))


if __name__ == '__main__':
    main()
