#!/usr/bin/env python3
"""proof_libs.py -- PROOF-LIBS (COORD 12-25): a kit times its inner cores with the PROVEN liberty of the counted core database.

QC-REBUILD-B found other libraries in all seven of its kits, QC-REBUILD-A in all 32 of one kit: ring landings and lanes were 110 to 196 ps
off in setup and hold.  The proven pairs are listed in CORE-PROOF-LIBS (hub, lanes/evidence/OPEN-BOARD) by the sha256 of the counted database.

Identity is never the name.  A kit does not record the core database, so it is found by the sha256 of the staged LEF (lef_overrides/core_cuts.tsv
names the database of the plan view and of the corrected view), or by the macros/<core>.odb.sha sidecar.  Two that disagree = no identity.

  same library as the proven one   ok
  a proven one exists and differs  replaced (cell name and pins must equal the staged LEF, else stop); old and new sha are logged
                                   and the lib-derived clock latencies of the kit follow.  Once the clock tree is built (4_1_cts.odb) it is too
                                   late: stage 2 / 3 stops with the ways out, stage 1 (routing only) reports it
  no proof row                     warning in a build (core, database, LEF, the missing row), stop in sign-off (signoff.py check proven_libs).
                                   A die listed true in proof_libs_stop.json also stops its builds before a run that detail-routes
Generated SRAM / ROM / PHY masters are not cores and are left out.

  proof_libs.py fill STORE --proof CORE-PROOF-LIBS.tsv --views core_cuts.tsv     (on the hub: the libraries lie there) build / refresh the store
  proof_libs.py check KIT [--goal route] [--late]     run_kit.sh, before the clock tree; rc 0 go on, 18 stop; --late replaces after CTS too
  proof_libs.py report KIT                            the same judgement, nothing is written
  proof_libs.py collect HOST ...                      (on the hub) fetch the missing rows of hosts that cannot reach the hub
  proof_libs.py missing [FILE]                        missing rows by how many kits / instances use the core

Store (one per host, $OT_PROOF_LIB_STORE): proof.tsv, views.tsv, SHA256SUMS, <sha256>/<file>.lib.  Receipt: KIT/proof_libs.json.
Stdlib only; a copy runs inside the kit with python3 -I.
"""
import argparse
import csv
import glob
import hashlib
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
STORE_DEFAULT = "/srv/opentallas-scratch2/claude/proof_lib_store"
SPOOL_DEFAULT = "/srv/opentallas-scratch2/claude/proof_lib_missing.tsv"
HUB, HUB_HOSTNAME = "intel2", "tolerant-swine"
HUB_FILE = "coord/lanes/evidence/OPEN-BOARD/CORE-PROOF-LIBS-MISSING.tsv"      # below ~ of the hub
RECEIPT = "proof_libs.json"
STOP_FILE = "proof_libs_stop.json"
RC_STOP = 18
UNKNOWN_LEF = "no table names the database of this LEF"
DRIFT_PS = 20.0
MISSING_COLS = ("utc", "host", "die", "stage", "where", "kit", "core", "db_sha256", "lef_sha256", "instances", "reason")
UNUSABLE_NAME = re.compile(r"__(INVALID|SUPERSEDED)")
UNUSABLE_NOTE = re.compile(r"\bINVALID\b|\bNOT VALID\b|do not use", re.I)
SHA = re.compile(r"[0-9a-f]{64}")
CORNERS = ("tt", "ff")


class ProofLibError(ValueError):
    pass


