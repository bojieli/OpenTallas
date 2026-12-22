#!/usr/bin/env python3
"""child_binding_census.py -- which exported parent records were signed against which child generation
(QC-PARENT-ECO 12-05, FABLE-REVIEW-R3 Q4: parent slw_su_l0__cl1a1c1f8f was hold-padded against the 11-04 lane cores and
fails FF hold by 50-92 ps with the counted 11-24 lane cores; no record named its children).

  child_binding_census.py index  EXPORT_ROOT OUT.json     lib sha256 -> child record map (OT_CHILD_INDEX of signoff.py)
  child_binding_census.py census EXPORT_ROOT OUT.tsv      one row per (parent record, child master)

Evidence only, static: reads EXPORT_ROOT/INDEX.tsv, every record's signoff.json and the exported child view libs
(<record dir>/views*/<master>_{tt,ff}.lib and VIEW-LIBS-*.tsv).  A parent names a child only by the sha256 of the
Liberty it consumed (corners.<c>.clock_endpoint_coverage.models[].liberty_sha256, or the children block of a current
sign-off).  Row status:
  MATCH-NEWEST   the consumed FF Liberty is the exported view of the newest record of the child element
  STALE          it differs from the exported view of the newest child record (the parent was closed against an older
                 or unexported child generation: the Q4 class; the pair needs a flat or ETM re-time)
  MATCH-OLDER    it is the exported view of an older child record and the newest child record has no exported view
                 (an older generation by identity; the newest cannot be compared)
  UNRESOLVED     the newest child record has no exported view lib and the consumed Liberty is no exported view of an
                 older one either (nothing to compare against)
  NO-CHILD-RECORD  no INDEX element with the master's name
Nothing here is a timing verdict: STALE says the pair was never timed together, not that it fails.
"""
import csv
import hashlib
import json
import os
import re
import sys
from pathlib import Path

