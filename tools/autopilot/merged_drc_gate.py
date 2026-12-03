"""OWNER 11-30: a block that contains macros counts as signed off only after the full merged-layout (merged-GDS) DRC PASSes.

Which records: hard-core macros (our own hardened blocks; generated SRAM/ROM models and hard-IP PHY abstracts have no layout to
merge, so there is nothing to check).  Records signed off before SINCE stay counted until they have a verdict; records with a
real violation are held by mark-only KNOWN-DEFECT rows in lanes/COUNT-DO-NOT-COUNT.tsv.  Records signed off from SINCE on count
only with a PASS row in lanes/MERGED-DRC.tsv (tools/autopilot/merged_drc_queue.py writes it):

  odb_sha <tab> record_sha <tab> host:signoff_dir <tab> die <tab> element <tab> PASS|FAIL|UNVERIFIABLE|ERROR|NONEXACT <tab> detail
  <tab> date <tab> tool sha <tab> exact:<master>=<core odb sha>;... | nonexact:...

COORD 12-03: a PASS proven (by content digest) to have judged another core build than the bound one does not satisfy the
full-layout-DRC rule, whatever the record's date: its appended row (column 10 "nonexact:NONEXACT") leaves the record pending, not
counted, until an exact PASS.  Rows that merely cannot be proven leave records signed before SINCE counted.

SIGNOFF-INTEG 12-03 (exact core builds): column 10 states whether every hard core judged was the database the bound view was
cut from.  With OT_MDRC_UNIDENTIFIED=block (view_sources.py) a PASS marked nonexact, or dated EXACT_SINCE or later without an
exact mark, is no PASS; in the stage-1 default "legacy" it counts.  In both modes an appended NONEXACT row
(merged_drc_queue.py audit --publish) voids the earlier unmarked PASS rows of that ODB: the record is pending again.  Rows are
never edited, and a FAIL stands until a newer exact verdict.

Pure functions without imports from the checkout: the counter's remote record scan embeds them as source (REMOTE_PY).
"""
import os
import re

GENERATED = r"^(ot_sram_|ot_rom_4096|ctl_sram_|d2d_sram_|ot_rf_|fakeram|qkd_hbm3e_phy|ot_qfd_serdes_112g)"
SINCE = "2026-11-30T09:30:00"          # UTC, the record's `generated` stamp
VERDICTS = "lanes/MERGED-DRC.tsv"
EXACT_SINCE = "2026-12-04"             # ledger date column from which a PASS must carry the exact-core mark


def mgd_hard_macros(record):
    """hard-core macro masters the record's STA loaded a Liberty model for"""
    import re
    names = set()
    corners = record.get("corners") if isinstance(record, dict) else None
    for corner in (corners or {}).values():
        if isinstance(corner, dict):
            for lib in corner.get("macro_libs") or []:
                names.add(re.sub(r"(_(tt|ff|ss))?\.lib(\.gz)?$", "", str(lib).rsplit("/", 1)[-1]))
    generated = r"^(ot_sram_|ot_rom_4096|ctl_sram_|d2d_sram_|ot_rf_|fakeram|qkd_hbm3e_phy|ot_qfd_serdes_112g)"
    return sorted(n for n in names if not re.match(generated, n))


def mgd_needed(record, since="2026-11-30T09:30:00"):
    """True when this record counts only with a merged-DRC PASS"""
    from datetime import datetime, timezone

    def as_utc(timestamp):
        stamp = datetime.fromisoformat(str(timestamp).replace("Z", "+00:00"))
        if stamp.tzinfo is None:
            return stamp.replace(tzinfo=timezone.utc)
        return stamp.astimezone(timezone.utc)

    try:
        generated = as_utc((record or {}).get("generated"))
        cutoff = as_utc(since)
    except ValueError:
        return False
    return generated >= cutoff and bool(mgd_hard_macros(record))


def _rows(path):
    rows = []
    try:
        with open(path) as fh:
            for line in fh:
                f = line.rstrip("\n").split("\t")
                if len(f) >= 6 and not line.startswith("#"):
                    rows.append(f)
    except OSError:
        pass
    return rows


PROVEN_NONEXACT = "nonexact:NONEXACT"


def row_exact(f):
    return len(f) > 9 and f[9].startswith("exact:")


_VIEW_SOURCES = []


def unidentified_legacy():
    """view_sources.legacy(), the one reading of OT_MDRC_UNIDENTIFIED; view_sources.py is beside this file (flat hub / runner
    copy) or in ../die_plan (checkout)"""
    if not _VIEW_SOURCES:
        import importlib.util
        here = os.path.dirname(os.path.abspath(__file__))
        for p in (os.path.join(here, "view_sources.py"), os.path.join(here, "..", "die_plan", "view_sources.py")):
            if os.path.isfile(p):
                spec = importlib.util.spec_from_file_location("mdrc_view_sources", p)
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                _VIEW_SOURCES.append(mod)
                break
        else:
            raise RuntimeError("view_sources.py not found beside %s or in ../die_plan" % here)
    return _VIEW_SOURCES[0].legacy()


