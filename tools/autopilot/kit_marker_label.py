"""kit_marker_label: a LABEL (no count change) on every counted row whose database came from a kit that carries a measurement marker (LAYER_PROBE, DO_NOT_COUNT*).

COORD 12-23: a route made in a kit marked as a trial must never be mistaken for a counted route.  The marker is BOUND BY THE DATABASE sha256 (never by a folder name):
lanes/KIT-MARKERS.tsv, one line per marker, tab separated, '#' comments:

    odb_sha256   marker   marker_sha256   kit_dir   host   author   written_utc

odb_sha256 = sha256 of the kit's 6_final.odb (64 hex); marker = the marker file's name; marker_sha256 = sha256 of the marker file; author / written_utc = who and when
(the marker file itself carries neither today, so the scanner records the file's owner and mtime and says so).  A row without a 64-hex database sha is IGNORED and
reported, so a lane cannot label or unlabel by a folder name.  `scan KIT_DIR...` prints such rows for the kits it is given (run on the build host that holds them).
This module only READS and LABELS: counted numbers, the tally's stage1 / signed columns and every hold stay exactly as they are (to be tightened by COORD)."""
import hashlib
import os
import re
import sys
import time
from pathlib import Path

NAME = "KIT-MARKERS.tsv"
SHA = re.compile(r"^[0-9a-f]{64}$")
MARKER = re.compile(r"^(LAYER_PROBE|DO_NOT_COUNT[A-Za-z0-9_.\-]*)$")


def read(lanes, warn=None):
    """-> {odb_sha256: label}; warn (a list) receives one line per ignored row"""
    out = {}
    try:
        text = (Path(lanes) / NAME).read_text(errors="replace")
    except OSError:
        return out
    for n, ln in enumerate(text.splitlines(), 1):
        if not ln.strip() or ln.lstrip().startswith("#"):
            continue
        f = ln.split("\t")
        if len(f) < 3 or not SHA.match(f[0].strip()) or not MARKER.match(f[1].strip()):
            if warn is not None:
                warn.append("%s line %d ignored (needs a 64-hex database sha256 and a marker name): %s" % (NAME, n, ln[:80]))
            continue
        author = f[5].strip() if len(f) > 5 and f[5].strip() else "author?"
        when = f[6].strip() if len(f) > 6 and f[6].strip() else "time?"
        label = "KIT-MARKER %s (marker sha %s, %s, %s)" % (f[1].strip(), (f[2].strip() or "?")[:12], author, when)
        k = f[0].strip()
        out[k] = (out[k] + " | " + label) if k in out else label
    return out


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def scan(kit_dir):
    """-> rows (lists of 7 strings) for the markers of one kit dir (root or any gen/<run>/) that has a 6_final.odb below it; [] without a database"""
    kit = Path(kit_dir)
    marks = [p for pat in ("*", "gen/*/*") for p in kit.glob(pat) if p.is_file() and MARKER.match(p.name)]
    dbs = sorted(kit.glob("**/6_final.odb"))
    if not marks or not dbs:
        return []
    import pwd
    rows = []
    for d in dbs:
        ds = sha256(d)
        for m in marks:
            st = m.stat()
            try:
                who = pwd.getpwuid(st.st_uid).pw_name + " (file owner)"
            except KeyError:
                who = "uid%d (file owner)" % st.st_uid
            rows.append([ds, m.name, sha256(m), str(kit), os.uname().nodename, who, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(st.st_mtime)) + " (file mtime)"])
    return rows


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "scan":
        for kd in sys.argv[2:]:
            for r in scan(kd):
                print("\t".join(r))
    else:
        print(__doc__)
        sys.exit(2)