def store_dir():
    return Path(os.environ.get("OT_PROOF_LIB_STORE") or STORE_DEFAULT)


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _rows(path):
    lines = [x for x in Path(path).read_text().splitlines() if x.strip() and not x.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t", quoting=csv.QUOTE_NONE))


# ---- tables -------------------------------------------------------------------------------------------------------
def usable(row):
    """a CORE-PROOF-LIBS row that may serve as proof: not marked invalid / superseded, whole shas"""
    return (not UNUSABLE_NAME.search(row["core"]) and not UNUSABLE_NOTE.search(row.get("note") or "")
            and all(SHA.fullmatch(row.get(k) or "") for k in ("counted_db_sha256", "tt_sha256", "ff_sha256")))


def proof_index(rows):
    """-> ({db: dict(core, tt, ff, host_path)}, {db: why no proof}); two usable rows of one database with other libraries prove nothing"""
    good, bad = {}, {}
    for r in rows:
        db = r["counted_db_sha256"]
        if not usable(r):
            bad.setdefault(db, f"the row {r['core']} is marked invalid or superseded")
            continue
        new = dict(core=r["core"], tt=r["tt_sha256"], ff=r["ff_sha256"], host_path=r.get("host_path") or "")
        old = good.get(db)
        if old and (old["tt"], old["ff"], old["core"]) != (new["tt"], new["ff"], new["core"]):
            bad[db] = f"two usable rows name different libraries (tt {old['tt'][:12]} and {new['tt'][:12]})"
        good.setdefault(db, new)
    for db in [d for d, w in bad.items() if w.startswith("two ")]:
        good.pop(db, None)
    return good, {d: w for d, w in bad.items() if d not in good}


def view_rows(path):
    """core_cuts.tsv: name, LEF sha256 of the plan view, LEF sha256 of the corrected view, database sha256 (the header is a comment line)"""
    out = []
    for x in Path(path).read_text().splitlines():
        f = x.split("\t")
        if not x.strip() or x.startswith("#"):
            continue
        if len(f) < 4:
            raise ProofLibError(f"view table {path}: a row has {len(f)} fields, not 4")
        out.append(dict(zip(("name", "base_sha256", "sha256", "db_sha256"), f)))
    return out


def view_index(rows):
    """{LEF sha256: (core, database sha256)} from core_cuts.tsv rows; one LEF sha naming two databases is an error, never a guess"""
    out = {}
    for r in rows:
        core = re.sub(r"\.lef$", "", r["name"])
        for k in ("base_sha256", "sha256"):
            s = r.get(k) or ""
            if not s:
                continue
            if not SHA.fullmatch(s) or not SHA.fullmatch(r["db_sha256"]):
                raise ProofLibError(f"view table row {r['name']}: {k} / db_sha256 is not a sha256")
            if out.setdefault(s, (core, r["db_sha256"])) != (core, r["db_sha256"]):
                raise ProofLibError(f"view table: LEF {s[:12]} ({core}) names two databases")
    return out


class Store:
    def __init__(self, path=None):
        self.path = Path(path or store_dir())
        self.present = (self.path / "proof.tsv").is_file() and (self.path / "views.tsv").is_file()
        self.proof, self.unproven, self.views, self.tables = {}, {}, {}, {}
        if self.present:
            self.proof, self.unproven = proof_index(_rows(self.path / "proof.tsv"))
            self.views = view_index(view_rows(self.path / "views.tsv"))
            self.tables = {n: sha_file(self.path / n) for n in ("proof.tsv", "views.tsv")}

    def lib(self, row, corner):
        """the stored proven library, re-hashed at every use"""
        f = self.path / row[corner] / f"{row['core']}_{corner}.lib"
        if not f.is_file():
            raise ProofLibError(f"proven library {f} is absent in the store on {socket.gethostname()}")
        if sha_file(f) != row[corner]:
            raise ProofLibError(f"stored library {f} does not have its sha256 {row[corner][:12]}")
        return f


def identify(store, core, lef_sha, sidecar=None):
    """-> (database sha256 or None, reason or None)"""
    hit = store.views.get(lef_sha or "")
    db = hit[1] if hit else None
    if hit and hit[0] != core:
        return None, f"the LEF belongs to {hit[0]} in the view table"
    side = sidecar if sidecar and SHA.fullmatch(sidecar) else None
    if db and side and db != side:
        return None, f"the LEF names database {db[:12]}, the .odb.sha sidecar {side[:12]}"
    if not (db or side):
        return None, UNKNOWN_LEF
    return db or side, None


def judge(store, core, lef_sha, sidecar=None):
    """-> dict(core, lef_sha256, db_sha256, proof row or None, reason)"""
    db, why = identify(store, core, lef_sha, sidecar)
    row = store.proof.get(db) if db else None
    if row and row["core"] != core:
        row, why = None, f"the proof row of this database is named {row['core']}"
    if not row and not why:
        why = store.unproven.get(db) or "no CORE-PROOF-LIBS row for this database"
    return dict(core=core, lef_sha256=lef_sha, db_sha256=db, proof=row, reason=why)


# ---- views --------------------------------------------------------------------------------------------------------
def generated(master):
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import merged_drc_record as MDR
    return MDR.generated(master)


def lef_cell(text):
    """(macro name, {signal pin}, {supply pin})"""
    macros = re.findall(r"^\s*MACRO\s+(\S+)", text, re.M)
    if len(macros) != 1:
        raise ProofLibError(f"the LEF holds {len(macros)} macros")
    sig, pg = set(), set()
    for m in re.finditer(r"^\s*PIN\s+(\S+)(.*?)^\s*END\s+\1\s*$", text, re.M | re.S):
        (pg if re.search(r"\bUSE\s+(POWER|GROUND)\b", m[2]) else sig).add(m[1])
    return macros[0], sig, pg


def lib_cell(text):
    cells = re.findall(r'^\s*cell\s*\(\s*"?([^")]+?)"?\s*\)', text, re.M)
    return cells, set(re.findall(r'^\s*pin\s*\(\s*"?([^")]+?)"?\s*\)', text, re.M))


def view_problems(lef_text, lib_text):
    """[why the library does not describe the staged LEF]"""
    name, sig, pg = lef_cell(lef_text)
    cells, pins = lib_cell(lib_text)
    if cells != [name]:
        return [f"library cell {cells} is not the LEF macro {name}"]
    pins -= pg
    out = []
    for a, b, t in ((sig, pins, "LEF pins missing in the library"), (pins, sig, "library pins missing in the LEF")):
        if a - b:
            out.append(f"{len(a - b)} {t}: {' '.join(sorted(a - b)[:4])}")
    return out


def kit_cores(kit):
    """[(core, LEF path, {corner: staged library})] of every inner core of the kit (generated memories left out)"""
    out = []
    for lef in sorted((Path(kit) / "macros").glob("*.lef")):
        core = lef.stem
        libs = {}
        for c, names in (("tt", (f"{core}_tt.lib", f"{core}_typ.lib", f"{core}.lib")), ("ff", (f"{core}_ff.lib",))):
            f = next((lef.with_name(n) for n in names if lef.with_name(n).is_file()), None)
            if f:
                libs[c] = f
        if libs and not generated(core):
            out.append((core, lef, libs))
    return out


# ---- clock latencies ----------------------------------------------------------------------------------------------
def lib_clocks(path):
    """cores.lib_clocks when present (generation), else the same reading: {clock pin: (min rise, max rise) ps}"""
    text = Path(path).read_text(errors="replace")
    m = re.search(r'time_unit\s*:\s*"?1(ps|ns)"?', text)
    k = 1000.0 if m and m[1] == "ns" else 1.0
    out = {}
    marks = list(re.finditer(r'^\s*(?:pin|bus)\s*\(\s*"?([^")]+?)"?\s*\)\s*\{', text, re.M))
    for i, p in enumerate(marks):
        body = text[p.end():marks[i + 1].start() if i + 1 < len(marks) else len(text)]
        if not re.search(r"^\s*clock\s*:\s*true\s*;", body, re.M):
            continue
        v = {}
        for kind in ("min", "max"):
            t = re.search(kind + r"_clock_tree_path\s*;(.*?)(?:timing_type|\Z)", body, re.S)
            r = t and re.search(r'cell_rise\s*\([^)]*\)\s*\{\s*values\s*\(\s*"([-\d.eE+]+)', t[1])
            v[kind] = float(r[1]) * k if r else None
        if v["max"] is not None:
            out[p[1]] = (v["min"] if v["min"] is not None else v["max"], v["max"])
    return out


def latency_rows(kit, rows):
    """generation: the legacy rows that carry the plan library's max insertion take it from the library the kit was given instead"""
    swapped = {r["core"] for r in read_receipt(kit).get("cores", []) if r["status"] == "replaced"}
    cache = {}
    for r in rows:
        if r.get("module") in swapped:
            c = r["module"]
            if c not in cache:
                import cores
                cache[c] = cores.lib_clocks(kit_lib(kit, c, "tt"))
            v = cache[c].get(r["pin"])
            if v:
                r.update(rise_ps=round(v["rise"], 2), fall_ps=round(v["fall"], 2))
    return rows


def kit_lib(kit, core, corner):
    return next((d for c, _l, libs in kit_cores(kit) if c == core for k, d in libs.items() if k == corner), None)


def refresh_latency(kit, cores_):
    """a library replaced AFTER generation: a legacy row of core_latency.txt / .json without a tap ('grid') that holds the max insertion of the library
    kept in macros_replaced/ takes the one of the library now staged (also when an earlier run stopped half way).  Tapped rows hold the PLAN's
    insertion, a row with another value was set on purpose: both stay, latency_drift reports the first kind. -> [changes]"""
    kit, out = Path(kit), []
    fj, ft = kit / "core_latency.json", kit / "core_latency.txt"
    if not (fj.is_file() and ft.is_file()):
        return out
    doc, text = json.loads(fj.read_text()), ft.read_text()
    was = {c: [lib_clocks(f) for f in (kit / "macros_replaced").glob(f"*/{kit_lib(kit, c, 'tt').name}")] for c in cores_ if kit_lib(kit, c, "tt")}
    now = {c: lib_clocks(kit_lib(kit, c, "tt")) for c, old in was.items() if old}
    for r in doc.get("rows", []):
        v = now.get(r.get("module"), {}).get(r["pin"])
        if not v or r.get("tap") != "grid" or r.get("basis") != "legacy_etm_max_bound" or abs(v[1] - r["rise_ps"]) < 0.01 \
                or not any(r["pin"] in o and abs(o[r["pin"]][1] - r["rise_ps"]) < 0.01 for o in was[r["module"]]):
            continue
        val = round(v[1], 2)
        old, new = f"{r['inst']} {r['pin']} {r['rise_ps']:g} grid\n", f"{r['inst']} {r['pin']} {val:g} grid\n"
        if text.count(old) != 1:
            raise ProofLibError(f"core_latency.txt has no single row '{old.strip()}': the latencies of the kit cannot follow the library")
        text = text.replace(old, new)
        out.append(dict(inst=r["inst"], pin=r["pin"], old_ps=r["rise_ps"], new_ps=val))
        r["rise_ps"] = val
    if out:
        _write(ft, text)
        _write(fj, json.dumps(doc, indent=1) + "\n")
    return out


def latency_drift(kit, cores_):
    """[rows whose PLANNED insertion lies more than DRIFT_PS outside the min..max of the library]: the plan's tap offset is stale"""
    fj, out = Path(kit) / "core_latency.json", []
    if not fj.is_file():
        return out
    cache = {}
    for r in json.loads(fj.read_text()).get("rows", []):
        c = r.get("module")
        if c not in cores_ or r.get("tap") == "grid":
            continue
        if c not in cache:
            f = kit_lib(kit, c, "tt")
            cache[c] = lib_clocks(f) if f else {}
        v = cache[c].get(r["pin"])
        if v and not (v[0] - DRIFT_PS <= r["rise_ps"] <= v[1] + DRIFT_PS):
            out.append(dict(inst=r["inst"], core=c, pin=r["pin"], planned_ps=r["rise_ps"], lib_min_ps=round(v[0], 1), lib_max_ps=round(v[1], 1)))
    return out


# ---- the kit ------------------------------------------------------------------------------------------------------
def _write(path, text):
    t = Path(f"{path}.partial")
    t.write_text(text)
    os.replace(t, path)


def read_receipt(kit):
    try:
        return json.loads((Path(kit) / RECEIPT).read_text())
    except (OSError, ValueError):
        return {}


def stop_switch(die):
    """proof_libs_stop.json {die: true}: the die's list is complete, a missing row stops its builds"""
    f = HERE / STOP_FILE
    return bool(f.is_file() and json.loads(f.read_text()).get(die or "") is True)


def judge_kit(kit, store, sources=None):
    """[judge(...) + files {corner: path}, status proven | differs | no_proof] of every inner core.  SOURCES {core: view LEF the kit's LEF was made
    from}: a kit step may have rewritten the staged LEF; the receipt keeps that identity for the later checks"""
    kept = {(r["core"], r["lef_sha256"]): r.get("db_sha256") for r in read_receipt(kit).get("cores", [])}
    out = []
    for core, lef, libs in kit_cores(kit):
        side = lef.with_suffix(".odb.sha")
        sha = sha_file(lef)
        r = judge(store, core, sha, side.read_text().split()[0] if side.is_file() and side.read_text().strip() else None)
        if r["reason"] == UNKNOWN_LEF:
            src = (sources or {}).get(core)
            db = judge(store, core, sha_file(src))["db_sha256"] if src else kept.get((core, sha))
            if db:
                r = dict(judge(store, core, None, db), lef_sha256=sha)
        have = {c: sha_file(f) for c, f in libs.items()}
        r.update(files=libs, have=have)
        r["status"] = "no_proof" if not r["proof"] else "proven" if all(have[c] == r["proof"][c] for c in have) else "differs"
        out.append(r)
    return out


def record_exchange(kit, libs):
    """LIB_EXCHANGE.json, the form the lanes' own exchange writes: a list, one entry per exchange.  macro_ff_pre_grt.tcl accepts a library that differs from
    the generator's only when it is the last one recorded here.  Written before the files: a run that stops in between leaves a record, never an unrecorded file"""
    if not libs:
        return
    p = Path(kit) / "LIB_EXCHANGE.json"
    old = json.loads(p.read_text()) if p.is_file() else []
    t = p.with_name(p.name + ".partial")
    t.write_text(json.dumps(old + [dict(time=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), why="PROOF-LIBS: the proven libraries of the counted databases", libs=libs)], indent=1) + "\n")
    os.replace(t, p)


