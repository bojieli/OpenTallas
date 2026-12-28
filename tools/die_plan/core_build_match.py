#!/usr/bin/env python3
"""core_build_match.py: do the view, the database and the timing libraries of each core in a kit come from the same core build?  WARNING ONLY.  (COORD 12-26)

  core_build_match.py KIT [KIT ...]      one line per core, then a warning per finding.  Always exit 0, except 2 = a kit could not be read

Three things in a kit's macros/ folder describe one core, and each can be exchanged alone:
  <core>.lef          the view the router sees; its database comes from lef_overrides/core_cuts.tsv, else from the kit's own core_cuts.json
  <core>.odb.sha      the database that merged layout and merged DRC take
  <core>_tt/_ff.lib   the timing libraries; their databases come from lef_overrides/core_libs.tsv
Findings (OT_CORE_BUILD WARNING):
  VIEW AND DATABASE DIFFER   the kit will assemble another database than the one its view shows: a moved pin or new metal is then missed
  LIBRARY OF ANOTHER BUILD   the library was made from other databases than the view's
  NOT CHECKABLE              one of the shas or its database is unknown.  This is never a pass.
One library may belong to several databases (a repair of blockages or pin width can leave the timing model byte-identical), so it is judged against all of them.
SS libraries have no evidence table yet: they are always NOT CHECKABLE.  Memory macros have no routed core database and are left out."""
import hashlib
import json
import re
import sys
from pathlib import Path

LIBS = Path(__file__).resolve().with_name("lef_overrides") / "core_libs.tsv"
HEX = re.compile(r"[0-9a-f]{64}")
MEMORY = re.compile(r"ot_(sram|rom)_")
TAG = "OT_CORE_BUILD"


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def libs_table(path=None):
    """{(core, corner, library sha256): {database sha256, ...}}"""
    out = {}
    for ln in Path(path or LIBS).read_text().splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        t = ln.split("\t")
        if len(t) < 5 or not all(HEX.fullmatch(x) for x in t[1:4]) or not t[4].strip():
            raise ValueError(f"{path or LIBS}: bad row {ln[:80]!r}")
        for corner, s in (("tt", t[2]), ("ff", t[3])):
            out.setdefault((t[0], corner, s), set()).add(t[1])
    return out


def _receipt(kit):
    """{(LEF name, sha256): database} of the views that the kit's own receipt calls compared with that database"""
    f = Path(kit) / "core_cuts.json"
    if not f.is_file():
        return {}
    return {(r["name"], r["sha256"]): r["db_sha256"] for r in json.loads(f.read_text()).get("rows", [])
            if r.get("status") in ("proven", "replaced", "exchanged") and HEX.fullmatch(str(r.get("db_sha256")))}


def judge(kit, cuts, libs):
    """-> [dict(core, view, view_db, kit_db, libs={corner: (sha, {databases})}, warnings=[(kind, text)])], one per core of the kit"""
    macros, receipt, out = Path(kit) / "macros", _receipt(kit), []
    if not macros.is_dir():
        return out
    for lef in sorted(macros.glob("*.lef")):
        core = lef.stem
        if MEMORY.match(core):
            continue
        view, warn = _sha(lef), []
        row = cuts.get((lef.name, view))
        vdb = row["db_sha256"] if row and row["sha256"] == view else receipt.get((lef.name, view))
        side = macros / (core + ".odb.sha")
        word = side.read_text().split()[:1] if side.is_file() else []
        kdb = word[0] if word and HEX.fullmatch(word[0]) else None
        if not vdb:
            warn.append(("NOT CHECKABLE", f"view {view[:12]}: no record names the database it was compared with"))
        if not kdb:
            warn.append(("NOT CHECKABLE", f"macros/{core}.odb.sha is missing or names no database"))
        if vdb and kdb and vdb != kdb:
            warn.append(("VIEW AND DATABASE DIFFER", f"view {view[:12]} belongs to database {vdb[:12]}, the kit will assemble database {kdb[:12]}"))
        got = {}
        for corner in ("tt", "ff", "ss"):
            f = macros / f"{core}_{corner}.lib"
            if not f.is_file():
                if corner != "ss":
                    warn.append(("NOT CHECKABLE", f"{corner} library {f.name} is not in macros/"))
                continue
            s = _sha(f)
            dbs = libs.get((core, corner, s), set())
            got[corner] = (s, dbs)
            if not dbs:
                warn.append(("NOT CHECKABLE", f"{corner} library {s[:12]}: no record names the database it was made from"))
            elif vdb and vdb not in dbs:
                warn.append(("LIBRARY OF ANOTHER BUILD", f"view {view[:12]} belongs to database {vdb[:12]}, {corner} library {s[:12]} was made from {', '.join(sorted(d[:12] for d in dbs))}"))
        out.append(dict(core=core, view=view, view_db=vdb, kit_db=kdb, libs=got, warnings=warn))
    return out


def report(kit, cuts=None, libs=None, log=print):
    """prints the table and the warnings of one kit -> number of real differences (NOT CHECKABLE is not one of them)"""
    if cuts is None:
        import core_view_db
        cuts = core_view_db.table()
    rows = judge(kit, cuts, libs_table() if libs is None else libs)
    short = lambda s: s[:12] if s else "unknown"
    for r in rows:
        log(f"{TAG} {r['core']} view {short(r['view'])} db {short(r['view_db'])} | kit db {short(r['kit_db'])} | " + (" ".join(
            f"{c} {s[:12]} db {','.join(sorted(d[:12] for d in dbs)) or 'unknown'}" for c, (s, dbs) in r["libs"].items()) or "no library"))
    diff = [(r["core"], k, t) for r in rows for k, t in r["warnings"] if k != "NOT CHECKABLE"]
    dark = [(r["core"], t) for r in rows for k, t in r["warnings"] if k == "NOT CHECKABLE"]
    for core, t in dark:
        log(f"{TAG} NOT CHECKABLE {core}: {t}")
    for core, k, t in diff:
        log(f"{TAG} WARNING {k} {core}: {t}")
    if rows:
        log(f"{TAG} {len(rows)} cores: {len(diff)} differences, {len({c for c, _t in dark})} cores not fully checkable" + (" (warning only, the kit goes on)" if diff else ""))
    return len(diff)


def warn_only(kit, log=print, **kw):
    """for the generator and the kit check: never raises, never stops; a failure is said aloud"""
    try:
        return report(kit, log=log, **kw)
    except Exception as e:
        log(f"{TAG} NOT CHECKABLE {kit}: the comparison itself failed ({type(e).__name__}: {e})")
        return 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    rc = 0
    for k in sys.argv[1:]:
        if not (Path(k) / "macros").is_dir():
            print(f"{TAG} NOT CHECKABLE {k}: no macros folder")
            rc = 2
            continue
        print(f"KIT {k}")
        report(k)
    sys.exit(rc)
