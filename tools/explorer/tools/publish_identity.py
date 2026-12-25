#!/usr/bin/env python3
"""publish_identity: bind a layout pack published under a record's own id (<die>.<t|c>.<name>--signoff-<hash>, a second signed body of a
name) to that record, so the explorer shows it (server.census_records -> design_index.recovered_store_entry).  Store host; writes one
new receipt in the layout store, never replaces one.

    publish_identity.py --store $LV_STORE --element ID --census-key KEY --record INDEX_RECORD_SHA --odb-sha ODB_SHA --db host:/path

--db and --odb-sha name the database the pack was cut from; the caller verifies the file's sha256 before the cut, and the manifest must
name the same database path."""
import argparse
import hashlib
import json
import os
import pathlib
import re
import sys


def receipt(store, element, census_key, record, odb_sha, db):
    if not re.fullmatch(r'[A-Za-z0-9_.+-]+', element) or not all(re.fullmatch('[a-f0-9]{64}', x) for x in (record, odb_sha)):
        raise ValueError('bad element or sha256')
    root = pathlib.Path(store) / 'elements' / element
    index = json.loads((root / 'index.json').read_text())
    job = index['latest']
    raw = (root / (job + '.json')).read_bytes()
    man = json.loads(raw)
    if man.get('element') != element or man.get('job') != job or (man.get('verify') or {}).get('verdict') != 'IDENTICAL':
        raise ValueError('latest manifest is not an IDENTICAL pack of %s' % element)
    cut_from = (man.get('design') or {}).get('db')
    if cut_from != db:
        raise ValueError('pack was cut from %r, not %r' % (cut_from, db))
    return dict(schema='opentallas.explorer.recovery_identity.v1', element=element, census_key=census_key, job=job,
                manifest_sha256=hashlib.sha256(raw).hexdigest(), odb_sha256=odb_sha, record_sha256=record)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ('store', 'element', 'census-key', 'record', 'odb-sha', 'db'):
        ap.add_argument('--' + k, required=True)
    a = ap.parse_args(argv)
    doc = receipt(a.store, a.element, a.census_key, a.record, a.odb_sha, a.db)
    out = pathlib.Path(a.store) / 'recovery-identities'
    out.mkdir(exist_ok=True)
    with open(out / (a.element + '.json'), 'x') as f:      # never replaces a receipt
        json.dump(doc, f, sort_keys=True, separators=(',', ':'))
        f.write('\n')
    print('identity %s -> %s' % (a.element, doc['job']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