def replace_libs(kit, store, found, keep_old=True, log=print):
    """put the proven libraries in place of the staged ones for every row that differs.  All of them are checked against the staged LEFs before the
    first is written; the file time stays (make would redo synthesis for a newer library)"""
    new = []
    for r in found:
        lef = (Path(kit) / "macros" / f"{r['core']}.lef").read_text()
        for c, f in r["files"].items():
            if r["have"][c] == r["proof"][c]:
                continue
            s = store.lib(r["proof"], c)
            bad = view_problems(lef, s.read_text(errors="replace"))
            if bad:
                raise ProofLibError(f"{r['core']} {c}: the proven library {r['proof'][c][:12]} does not fit the staged LEF: " + "; ".join(bad))
            new.append((r, c, f, s))
    record_exchange(kit, [dict(lib=f.name, before=r["have"][c], after=r["proof"][c]) for r, c, f, s in new])
    for r, c, f, s in new:
        st = f.stat()
        if keep_old:
            old = Path(kit) / "macros_replaced" / r["have"][c]
            old.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, old / f.name)
        t = f.with_name(f.name + ".partial")
        shutil.copyfile(s, t)
        os.utime(t, ns=(st.st_atime_ns, st.st_mtime_ns))
        os.replace(t, f)
        r.setdefault("replaced", {})[c] = dict(old=r["have"][c], new=r["proof"][c])
        r["status"] = "replaced"
        log(f"OT_PROOF_LIBS REPLACED {r['core']} {c} {r['have'][c]} -> {r['proof'][c]} (database {r['db_sha256']})")


