#!/usr/bin/env python3
"""macro_ff_refresh.py -- bring KIT/macro_ff_pre_grt.tcl in line with the macro libraries that lie in the kit now.

gen_phys.py writes that file when the kit is generated.  It names every macro cell as LIBRARY/CELL and stops the FF hold repair before global
route when the loaded cell has another name.  Whoever swaps in proven child libraries afterwards (library X_ff instead of X) runs into
"MACRO_FF wrong or ambiguous cell X" although the libraries are right.  QC-REBUILD-B, cbn_q00__cldbcda913, 12-25.

  macro_ff_refresh.py KIT --proof CORE-PROOF-LIBS.tsv             compare the libraries with the list, then rewrite the names
  macro_ff_refresh.py KIT --proof CORE-PROOF-LIBS.tsv --check     compare only, nothing is written

Each macro needs its FF and its TT library in the kit, each with exactly that cell, and both checksums from ONE row of the list.  Otherwise
nothing is written.  --accept-unproven CORE lets one named core through; the receipt says so.  Only the cell names in the file change: lines
that other tools added stay, and so does the file's time (a newer file could make a build step run again).
The list does not say which core database this kit was built with; the receipt names the database of the matching row, compare it yourself.
Receipt: KIT/macro_ff_refresh.json.  The first version of the file stays as macro_ff_pre_grt.tcl.orig.

exit 0 in line (or rewritten)   1 kit or list not usable   3 --check: the names are out of date   4 a library is not proven
Stdlib only.  gen_phys.py builds the file with the same functions.
"""
import argparse
import csv
import gzip
import hashlib
import json
import os
import re
import shutil
import sys
import time
from pathlib import Path

GUARD = "macro_ff_pre_grt.tcl"
RECEIPT = "macro_ff_refresh.json"
_GUARD_LINE = re.compile(r'^if \{\[llength \$cells\] != 1 \|\| \[get_full_name \[lindex \$cells 0\]\] ne "([^"/]+)/([^"]+)"\} '
                         r'\{error "MACRO_FF wrong or ambiguous cell ([^"]+)"\}$')
_BAD_ROW = re.compile(r"__(INVALID|SUPERSEDED)|\bINVALID\b|\bNOT VALID\b|do not use", re.I)


def guard_line(master, cell):
    return (f'if {{[llength $cells] != 1 || [get_full_name [lindex $cells 0]] ne "{cell}"}} '
            f'{{error "MACRO_FF wrong or ambiguous cell {master}"}}')


def guard_text(expected):
    """the whole file for {master: LIBRARY/CELL}"""
    out = ['if {$::env(CORNER) ne "BC" || $::env(CORNERS) ne "bc"} {error "MACRO_FF wrong repair mode"}']
    for master, cell in sorted(expected.items()):
        out += [f"set cells [get_lib_cells -quiet */{master}]", guard_line(master, cell)]
    out += ['puts "MACRO_FF actual FF master inventory PASS"', 'source $::env(OT_MACRO_FF_BASE_PRE_GRT)']
    return "\n".join(out) + "\n"


def lib_text(path):
    return gzip.open(path, "rt").read() if Path(path).suffix == ".gz" else Path(path).read_text()


def library_cells(paths, masters, corner="FF", sources=None):
    """{master: LIBRARY/CELL} from the Liberty files; a master in no file or in two files is an error.  sources collects {master: file}"""
    expected = {}
    for path in paths:
        text = lib_text(path)
        library = re.search(r'\blibrary\s*\(\s*"?([^\s")]+)', text)
        if not library:
            raise ValueError(f"{corner} repair: no Liberty library in {path}")
        for master in sorted(set(masters)):
            if re.search(r'\bcell\s*\(\s*"?' + re.escape(master) + r'"?\s*\)', text):
                if master in expected:
                    raise ValueError(f"{corner} repair: duplicate timing master {master}")
                expected[master] = f"{library[1]}/{master}"
                if sources is not None:
                    sources[master] = Path(path)
    missing = set(masters) - expected.keys()
    if missing:
        raise ValueError(f"{corner} repair: missing actual {corner} macro cells {sorted(missing)}")
    return expected


def guard_names(text):
    """{master: LIBRARY/CELL} as the file has it"""
    out = {}
    for ln in text.splitlines():
        m = _GUARD_LINE.match(ln)
        if m:
            if m[2] != m[3] or m[3] in out:
                raise ValueError(f"{GUARD}: unexpected line for {m[3]}")
            out[m[3]] = f"{m[1]}/{m[2]}"
    if not out or text.count("MACRO_FF wrong or ambiguous cell") != len(out):
        raise ValueError(f"{GUARD}: not in the form gen_phys.py writes; nothing is changed")
    return out


def renamed(text, expected):
    """the text with the cell names of `expected`; every other line stays"""
    out = []
    for ln in text.splitlines(keepends=True):
        m = _GUARD_LINE.match(ln.rstrip("\n"))
        out.append(guard_line(m[3], expected[m[3]]) + "\n" if m else ln)
    return "".join(out)