LIB_RE = re.compile(r"^(?P<master>.+)_(?P<corner>tt|ff)\.lib$")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def index_rows(root):
    with open(Path(root) / "INDEX.tsv", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def record_dir(root, row):
    """the record's directory under THIS export root (INDEX rtx_db is absolute on the export host); None when the row has no rtx_db: a STREAMED
    unit (ARCHIVED-STREAM) has no local copy, and Path("").parent is "." (the current directory), which must never be read as its record"""
    db = row.get("rtx_db") or ""
    if not db:
        return None
    m = re.search(r"/signed-export-1114/(.*)$", db)
    return (Path(root) / m.group(1)).parent if m else Path(db).parent


def view_libs(root, rows):
    """{lib sha256: dict(master, corner, record, odb_sha256, element, source)} from the exported view libs"""
    root = Path(root)
    by_record = {r["record"]: r for r in rows if r.get("record")}
    out = {}

    def put(digest, master, corner, row, source):
        out.setdefault(digest, dict(master=master, corner=corner, record=row.get("record"), odb_sha256=row.get("sha256"),
                                    element=row.get("element"), die=row.get("die"), source=source))
    for row in rows:
        d = record_dir(root, row)
        if d is None or not d.is_dir():
            continue
        for sub in sorted(p for p in d.iterdir() if p.is_dir() and p.name.startswith("views")):
            for lib in sorted(sub.glob("*.lib")):
                m = LIB_RE.match(lib.name)
                if m:
                    put(sha(lib), m.group("master"), m.group("corner"), row, str(lib.relative_to(root)))
    for tsv in sorted(root.glob("VIEW-LIBS-*.tsv")):
        for ln in tsv.read_text().splitlines():
            f = ln.split("\t")
            if len(f) < 6 or f[2] not in by_record:
                continue
            m = LIB_RE.match(f[3])
            if m:
                put(f[4], m.group("master"), m.group("corner"), by_record[f[2]], tsv.name)
    return out


def parent_models(doc):
    """{master: {corner: liberty sha256}} a sign-off record consumed"""
    out = {}
    for item in ((doc.get("children") or {}).get("masters") or []):
        for corner, digest in (item.get("libs") or {}).items():
            if digest:
                out.setdefault(item["master"], {})[corner] = digest
    for corner, cj in (doc.get("corners") or {}).items():
        for model in ((cj or {}).get("clock_endpoint_coverage") or {}).get("models") or []:
            if model.get("master") and model.get("liberty_sha256"):
                out.setdefault(model["master"], {}).setdefault(corner, model["liberty_sha256"])
    return out


def classify(consumed_ff, child_rows, libs):
    """(status, matched record, newest child record) for one consumed FF Liberty; child_rows oldest -> newest"""
    if not child_rows:
        return "NO-CHILD-RECORD", None, None
    newest = child_rows[-1]
    have = {}
    for digest, v in libs.items():
        if v["corner"] == "ff":
            have.setdefault(v["record"], set()).add(digest)
    hit = (libs.get(consumed_ff) or {}).get("record")
    if not any(r["record"] in have for r in child_rows):
        return "UNRESOLVED", hit, newest["record"]
    if newest["record"] in have:
        return ("MATCH-NEWEST" if consumed_ff in have[newest["record"]] else "STALE"), hit, newest["record"]
    # the newest child record exported no view: only a positive match to an older exported view is a finding
    return ("MATCH-OLDER" if hit in {r["record"] for r in child_rows} else "UNRESOLVED"), hit, newest["record"]


def census(root):
    rows = index_rows(root)
    libs = view_libs(root, rows)
    docs, order = {}, {}
    for i, row in enumerate(rows):
        rd = record_dir(root, row)
        if rd is None:
            continue
        sj = rd / "signoff.json"
        try:
            docs[i] = json.loads(sj.read_text())
        except (OSError, ValueError):
            continue
        order[i] = str(docs[i].get("generated") or "")
    by_element = {}
    for i, row in enumerate(rows):
        if i in docs and row.get("record"):
            by_element.setdefault(row["element"], []).append(dict(row, generated=order[i]))
    for v in by_element.values():
        v.sort(key=lambda r: _when(r["generated"]))
    out = []
    for i, row in enumerate(rows):
        if i not in docs:
            continue
        for master, corners in sorted(parent_models(docs[i]).items()):
            ff = corners.get("ff") or ""
            kids = by_element.get(master, [])
            status, hit, newest = classify(ff, kids, libs)
            newest_gen = kids[-1]["generated"] if kids else ""
            out.append(dict(die=row["die"], parent=row["element"], parent_record=row["record"][:12], parent_odb=row["sha256"][:12],
                            parent_generated=order[i], verdict=docs[i].get("verdict"), master=master, consumed_ff_lib=ff[:12],
                            status=status, matched_child_record=(hit or "")[:12], newest_child_record=(newest or "")[:12],
                            newest_child_generated=newest_gen, child_records=len(kids),
                            child_newer_than_parent=bool(kids) and _when(newest_gen) > _when(order[i])))
    return out


def _when(text):
    """sortable UTC seconds of a record's 'generated' (ISO, any offset); 0 when unreadable"""
    from datetime import datetime, timezone
    try:
        t = datetime.fromisoformat(str(text))
        return (t if t.tzinfo else t.replace(tzinfo=timezone.utc)).timestamp()
    except ValueError:
        return 0.0


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if len(a) != 3 or a[0] not in ("index", "census"):
        print(__doc__)
        return 2
    if a[0] == "index":
        libs = view_libs(a[1], index_rows(a[1]))
        Path(a[2]).write_text(json.dumps(dict(schema="opentallas.child_index.v1", libs=libs), indent=1, sort_keys=True) + "\n")
        print("child index: %d view libs of %d records" % (len(libs), len({v["record"] for v in libs.values()})))
        return 0
    rows = census(a[1])
    cols = list(rows[0]) if rows else []
    with open(a[2], "w", newline="") as f:
        w = csv.DictWriter(f, cols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    count = {}
    for r in rows:
        count[r["status"]] = count.get(r["status"], 0) + 1
    print("census: %d (parent record, child master) rows: %s" % (len(rows), " ".join("%s %d" % kv for kv in sorted(count.items()))))
    no_local = sum(1 for r in index_rows(a_root) if record_dir(a_root, r) is None) if (a_root := a[1]) else 0
    if no_local:
        print("census: %d INDEX rows have no local record directory (rtx_db empty, e.g. ARCHIVED-STREAM): not read" % no_local)
    return 0


if __name__ == "__main__":
    sys.exit(main())