def missing_text(r):
    return (f"{r['core']}: {r['reason']}; database {r['db_sha256'] or 'unknown'}, LEF {r['lef_sha256']}; "
            f"missing: a CORE-PROOF-LIBS row '{r['core']}' for " + (f"counted_db_sha256 {r['db_sha256']}" if r["db_sha256"] else "its counted database, and a core_cuts.tsv row for this LEF"))


def _receipt(kit, store, found, die, instances, extra):
    old = read_receipt(kit)
    n = instances or {r["core"]: r.get("instances", 1) for r in old.get("cores", [])}
    was = {r["core"]: r for r in old.get("cores", [])}
    rows = []
    for r in found:
        d = dict(core=r["core"], status=r["status"], instances=n.get(r["core"], 1), lef_sha256=r["lef_sha256"], db_sha256=r["db_sha256"],
                 libs={c: dict(sha256=r["proof"][c] if r["status"] == "replaced" else h) for c, h in r["have"].items()})
        if r["status"] == "replaced":
            d["replaced"] = r["replaced"]
        elif r["status"] == "proven" and "replaced" in was.get(r["core"], {}):
            d.update(status="replaced", replaced=was[r["core"]]["replaced"])
        if r["reason"]:
            d["reason"] = r["reason"]
        rows.append(d)
    die = die or old.get("die")
    rec = dict(schema="opentallas.proof_libs.v1", die=die, build_stop=old.get("build_stop", stop_switch(die)), store=str(store.path) if store.present else None,
               tables=store.tables, cores=rows, latency_updates=old.get("latency_updates", []) + extra.get("latency_updates", []),
               latency_drift=extra.get("latency_drift", []))
    _write(Path(kit) / RECEIPT, json.dumps(rec, indent=1) + "\n")
    return rec


