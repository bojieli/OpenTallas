#!/usr/bin/env python3
"""lanes/evidence/GRT-LAYER-FINDINGS.tsv: one row per exported database whose kit carried a GRT layer check (KIT/GRT_LAYER_CHECKED.json, written by ot_m12_hold.py grt-layer after a GRT).
Columns: die, unit, odb_sha256, finding, effective, grt_0021, kit, checked.  finding = clean | GRT-LAYER-MISMATCH | GRT-LAYER-NO-LINE | GRT-LAYER-UNREADABLE; checked = yes (every
row is a checked kit).  A kit with no check has NO row: 'no row' means not checked, never clean.  This also holds for: a check that ran before 6_final.odb existed (a wrapped make that stops at GRT; the usual case, the check normally runs at the end of the GRT step), an export whose
6_final.odb was replaced after the check, a kit copied without preserving mtimes (refused, fail closed), a later GRT run, a timed-out check; the exporter prints a
'GRT-LAYER NOT-CHECKED die/unit: <reason>' line for each, with the cause of that export.  Only GRT-LAYER-MISMATCH becomes a tally mark (count-audit's side, bound to the
counted sha).  The writer is exclusive-create for the header and a locked append for rows (#183 lesson); a row already present (same die, unit, sha, finding) is not repeated;
malformed rows are reported by read_rows, never silently dropped.
    python3 -I grt_layer_table.py ensure|show [TABLE]"""
import fcntl
import os
import re
import sys
import tempfile

COLUMNS = ("die", "unit", "odb_sha256", "finding", "effective", "grt_0021", "kit", "checked")
HEADER = "\t".join(COLUMNS) + "\n"
FINDINGS = ("clean", "GRT-LAYER-MISMATCH", "GRT-LAYER-NO-LINE", "GRT-LAYER-UNREADABLE")


def table_path():
    return os.environ.get("OT_GRT_LAYER_TABLE") or os.path.join(os.path.expanduser("~"), "coord", "lanes", "evidence", "GRT-LAYER-FINDINGS.tsv")


def ensure_file(path=None):
    """create the table with its header when it is missing (exclusive create: a racing writer cannot truncate rows); an existing file is never touched.  -> True when created"""
    path = path or table_path()
    directory = os.path.dirname(path) or "."
    if os.path.lexists(path):
        return False
    os.makedirs(directory, exist_ok=True)
    # Publish the complete header at once. Creating the visible file before
    # writing the header lets another appender lock an empty table and lose row 1.
    with tempfile.NamedTemporaryFile(mode="w", dir=directory) as fh:
        fh.write(HEADER)
        fh.flush()
        os.fchmod(fh.fileno(), 0o644)
        try:
            os.link(fh.name, path)
        except FileExistsError:
            return False
    return True


def _clean(v):
    return re.sub(r"[\t\r\n]+", " ", "" if v is None else str(v)).strip()


def row_of(die, unit, odb_sha256, rec, kit=None):
    """-> the row (dict) of one checked kit record, or None when the record is not a checked record"""
    if not isinstance(rec, dict) or rec.get("finding") not in FINDINGS or not re.fullmatch(r"[0-9a-f]{64}", str(odb_sha256 or "")) or not die or not unit:
        return None
    return dict(die=_clean(die), unit=_clean(unit), odb_sha256=odb_sha256, finding=rec["finding"], effective=_clean(rec.get("effective")), grt_0021=_clean(rec.get("grt_0021")),
                kit=_clean(kit or rec.get("kit")), checked="yes")


def append_row(row, path=None):
    """append one row under an exclusive lock (the header is created first when missing); a row with the same (die, unit, odb_sha256, finding) is not repeated.  -> True when appended"""
    path = path or table_path()
    ensure_file(path)
    with open(path, "a+") as fh:
        fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
        try:
            fh.seek(0)
            key = (row["die"], row["unit"], row["odb_sha256"], row["finding"])
            for ln in fh.read().split("\n"):
                c = ln.split("\t")
                if len(c) >= 4 and (c[0], c[1], c[2], c[3]) == key:
                    return False
            fh.seek(0, os.SEEK_END)
            if fh.tell() and not _ends_with_newline(path):
                fh.write("\n")
            fh.write("\t".join(row[c] for c in COLUMNS) + "\n")
            fh.flush()
            os.fsync(fh.fileno())
            return True
        finally:
            fcntl.flock(fh.fileno(), fcntl.LOCK_UN)


def _ends_with_newline(path):
    with open(path, "rb") as fh:
        fh.seek(-1, os.SEEK_END)
        return fh.read(1) == b"\n"


def read_rows(path=None):
    """-> (rows [dict], malformed ['file:line']): the header row and comments are ignored; a malformed row (wrong column count, bad sha, unknown finding) is listed"""
    path = path or table_path()
    rows, bad = [], []
    try:
        text = open(path, errors="replace").read()
    except OSError:
        return rows, bad
    for n, ln in enumerate(text.split("\n"), 1):
        if not ln.strip() or ln.startswith("#") or ln.startswith("die\t"):
            continue
        c = ln.split("\t")
        if len(c) == len(COLUMNS) and re.fullmatch(r"[0-9a-f]{64}", c[2]) and c[3] in FINDINGS and c[7] == "yes":
            rows.append(dict(zip(COLUMNS, c)))
        else:
            bad.append("%s:%d" % (os.path.basename(path), n))
    return rows, bad


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if a[:1] == ["ensure"]:
        print("created" if ensure_file(a[1] if len(a) > 1 else None) else "exists")
        return 0
    if a[:1] == ["show"]:
        rows, bad = read_rows(a[1] if len(a) > 1 else None)
        for r in rows:
            print("\t".join(r[c] for c in COLUMNS))
        if bad:
            print("malformed: %s" % ", ".join(bad), file=sys.stderr)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
