#!/usr/bin/env python3
"""ABSTRACT-SHA gate (DIE-QC2 12-24, COORD order): every abstract LEF handed to `die_trial.py kit --views` must name the
counted db it was exported from, and that db must be the one the tally counts.

Why: sle_fe_v1__cl1cbb7497's old abstract differed from its counted db in 180,711 obstruction shapes; a die route over such an
abstract can land on metal the block does not have.  An abstract is only trusted when its db sha256 is stated and equal to
STAGE1-TALLY col 9 (odb_sha256) of the unit.

Forms accepted under the views directory:
  * flat   <unit>__db<sha12>.lef   (sha12 in the NAME is required; this is the abstract-set form)
  * nested <m>/<m>.lef             (the kit's own view layout; the directory name is the module, so the sha lives only in the header)
Both need the first line  '# ... unit <unit> db_sha256 <64 hex> ...'.  The unit is looked up in the tally (die column, unit
column); the header sha must equal col 9.  A missing sha, a name/header disagreement, a unit not in the tally or a sha that
differs from the tally is a REFUSAL.  `do_not_count=True` (trials only) reports the same findings and does not stop.
"""
import re
from pathlib import Path

NAME_RE = re.compile(r"^(?P<unit>.+)__db(?P<s12>[0-9a-f]{12})\.lef$")
HDR_RE = re.compile(r"unit (?P<unit>\S+) db_sha256 (?P<sha>[0-9a-f]{64})")


def read_tally(path, die):
    """{unit: odb_sha256} of the die's rows. Columns are found by NAME in the header line (the line that starts with
    'die<TAB>unit', line 2 of STAGE1-TALLY.tsv): `die`, `unit`, `odb_sha256`.  A tally without those columns is an error,
    never a silent read of the wrong column."""
    cols = None
    out = {}
    for line in Path(path).read_text().splitlines():
        g = line.split("\t")
        if cols is None:
            if g[:2] == ["die", "unit"]:
                try:
                    cols = (g.index("die"), g.index("unit"), g.index("odb_sha256"))
                except ValueError:
                    raise SystemExit(f"abstract gate: tally {path} has no odb_sha256 column in its header")
            continue
        if len(g) > max(cols) and g[cols[0]] == die and g[cols[1]] and re.fullmatch(r"[0-9a-f]{64}", g[cols[2]]):
            out[g[cols[1]]] = g[cols[2]]
    if cols is None:
        raise SystemExit(f"abstract gate: tally {path} has no header line starting 'die<TAB>unit'")
    return out


def check(views_dir, tally, die):
    """-> (n_checked, [refusal strings]).  tally = {unit: sha256}."""
    root = Path(views_dir)
    files = sorted(root.glob("*.lef")) + sorted(root.glob("*/*.lef"))
    bad = []
    for f in files:
        flat = f.parent == root
        try:
            first = f.open().readline()
        except OSError as e:
            bad.append(f"{f}: unreadable ({e})")
            continue
        h = HDR_RE.search(first) if first.startswith("#") else None
        m = NAME_RE.match(f.name)
        if flat and not m:
            bad.append(f"{f.name}: no db sha in the file name (<unit>__db<sha12>.lef)")
            continue
        if not h:
            bad.append(f"{f.relative_to(root)}: no 'unit <u> db_sha256 <64 hex>' header on line 1")
            continue
        unit, sha = h.group("unit"), h.group("sha")
        if m and (m.group("unit") != unit or m.group("s12") != sha[:12]):
            bad.append(f"{f.name}: file name and header disagree (header {unit} {sha[:12]})")
            continue
        want = tally.get(unit)
        if want is None:
            bad.append(f"{f.relative_to(root)}: unit {unit} is not in the tally for die {die}")
        elif want != sha:
            bad.append(f"{f.relative_to(root)}: db sha {sha[:12]} differs from the tally col 9 {want[:12]} of {unit}")
    return len(files), bad


def gate(views_dir, tally_path, die, do_not_count=False):
    """Raise SystemExit (refuse) on any finding unless do_not_count; returns the kit.json record."""
    if not tally_path or not die:
        msg = "abstract gate: --abstract-tally and --abstract-die are required with --views (or --do-not-count for a trial)"
        if do_not_count:
            print("ABSTRACT_SHA_GATE UNCHECKED (DO_NOT_COUNT): " + msg, flush=True)
            return {"status": "UNCHECKED", "do_not_count": True, "why": msg}
        raise SystemExit(msg)
    n, bad = check(views_dir, read_tally(tally_path, die), die)
    rec = {"status": "PASS" if not bad else "FAIL", "checked": n, "refused": bad[:50], "do_not_count": bool(do_not_count)}
    if bad:
        print(f"ABSTRACT_SHA_GATE FAIL: {len(bad)} of {n} abstract(s):\n  " + "\n  ".join(bad[:20]), flush=True)
        if not do_not_count:
            raise SystemExit(f"abstract gate: {len(bad)} abstract(s) do not name the counted db sha (use --do-not-count for a trial)")
    else:
        print(f"ABSTRACT_SHA_GATE PASS: {n} abstract(s) carry the tally's db sha", flush=True)
    return rec