def stage_kit(kit, die=None, instances=None, sources=None, log=print):
    """generation, after the last step that writes macros/*.lef and before the clock latencies: replace what differs, name what has no proof"""
    store = Store()
    found = judge_kit(kit, store, sources) if store.present else []
    if not store.present:
        if not kit_cores(kit):
            return {}
        log(f"OT_PROOF_LIBS WARNING {Path(kit).name}: the store {store.path} is absent on this host or not visible in this sandbox: the child libraries were NOT compared with the proven ones")
    if store.present and not found:
        return {}
    replace_libs(kit, store, [r for r in found if r["status"] == "differs"], keep_old=False, log=log)      # the plan's view still holds the old one
    for r in found:
        if r["status"] == "no_proof":
            log("OT_PROOF_LIBS WARNING no proven library: " + missing_text(r))
    return _receipt(kit, store, found, die, instances, {})


def finish_latency(kit, log=print):
    """generation, after core_latency_files: record and name the tap offsets of the plan that the libraries no longer support"""
    rec = read_receipt(kit)
    if not rec:
        return
    rec["latency_drift"] = latency_drift(kit, {r["core"] for r in rec["cores"] if r["status"] != "no_proof"})
    _write(Path(kit) / RECEIPT, json.dumps(rec, indent=1) + "\n")
    _log_drift(rec, log)


