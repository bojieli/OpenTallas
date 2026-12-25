#!/usr/bin/env python3
"""ARCHIVE-INDEX-GATE 12-25: accept a new AGIdock listing only when it is whole, before push_archive_index.sh hands it to the hub count and the explorer.

archive_index.py exits 0 and writes only `agidock_error` when the listing over ssh fails.  On 12-25 02:08 (1,800 s limit, AGIdock disk overloaded) such a file
replaced the good listing on the hub, and every reader took the archive as empty.

    archive_index_gate.py NEW.json KEEP_DIR [--shorter-ok "why"]
      rc 0  whole: a copy is kept as KEEP_DIR/index-<listed>.json (the last three stay)
      rc 3  refused, reason on stderr; nothing written, the caller must copy nothing

Whole = no error in the listing or in the record bodies, all of them non-empty, and each count (archive entries, index rows, sign-off files of
records without a database, record bodies) at most 2 % below the newest kept listing.  A real clean-up of the archive needs --shorter-ok once."""
import argparse
import json
import os
import sys
from pathlib import Path

KEEP = 3
SHRINK = 0.02


def sizes(d):
    return {"entries": len(d.get("agidock") or ()), "index rows": sum(1 for x in (d.get("agidock_index_tsv") or "").splitlines()[1:] if x.strip()),
            "sign-off files": len(d.get("agidock_signoffs") or ()), "record bodies": len(d.get("agidock_record_blobs") or ())}


def kept(folder):
    return sorted(Path(folder).glob("index-*.json"))


def problems(new, old, shorter_ok=False):
    for k in ("agidock_error", "agidock_record_blobs_error"):       # the second: a separate call for the record bodies, which the count reads too
        if new.get(k):
            return ["%s: %s" % (k, str(new[k])[-200:])]
    n = sizes(new)
    out = ["no %s" % k for k in ("entries", "index rows", "record bodies") if not n[k]]
    if old and not shorter_ok:
        out += ["%s %d, was %d (more than %d %% shorter)" % (k, n[k], was, SHRINK * 100) for k, was in sizes(old).items() if n[k] < was * (1 - SHRINK)]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("new")
    ap.add_argument("keep")
    ap.add_argument("--shorter-ok", default="")
    a = ap.parse_args(argv)
    folder = Path(a.keep)
    folder.mkdir(parents=True, exist_ok=True)
    raw = Path(a.new).read_bytes()
    try:
        new = json.loads(raw)
        bad = [] if isinstance(new, dict) else ["not a listing"]
    except ValueError as e:
        new, bad = {}, ["not JSON: %s" % e]
    if not bad:
        have = kept(folder)
        bad = problems(new, json.loads(have[-1].read_text()) if have else None, bool(a.shorter_ok))
    if bad:
        print("ARCHIVE-INDEX REFUSED, the old listing stays: " + "; ".join(bad), file=sys.stderr)
        return 3
    name = folder / ("index-%013.2f.json" % float(new.get("agidock_listed") or 0))
    tmp = folder / (".new-%d" % os.getpid())
    tmp.write_bytes(raw)
    os.replace(tmp, name)
    for f in kept(folder)[:-KEEP]:
        f.unlink()
    print("ARCHIVE-INDEX OK %s%s" % (sizes(new), " SHORTER-OK: " + a.shorter_ok if a.shorter_ok else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