def kit_libs(kd, corner):
    """the kit's own macro libraries of config.mk (BC_LIB_FILES / TC_LIB_FILES, last assignment)"""
    var = {"ff": "BC_LIB_FILES", "tt": "TC_LIB_FILES"}[corner]
    rows = re.findall(rf"^(?:override\s+)?export\s+{var}\s*:?=\s*(.*)$", (kd / "config.mk").read_text(), re.M)
    if not rows:
        raise ValueError(f"config.mk sets no {var}")
    paths = [kd / "macros" / Path(w).name for w in rows[-1].split() if w.startswith("/work/macros/")]
    gone = [p.name for p in paths if not p.is_file()]
    if gone:
        raise ValueError(f"{var} names libraries that are not in the kit: {gone}")
    return paths


def proof_rows(paths):
    rows = []
    for p in paths:
        lines = [x for x in Path(p).read_text().splitlines() if x.strip() and not x.startswith("#")]
        got = list(csv.DictReader(lines, delimiter="\t", quoting=csv.QUOTE_NONE))
        need = {"core", "counted_db_sha256", "ff_sha256", "tt_sha256"}
        if not got or not need <= set(got[0]):
            raise ValueError(f"{p}: not a CORE-PROOF-LIBS list (needs rows with {sorted(need)})")
        rows += got
    return rows


def proof_of(core, ff, tt, rows):
    """-> (counted database or None, why not)"""
    mine = [r for r in rows if r["core"] == core and not _BAD_ROW.search(r["core"] + " " + (r.get("note") or ""))]
    dbs = sorted({r["counted_db_sha256"] for r in mine if r["ff_sha256"] == ff and r["tt_sha256"] == tt})
    if len(dbs) == 1:
        return dbs[0], ""
    if dbs:
        return None, f"the list names {len(dbs)} databases for these two libraries"
    if not mine:
        return None, "the list has no valid row of this core"
    has = [c for c, s in (("ff", ff), ("tt", tt)) if any(r[f"{c}_sha256"] == s for r in mine)]
    if len(has) == 2:
        return None, "ff and tt are from different rows of the list"
    return None, f"{' and '.join(c for c in ('ff', 'tt') if c not in has)} differ(s) from every row of this core"


def refresh(kd, proof, accept=(), write=True):
    """-> (exit code, receipt)"""
    kd = Path(kd)
    path = kd / GUARD
    text = path.read_text()
    old = guard_names(text)
    ffs, tts = {}, {}
    new = library_cells(kit_libs(kd, "ff"), old, "FF", ffs)
    library_cells(kit_libs(kd, "tt"), old, "TT", tts)
    rows = proof_rows(proof)
    unknown = sorted(set(accept) - set(old))
    if unknown:
        raise ValueError(f"--accept-unproven names cores that are not in the kit: {unknown}")
    cores, bad = {}, []
    for c in sorted(old):
        ff, tt = (hashlib.sha256(d[c].read_bytes()).hexdigest() for d in (ffs, tts))
        db, why = proof_of(c, ff, tt, rows)
        cores[c] = dict(was=old[c], now=new[c], ff=ff, tt=tt, proven_db=db, why=why, accepted=db is None and c in accept)
        if db is None and c not in accept:
            bad.append(c)
    stale = [c for c in sorted(old) if old[c] != new[c]]
    rec = dict(utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), proof=[dict(path=str(p), sha256=hashlib.sha256(
        Path(p).read_bytes()).hexdigest()) for p in proof], out_of_date=stale, not_proven=bad, cores=cores, written=False)
    if bad:
        return 4, rec
    if not write:
        return (3 if stale else 0), rec
    if stale:
        st = path.stat()
        orig = kd / (GUARD + ".orig")
        if not orig.exists():
            shutil.copy2(path, orig)
        tmp = kd / (GUARD + ".new")
        tmp.write_text(renamed(text, new))
        shutil.copymode(path, tmp)
        os.utime(tmp, ns=(st.st_atime_ns, st.st_mtime_ns))
        os.replace(tmp, path)
        rec["written"] = True
    (kd / RECEIPT).write_text(json.dumps(rec, indent=1) + "\n")
    return 0, rec


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("kit")
    a.add_argument("--proof", action="append", required=True, help="CORE-PROOF-LIBS list (repeatable)")
    a.add_argument("--accept-unproven", action="append", default=[], metavar="CORE")
    a.add_argument("--check", action="store_true")
    a = a.parse_args(argv)
    try:
        rc, rec = refresh(a.kit, a.proof, a.accept_unproven, not a.check)
    except (ValueError, OSError) as e:
        print(f"MACRO-FF-REFRESH ERROR {e}; nothing was written", file=sys.stderr)
        return 1
    for c, r in rec["cores"].items():
        state = f"proven, database {r['proven_db'][:12]}" if r["proven_db"] else ("ACCEPTED UNPROVEN" if r["accepted"] else "NOT PROVEN") + f": {r['why']}"
        print(f"MACRO-FF-REFRESH {c} ff {r['ff'][:12]} tt {r['tt'][:12]} {state}" + (f" | name {r['was']} -> {r['now']}" if r["was"] != r["now"] else ""))
    print({0: "MACRO-FF-REFRESH OK " + ("names rewritten" if rec["written"] else "names in line, file unchanged"),
           3: f"MACRO-FF-REFRESH OUT OF DATE {len(rec['out_of_date'])} names; the FF repair would stop",
           4: f"MACRO-FF-REFRESH STOP {len(rec['not_proven'])} cores not proven; nothing was written"}[rc])
    return rc


if __name__ == "__main__":
    sys.exit(main())