def _log_drift(rec, log):
    for d in rec["latency_drift"]:
        log(f"OT_PROOF_LIBS LATENCY {d['inst']}/{d['pin']} ({d['core']}): the plan's tap insertion {d['planned_ps']:g} ps lies outside the proven library's "
            f"{d['lib_min_ps']:g} to {d['lib_max_ps']:g} ps: the plan owner has to re-derive the tap offset")


def stage_of(kit):
    v = os.environ.get("OT_STAGE")
    if not v:
        try:
            v = (Path(kit) / "stage").read_text().split()[0]
        except (OSError, IndexError):
            v = "1"
    return v


def _results(kit, *names):
    return [f for n in names for f in glob.glob(f"{glob.escape(str(kit))}/run/results/asap7/*/base/{n}")]


def check(kit, goal="route", late=False, write=True, log=print):
    """run_kit.sh, at every start -> 0 or RC_STOP"""
    kit, store = Path(kit), Store()
    rec, stage = read_receipt(kit), stage_of(kit)
    stop_build = bool(rec.get("build_stop")) and goal in ("route", "finish") and not _results(kit, "5_2_route.odb", "5_route.odb", "6_final.odb")
    if not store.present:
        log(f"OT_PROOF_LIBS WARNING {kit.name}: the store {store.path} is absent on {socket.gethostname()}: the child libraries were NOT compared with the proven ones")
        if stop_build and kit_cores(kit):
            log(f"PROOF-LIBS FAIL {rec['die']} stops builds without proof and the store is absent on this host")
            return RC_STOP
        return 0
    found = judge_kit(kit, store)
    rc, todo = 0, []
    cts = _results(kit, "4_1_cts.odb", "4_cts.odb")
    for r in [r for r in found if r["status"] == "differs"]:
        diff = ", ".join(f"{c} {r['have'][c][:12]} -> {r['proof'][c][:12]}" for c in r["have"] if r["have"][c] != r["proof"][c])
        if not write:
            log(f"PROOF-LIBS DIFFERS {r['core']}: {diff} (database {r['db_sha256']})")
            rc = RC_STOP
        elif cts and not late:
            text = (f"{r['core']}: the kit's library is not the proven one ({diff}) and the clock tree is already built ({Path(cts[0]).name}): a replacement now is too late "
                    f"for it.  Rebuild from the clock tree (move the 4_* results away and start again), or time the database as it is: proof_libs.py check KIT --late")
            if stage in ("2", "3"):
                log("PROOF-LIBS FAIL " + text)
                rc = RC_STOP
            else:
                log("STAGE1-ADVISORY PROOF-LIBS: " + text)
        else:
            todo.append(r)
    if rc == 0:
        replace_libs(kit, store, todo, log=log)
    lost = [r for r in found if r["status"] == "no_proof"]
    for r in lost:
        log(("PROOF-LIBS FAIL " if stop_build else "OT_PROOF_LIBS WARNING ") + "no proven library: " + missing_text(r))
        rc = RC_STOP if stop_build else rc
    if not write:
        return rc
    known = {r["core"] for r in found if r["proof"] and r["status"] != "differs"}
    upd = refresh_latency(kit, known)
    for u in upd:
        log(f"OT_PROOF_LIBS LATENCY {u['inst']}/{u['pin']} {u['old_ps']:g} -> {u['new_ps']:g} ps in core_latency.txt")
    rec = _receipt(kit, store, found, None, None, dict(latency_updates=upd, latency_drift=latency_drift(kit, known)))
    _log_drift(rec, log)
    n = {r["core"]: r["instances"] for r in rec["cores"]}
    send_missing([dict(die=rec["die"], stage=stage, where="build", kit=str(kit.resolve()), instances=n[r["core"]], **{k: r[k] for k in ("core", "db_sha256", "lef_sha256", "reason")}) for r in lost], log)
    return rc