def effective_rows(rows):
    """the rows that may decide.  A PASS that is not exact does not: when a later NONEXACT row of the same ODB voids it, when it
    follows a proven NONEXACT row of that ODB, and in block mode also when it is marked nonexact or too new to be unmarked
    (unidentified_legacy: in legacy mode such a PASS counts as before)."""
    voided, proven = {}, {}
    for i, f in enumerate(rows):
        if f[5] == "NONEXACT":
            voided[f[0]] = i
            if len(f) > 9 and f[9] == PROVEN_NONEXACT:
                proven.setdefault(f[0], i)
    out = []
    for i, f in enumerate(rows):
        if f[5] == "PASS" and not row_exact(f):
            if i < voided.get(f[0], -1) or i > proven.get(f[0], len(rows)):
                continue
            # block mode: an unmarked PASS counts only when its date column proves it older than the rule (missing /
            # unreadable: it is not)
            old = len(f) > 7 and re.fullmatch(r"\d{4}-\d\d-\d\d", f[7]) and f[7] < EXACT_SINCE
            if (not old or (len(f) > 9 and f[9].startswith("nonexact"))) and not unidentified_legacy():
                continue
        out.append(f)
    return out


def latest_verdicts(rows):
    """COREGDS-R2 (COORD 12-01): the LATEST decisive verdict per ODB wins (the ledger is append-only, so file order is time order).
    A FAIL from a tool older than the in-tool witness fix (3904d958155) is superseded by any newer PASS/FAIL row of the same ODB; UNVERIFIABLE /
    ERROR rows decide nothing.  Optional 9th column = the tool sha that judged the row (informative).  -> {odb_sha: row}"""
    last = {}
    for f in effective_rows(rows):
        if f[5] in ("PASS", "FAIL") and f[0]:
            last[f[0]] = f
    return last


def load_passed(path):
    """-> set of identities (odb sha, record sha, host:signoff_dir/) whose LATEST decisive verdict is PASS"""
    out = set()
    for f in latest_verdicts(_rows(path)).values():
        if f[5] == "PASS":
            out.update(x for x in (f[0], f[1]) if x)
            if ":" in f[2]:
                out.add(f[2].rstrip("/") + "/")
    return out


def hold_key(where, die, element):
    """the COUNT-DO-NOT-COUNT key the queue writes for a FAIL (host:dir/, or INDEX:die/element/ for an export without a host dir)"""
    return (where.rstrip("/") if where and where != "-" else "INDEX:%s/%s" % (die, element)) + "/"


def superseded_holds(path):
    """-> set of hold keys whose every ODB now has a LATEST verdict PASS (a KNOWN-DEFECT[C-MERGED-DRC] HOLD on such a key no longer holds;
    the HOLD row itself is never edited)"""
    rows = _rows(path)
    latest = latest_verdicts(rows)
    by_key = {}
    for f in latest.values():
        by_key.setdefault(hold_key(f[2], f[3], f[4]), []).append(f[5])
    return {k for k, v in by_key.items() if v and all(x == "PASS" for x in v)}


def voided_pending(verdicts_path):
    """-> {odb sha, record sha, ...} of the records a proven-NONEXACT row leaves pending: not counted whatever their date, until
    a deciding PASS stands again.  A missing ledger voids nothing; any other read failure raises."""
    if not os.path.exists(verdicts_path):
        return set()
    with open(verdicts_path):
        pass
    rows = _rows(verdicts_path)
    latest = latest_verdicts(rows)
    bad = {f[0] for f in rows if f[5] == "NONEXACT" and len(f) > 9 and f[9] == PROVEN_NONEXACT
           and (latest.get(f[0]) or [""] * 6)[5] != "PASS"}
    return bad | {f[1] for f in rows if f[0] in bad and f[1]}


def index_held_by_key(dnc_path, verdicts_path):
    """-> {"INDEX:<die>/<element>/": {odb sha, record sha, ...}} of the records each such merged-DRC HOLD stops: the key names an
    export with no host directory, so it is resolved through the ledger to exactly those ODBs whose LATEST decisive verdict
    under that key is FAIL (another build of the element with a PASS stays counted).  A hold with an unreadable ledger raises:
    a hold never disappears silently."""
    keys = set()
    try:
        with open(dnc_path) as fh:
            for line in fh:
                f = line.rstrip("\n").split("\t")
                if len(f) >= 3 and f[1].strip() == "HOLD" and f[0].startswith("INDEX:") and "KNOWN-DEFECT[C-MERGED-DRC]" in line:
                    keys.add(f[0].strip().rstrip("/") + "/")
    except FileNotFoundError:
        return {}
    if not keys:
        return {}
    with open(verdicts_path):
        pass
    rows = _rows(verdicts_path)
    out = {k: set() for k in keys}
    for odb, f in latest_verdicts(rows).items():
        k = hold_key(f[2], f[3], f[4])
        if f[5] == "FAIL" and k in out:
            out[k] |= {odb} | {r[1] for r in rows if r[0] == odb and r[1]}
    return out


def index_held(dnc_path, verdicts_path):
    return set().union(*index_held_by_key(dnc_path, verdicts_path).values())


def passed(identities, done):
    return any(i and i in done for i in identities)


assert re.match(GENERATED, "ot_sram_1r1w_32x64_m1")
