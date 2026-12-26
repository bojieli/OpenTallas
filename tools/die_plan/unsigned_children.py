#!/usr/bin/env python3
"""unsigned_children.py: a parent kit with hard children that are routed but not signed yet.  (COORD 12-25, S81-CAPC5R / TOOLFIX)

Stage 1 (routed) needs children that are routed and have a faithful view; the sign-off of the parent needs them SIGNED.  A recipe opts in per child:

  "hard_children": {"views": {...}, "routed_unsigned": {MASTER: {"odb": PATH, "odb_sha256": FULL SHA}}}

At kit generation nothing is taken from a claim:
  * the database is hashed here and must be the named one; its pins, cuts and metal are read out of it here (core_view_db.py);
  * a database with a signal net of two or more pins and no detailed wire is not routed;
  * the LEF must be faithful to that extract.
The kit lists these children in core.json (children_unsigned) and in CHILDREN_UNSIGNED.json.  signoff.py reads both on every evaluation, so removing the
marker changes nothing.  The parent is NOT SIGNED until KIT/children_signed/MASTER/ holds, for every listed child, the signed view export of exactly this
database (signoff.json + provenance.json) and the kit uses exactly the exported LEF and libraries.  The routed count (signoff.py stage1) is not touched.
Not visible here: a signature the counter withdrew later without marking the record; the counter's hold list has to catch that one.

  unsigned_children.py KIT          what still blocks the sign-off of KIT; exit 0 nothing, 1 something
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

MARKER = "CHILDREN_UNSIGNED.json"
KEY = "children_unsigned"
SIGNED_DIR = "children_signed"
VIEW = ("{m}.lef", "{m}_tt.lib", "{m}_ff.lib")
WITHDRAWN = ("DO_NOT_COUNT", "DO_NOT_COUNT_PLAN_ERRORS", "COUNT-REVOKED")
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
SHA = re.compile(r"[0-9a-f]{64}")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def extract(odb, out):
    """pins, cuts, metal and unwired nets of the database, read by the router image (read-only, no network)"""
    out = Path(out)
    tool = Path(__file__).resolve().with_name("core_view_db.py")
    cmd = [os.environ.get("OT_DOCKER", "docker"), "run", "--rm", "--network", "none", "-u", f"{os.getuid()}:{os.getgid()}", "-v", f"{Path(odb).resolve()}:/in.odb:ro",
           "-v", f"{tool}:/core_view_db.py:ro", "-v", f"{out.parent.resolve()}:/out", "-e", "CVD_ODB=/in.odb", "-e", f"CVD_OUT=/out/{out.name}",
           os.environ.get("OT_ORFS_IMAGE", "openroad/orfs:asap7lock"), OPENROAD, "-no_init", "-python", "-exit", "/core_view_db.py"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if not out.is_file():
        raise ValueError(f"{odb}: could not be read (exit {r.returncode}): {(r.stdout + r.stderr)[-300:]}")


def routed_child(vdir, master, row, extractor=None):
    """-> (problems, record) of one routed, unsigned child"""
    import core_view_db as C
    vdir, row = Path(vdir), row if isinstance(row, dict) else {}
    want, odb = str(row.get("odb_sha256") or ""), Path(str(row.get("odb") or ""))
    miss = [f"missing {n}" for n in [f.format(m=master) for f in VIEW + ("{m}_bb.v",)] if not (vdir / n).is_file() or not (vdir / n).stat().st_size]
    if miss:
        return miss, None
    if not SHA.fullmatch(want):
        return ["routed_unsigned needs the full odb_sha256"], None
    if not odb.is_file():
        return [f"no routed database {odb}"], None
    have = sha256(odb)
    if have != want:
        return [f"database {odb} has sha256 {have[:12]}, the recipe names {want[:12]}"], None
    with tempfile.TemporaryDirectory(dir=os.environ.get("OT_CHILD_TMP")) as d:
        t = Path(d) / "truth.json.gz"
        (extractor or extract)(odb, t)
        truth = C.read_truth(t)
    if sha256(odb) != want:
        return [f"database {odb} changed while it was read"], None
    if "unwired" not in truth:
        return ["the extract does not say which nets have no wire"], None
    if truth["unwired"]:
        return [f"database {want[:12]} is not routed: {truth['unwired']} signal nets have no detailed wire"], None
    res = C.compare(vdir / f"{master}.lef", truth)
    if not res["ok"]:
        return ["view is not faithful to database %s: %s" % (want[:12], "; ".join(C.report(res)))], None
    return [], dict(master=master, odb=str(odb), odb_sha256=want, view_sha256={f.format(m=master): sha256(vdir / f.format(m=master)) for f in VIEW})


def write(kit, rows):
    """the marker file; the caller puts the same rows into core.json under KEY"""
    (Path(kit) / MARKER).write_text(json.dumps(dict(schema="opentallas.children_unsigned.v1", children=rows,
        note="routed, not signed when this kit was made: no sign-off of the parent before every child is SIGNED by database sha"), indent=1) + "\n")


def listed(kit):
    """rows of core.json and of the marker together; an unreadable file is an error, a missing one is not"""
    rows = []
    for name, key in (("core.json", KEY), (MARKER, "children")):
        f = Path(kit) / name
        if f.is_file():
            doc = json.loads(f.read_text())
            rows += [r for r in (doc.get(key) or [] if isinstance(doc, dict) else []) if r not in rows]
    return rows


def open_child(kit, row):
    """'' when the child is SIGNED on exactly the recorded database and the kit uses its signed view, else the reason"""
    m, want = str(row.get("master") or ""), str(row.get("odb_sha256") or "")
    if not m or not SHA.fullmatch(want):
        return f"{m or '?'}: the kit names no full database sha"
    d = Path(kit) / SIGNED_DIR / m
    if not (d / "signoff.json").is_file() or not (d / "provenance.json").is_file():
        return f"{m}: not signed yet (database {want[:12]})"
    so, prov = json.loads((d / "signoff.json").read_text()), json.loads((d / "provenance.json").read_text())
    if so.get("verdict") != "SIGNED":
        return f"{m}: sign-off record says {so.get('verdict')!r}"
    gone = [n for n in WITHDRAWN if (d / n).exists()]
    if gone:
        return f"{m}: signature withdrawn ({', '.join(gone)})"
    got = str((so.get("inputs") or {}).get("odb_sha256") or so.get("odb_sha256") or "").lower()
    if got != want:
        return f"{m}: signed database {got[:12] or '?'} is not the routed one of this kit ({want[:12]})"
    ex = prov.get("export") or {}
    if prov.get("views_status") != "signoff" or ex.get("signoff_sha256") != sha256(d / "signoff.json"):
        return f"{m}: provenance.json is not the complete view export of this sign-off record"
    for name in (f.format(m=m) for f in VIEW):
        have = [v for k, v in (ex.get("files_sha256") or {}).items() if Path(k).name == name]
        f = Path(kit) / "macros" / name
        if len(have) != 1 or not f.is_file() or sha256(f) != have[0]:
            return f"{m}: the kit does not use the signed {name}"
    lef = f"{m}.lef"
    if sha256(Path(kit) / "macros" / lef) != (row.get("view_sha256") or {}).get(lef):
        return f"{m}: {lef} is not the view this kit was routed with"
    return ""


def check(*kits):
    """None = no kit lists an unsigned child, else dict(verdict, problems).  Several folders: an ECO folder and its parent kit."""
    rows, probs = [], []
    for k in dict.fromkeys(str(Path(k)) for k in kits if k):
        try:
            for r in listed(k):
                rows.append(r)
                why = open_child(k, r)
                if why:
                    probs.append(why)
        except (OSError, ValueError, TypeError, AttributeError) as e:
            rows.append(k)
            probs.append(f"{k}: unsigned children unreadable: {type(e).__name__}: {str(e)[:160]}")
    return dict(verdict="FAIL" if probs else "PASS", children=len(rows), problems=list(dict.fromkeys(probs))) if rows else None


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    c = check(sys.argv[1])
    print("\n".join((c or {}).get("problems") or ["nothing open"]))
    sys.exit(1 if c and c["verdict"] != "PASS" else 0)