# ---- sign-off -----------------------------------------------------------------------------------------------------
def signoff_verdict(children, kit=None, log=None):
    """signoff.py checks.proven_libs from the record's children block (master, libs {corner: sha256} consumed, lef_sha256, odb_sha256): PASS only
    when every inner core was timed with its proven library in every corner that has one"""
    store, out = Store(), dict(rule="COORD 12-25: a sign-off without the proven child libraries is not one", cores=[], problems=[])
    masters = [m for m in (children or {}).get("masters", []) if not generated(m["master"])]
    if not masters:
        return dict(out, verdict="PASS", note="no inner core")
    if not store.present:
        return dict(out, verdict="NOT RUN", problems=[f"store {store.path} absent on {socket.gethostname()} (proof_libs.py fill)"])
    kept = {(r["core"], r["lef_sha256"]): r.get("db_sha256") for r in read_receipt(kit).get("cores", [])} if kit else {}
    lost = []
    for m in masters:
        core, lef = re.sub(r"\.lib(\.gz)?$", "", m["master"]), m.get("lef_sha256")
        r = judge(store, core, lef, m.get("odb_sha256") or kept.get((core, lef)))
        wrong = [f"{c} {h[:12]}, proven {r['proof'][c][:12]}" for c, h in sorted(m["libs"].items()) if r["proof"] and c in CORNERS and h != r["proof"][c]]
        out["cores"].append(dict(core=core, db_sha256=r["db_sha256"], status="no_proof" if not r["proof"] else "differs" if wrong else "proven"))
        if not r["proof"]:
            out["problems"].append("no proven library: " + missing_text(r))
            lost.append(r)
        elif wrong:
            out["problems"].append(f"{core} timed with another library than the proven one ({'; '.join(wrong)})")
    if lost and kit:
        n = {r["core"]: r.get("instances", 1) for r in read_receipt(kit).get("cores", [])}
        send_missing([dict(die=read_receipt(kit).get("die"), stage=stage_of(kit), where="signoff", kit=str(kit), instances=n.get(r["core"], 1),
                           **{k: r[k] for k in ("core", "db_sha256", "lef_sha256", "reason")}) for r in lost], log or (lambda *_: None))
    return dict(out, verdict="FAIL" if out["problems"] else "PASS", tables=store.tables)


# ---- the list of missing rows -------------------------------------------------------------------------------------
def _line(d):
    return "\t".join(re.sub(r"\s+", " ", str(d.get(k) if d.get(k) is not None else "-")) for k in MISSING_COLS) + "\n"


def _key(line):
    f = line.rstrip("\n").split("\t")
    return tuple(f[i] for i in (1, 4, 5, 6, 8)) if len(f) == len(MISSING_COLS) else None      # host, where, kit, core, LEF


def _append(path, lines):
    """append the lines whose key the file lacks -> those lines"""
    have = {_key(x) for x in Path(path).read_text().splitlines()} if Path(path).is_file() else set()
    new = [x for x in lines if _key(x) and _key(x) not in have]
    if new:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        with open(path, "a") as f:
            f.write("".join(new))
    return new


def send_missing(rows, log=print):
    """each missing row once into the host's own list, and from there to the hub's; a hub out of reach never fails a run (the hub's `collect` fetches it)"""
    if os.environ.get("PYTEST_CURRENT_TEST") and not os.environ.get("OT_PROOF_LIB_MISSING"):
        return
    try:
        now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        host = socket.gethostname().split(".")[0]
        new = _append(os.environ.get("OT_PROOF_LIB_MISSING") or SPOOL_DEFAULT, [_line(dict(r, utc=now, host=host)) for r in rows])
        if not new:
            return
        if host == HUB_HOSTNAME:
            _append(Path.home() / HUB_FILE, new)
            return
        p = subprocess.run(["timeout", "20", "ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", "-o", "ControlPath=none", HUB, f"cat >> ~/{HUB_FILE}"],
                           input="".join(new), capture_output=True, text=True, timeout=30)
        if p.returncode:
            log(f"OT_PROOF_LIBS note: the hub was not reached; {len(new)} missing rows wait in the host's list")
    except (OSError, subprocess.SubprocessError) as e:
        log(f"OT_PROOF_LIBS note: missing rows not sent ({type(e).__name__}); they are in the kit's {RECEIPT}")


def collect(hosts, log=print):
    n = 0
    for h in hosts:
        p = subprocess.run(["timeout", "40", "ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", h, f"cat {SPOOL_DEFAULT} 2>/dev/null || true"], capture_output=True, text=True)
        if p.returncode:
            log(f"PROOF-LIBS collect {h}: not reached")
            continue
        n += len(_append(Path.home() / HUB_FILE, p.stdout.splitlines(keepends=True)))
    log(f"PROOF-LIBS collect: {n} new rows in ~/{HUB_FILE}")


def missing_table(path):
    """[(kits, instances, core, database, LEF, dies)], the most used core first"""
    use = {}
    for x in Path(path).read_text().splitlines():
        if _key(x):
            d = dict(zip(MISSING_COLS, x.split("\t")))
            u = use.setdefault((d["core"], d["db_sha256"], d["lef_sha256"]), ({}, set()))
            u[0][Path(d["kit"]).name] = int(d["instances"]) if d["instances"].isdigit() else 1
            u[1].add(d["die"])
    return sorted(((len(k), sum(k.values()), *c, ",".join(sorted(dies))) for c, (k, dies) in use.items()), key=lambda r: (-r[0], -r[1], r[2]))


# ---- the store ----------------------------------------------------------------------------------------------------
def fill(store, proof, views, log=print):
    """build / refresh STORE from the two tables; the libraries are read from host_path and hashed.  A row whose files are not here is named and left
    out of proof.tsv (its core then counts as not proven), never half taken -> number of rows left out"""
    store = Path(store)
    rows = _rows(proof)
    good, _bad = proof_index(rows)
    view_index(view_rows(views))                                          # refuses an ambiguous table before anything is written
    store.mkdir(parents=True, exist_ok=True)
    here, lost, sums = socket.gethostname().split(".")[0], [], []
    for db, r in sorted(good.items(), key=lambda x: x[1]["core"]):
        host, _, ff = r["host_path"].partition(":")
        for c in CORNERS:
            dst = store / r[c] / f"{r['core']}_{c}.lib"
            src = Path(re.sub(r"_ff\.lib$", f"_{c}.lib", ff))
            if not dst.is_file() or sha_file(dst) != r[c]:
                if not src.is_file() or sha_file(src) != r[c]:
                    lost.append(db)
                    log(f"PROOF-LIBS fill: {r['core']} {c} {r[c][:12]}: {r['host_path']} is {'another file' if src.is_file() else 'not on ' + here}; the row is left out")
                    break
                dst.parent.mkdir(exist_ok=True)
                shutil.copyfile(src, f"{dst}.partial")
                os.replace(f"{dst}.partial", dst)
            sums.append(f"{r[c]}  {r[c]}/{dst.name}\n")
    keep = [r for r in rows if r["counted_db_sha256"] not in lost]
    cols = ("core", "counted_db_sha256", "ff_sha256", "tt_sha256", "host_path", "note")
    _write(store / "views.tsv", Path(views).read_text())
    _write(store / "proof.tsv", "\t".join(cols) + "\n" + "".join("\t".join(r.get(c) or "" for c in cols) + "\n" for r in keep))
    sums += [f"{sha_file(store / n)}  {n}\n" for n in ("proof.tsv", "views.tsv")]
    _write(store / "SHA256SUMS", "".join(sorted(set(sums))))
    log(f"PROOF-LIBS fill: {len(good) - len(set(lost))} proven databases, {len(set(sums)) - 2} libraries in {store}; {len(set(lost))} rows left out")
    return len(set(lost))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("fill")
    p.add_argument("store")
    p.add_argument("--proof", required=True)
    p.add_argument("--views", required=True)
    for n in ("check", "report"):
        p = sp.add_parser(n)
        p.add_argument("kit")
        p.add_argument("--goal", default="route")
        p.add_argument("--late", action="store_true")
    p = sp.add_parser("collect")
    p.add_argument("host", nargs="+")
    p = sp.add_parser("missing")
    p.add_argument("file", nargs="?", default=str(Path.home() / HUB_FILE))
    a = ap.parse_args(argv)
    try:
        if a.cmd == "fill":
            return 1 if fill(a.store, a.proof, a.views) else 0
        if a.cmd == "collect":
            return collect(a.host) or 0
        if a.cmd == "missing":
            print("kits\tinstances\tcore\tdb_sha256\tlef_sha256\tdies")
            for r in missing_table(a.file):
                print("\t".join(map(str, r)))
            return 0
        return check(a.kit, a.goal, late=a.late, write=a.cmd == "check")
    except ProofLibError as e:
        print(f"PROOF-LIBS FAIL {e}")
        return RC_STOP


if __name__ == "__main__":
    sys.exit(main())
