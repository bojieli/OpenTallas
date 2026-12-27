#!/usr/bin/env python3
"""Hard stop for the QC su lane cores with loadable memory wait (rtl/physical/qfd_dv_lane_h_su_waitp.sv).

These cores report a lasting fault until the start program has loaded and checked three values per lane, and a value that does not
fit the die's transport stages reads wrong words.  The bind calls this check with
  --src FILE...       bound RTL (all files that hold modules qfd_qc_su_lane_w_l<k>)
  --landing FILE      the bind's own landing file; its sha256 must be the one the boot table was computed from
  --landed FILE       {"landing_sha256": .., "slices": {S: [{lane, command, request, answer, answer_added, wrom_request, wrom_answer, wrom_answer_added}]}}
  --table FILE        {"landing_sha256": .., "slices": {S: [{lane, wait, req_pad, wrom_pad}]}}
  --program FILE      {"slices": {S: [hex su words in execution order]}}
Rules: 1 all eight lanes have the new head or none; 2 table complete; 3 values in range; 4 wait = request + 5 + req_pad + answer +
answer_added, and command + request + req_pad equal in all lanes (the memories take their row from lane 0); 5 the first five su
instructions are exactly start_program(table); 6 LANE_ID = lane; 7 WROM data arrives one clock after the VM / CROM answers.
The bind itself calls bind_gate() (bind.py).  It tells old from new cores by the sha256 of the core view in the plan; with a new one the
plan must name the files in asbuilt.lane_boot {"landed", "table", "program", "rtl": [...]}; a bind without them stops.
Exit: 0 PROVEN or NOT_APPLICABLE_OLD_CORES (said by name), 1 FAIL, 3 TRIAL (--trial-no-program: only rule 5 open; DO_NOT_COUNT).
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "qwen_layerbench"))
from dv_lower import su_word  # noqa: E402

HEAD_CLOCKS = 5                       # fixed stages of the lane's request ring
WAIT_MAX, PAD_MAX, NLANE = 100, 60, 8
NEW, OLD = "qfd_dv_lane_h_su_waitp", "qfd_dv_lane_h_su_mem9"
# word addresses of the marker pair (0x3FA50000, then 0xC05A0000).  Free in the stored QC program (calendar lane 12-25): CROM uses
# up to 1087, WROM values up to 4351 (8136 = rows 508 / 509), VM up to 1471; VM at its top end, so that a repeated check in
# operation never touches program data
MARK = dict(crom=1216, wrom=8136, vm=16352)
LANDED = ("command", "request", "answer", "answer_added", "wrom_request", "wrom_answer", "wrom_answer_added")


def start_program(rows, mark=MARK):
    """The five su words of one slice, from the same rows the check reads: 3 loads, check A (WROM, CROM; copies the markers to VM),
    check B (VM on all three operands)."""
    r = {x["lane"]: x for x in rows}

    def load(vals, **mode):
        b = sum((v & 0xFF) << (8 * k) for k, v in enumerate(vals))
        return su_word(nout=1, nin=NLANE, sfu=7, imm1=b & 0xFFFFFFFF, imm2=b >> 32, **mode)
    c, w, v = mark["crom"], mark["wrom"], mark["vm"]
    return [load([r[k]["wait"] for k in range(NLANE)], md=1), load([r[k]["req_pad"] for k in range(NLANE)], mc=1),
            load([r[0]["wrom_pad"]] * NLANE, mc=1, md=1),
            su_word(nout=1, nin=2 * NLANE, asrc=1, a=w, asi=1, bsrc=1, b=c, bsi=1, csrc=1, c=c, csi=1, sfu=7, dst=1, d=v, dsi=1),
            su_word(nout=1, nin=2 * NLANE, a=v, asi=1, b=v, bsi=1, c=v, csi=1, sfu=7)]


def heads(texts):
    """{lane: [(head module, LANE_ID or None)]} of the lane core modules, and head instances found anywhere else"""
    by, stray = {}, []
    for name, t in texts:
        t = re.sub(r"//[^\n]*|/\*.*?\*/", " ", t, flags=re.S)
        for m in re.finditer(r"\bmodule\s+(\w+)(.*?)\bendmodule\b", t, re.S):
            k = re.fullmatch(r"qfd_qc_su_lane_w_l(\d)", m[1])
            for h in re.finditer(r"\b(%s|%s)\b\s*(?:#\s*\(((?:[^()]|\([^()]*\))*)\)\s*)?\w+\s*\(" % (NEW, OLD), m[2]):
                i = re.search(r"\.LANE_ID\s*\(\s*(\d+)\s*\)", h[2] or "")
                if k:
                    by.setdefault(int(k[1]), []).append((h[1], int(i[1]) if i else None))
                else:
                    stray.append(f"{name}: {h[1]} in module {m[1]}")
    return by, stray


def check(texts, landing_sha=None, landed=None, table=None, program=None):
    """-> (verdict, problems, open points)"""
    by, stray = heads(texts)
    bad, todo = [], []
    if not by and not stray:
        return "FAIL", ["no su lane core in the source: nothing was checked"], []
    kinds = {h for v in by.values() for h, _ in v}
    if NEW not in kinds and not any(NEW in s for s in stray):
        return "NOT_APPLICABLE_OLD_CORES", [], []
    bad += [f"rule 1: head outside a lane core: {s}" for s in stray]
    for k in range(NLANE):
        v = by.get(k, [])
        if len(v) != 1:
            bad.append(f"rule 1: lane {k}: {len(v)} heads found, 1 expected")
        elif v[0][0] != NEW:
            bad.append(f"rule 1: lane {k} still has {v[0][0]}: old and new cores mixed")
        elif v[0][1] != k:
            bad.append(f"rule 6: lane {k} has LANE_ID {v[0][1]}")
    if not table or not table.get("slices"):
        return "FAIL", bad + ["rule 2: no boot table"], todo
    if not landing_sha or table.get("landing_sha256") != landing_sha:
        bad.append(f"rule 2: boot table computed from landing {table.get('landing_sha256')}, the bind uses {landing_sha}")
    if (landed or {}).get("landing_sha256") != landing_sha:
        bad.append(f"rule 2: stage counts taken from landing {(landed or {}).get('landing_sha256')}, the bind uses {landing_sha}")
    ls, ts = (landed or {}).get("slices") or {}, table["slices"]
    if set(ls) != set(ts):
        bad.append(f"rule 2: slices differ: landed {sorted(ls)}, table {sorted(ts)}")
    for s in sorted(set(ls) & set(ts)):
        T, L = ({x.get("lane"): x for x in q[s]} for q in (ts, ls))
        n0 = len(bad)
        for k in range(NLANE):
            t, d = T.get(k) or {}, L.get(k) or {}
            need = ("wait", "req_pad") + (("wrom_pad",) if k == 0 else ())
            for q, miss in (("table", [f for f in need if type(t.get(f)) is not int]), ("landed", [f for f in LANDED if type(d.get(f)) is not int])):
                if miss:
                    bad.append(f"rule 2: {s} lane {k}: {q} lacks {', '.join(miss)}")
        if len(T) != NLANE or len(ts[s]) != NLANE or len(ls[s]) != NLANE:
            bad.append(f"rule 2: {s}: not exactly {NLANE} lanes")
        if len(bad) > n0:
            continue
        for k in range(NLANE):
            t, d, d0, t0 = T[k], L[k], L[0], T[0]
            if not 1 <= t["wait"] <= WAIT_MAX or not 0 <= t["req_pad"] <= PAD_MAX or not 0 <= t.get("wrom_pad", 0) <= PAD_MAX:
                bad.append(f"rule 3: {s} lane {k}: value out of range {t}")
            w = d["request"] + HEAD_CLOCKS + t["req_pad"] + d["answer"] + d["answer_added"]
            if t["wait"] != w:
                bad.append(f"rule 4: {s} lane {k}: wait {t['wait']}, the die needs {w}")
            a, a0 = d["command"] + d["request"] + t["req_pad"], d0["command"] + d0["request"] + t0["req_pad"]
            if a != a0:
                bad.append(f"rule 4: {s} lane {k}: request reaches the memory at {a}, lane 0 at {a0}")
            x = d0["command"] + d0["wrom_request"] + HEAD_CLOCKS + t0["wrom_pad"] + d["wrom_answer"] + d["wrom_answer_added"]
            if x != d["command"] + w + 1:
                bad.append(f"rule 7: {s} lane {k}: WROM data at {x}, must be {d['command'] + w + 1} (answers + 1)")
        got = ((program or {}).get("slices") or {}).get(s)
        if got is None:
            todo.append(f"rule 5: {s}: start program not proven")
        else:
            want = start_program(ts[s])
            g = [int(q, 16) if isinstance(q, str) else q for q in got[:len(want)]]
            if g != want:
                i = next((i for i in range(len(want)) if i >= len(g) or g[i] != want[i]), 0)
                bad.append(f"rule 5: {s}: su instruction {i} is not the start program built from the boot table")
    return ("FAIL" if bad else "OPEN" if todo else "PROVEN"), bad, todo


# abstracts of the eight counted cores with the fixed wait of 9 (qcviews_1111).  The bind sees a lane core only as its view, never as RTL,
# so every other view of these modules counts as a new core that needs proof.
# Which database a lane-core view was made from.  The abstract (LEF) alone does not tell: new cores can have a LEF
# byte-identical to the old one (same outline, pins and blockage), so LEF, TT lib and FF lib are matched together.
VIEWS = Path(__file__).with_name("qc_lane_core_views.json")


def identify(module, lef, lib):
    """-> (generation, db_sha256) of the view, or (None, why).  lef / lib = the plan entry's files; the FF lib lies
    beside the TT lib.  Anything missing or unmatched is unknown; the caller stops."""
    if lef is None or lib is None or not lib.name.endswith("_tt.lib"):
        return None, "plan entry does not name lef and <core>_tt.lib"
    ff = lib.with_name(lib.name[:-len("_tt.lib")] + "_ff.lib")
    got = {}
    for k, f in (("lef_sha256", lef), ("tt_lib_sha256", lib), ("ff_lib_sha256", ff)):
        if not f.is_file():
            return None, f"view file {f} is missing"
        got[k] = hashlib.sha256(f.read_bytes()).hexdigest()
    rows = [r for r in json.loads(VIEWS.read_text())["views"]
            if r["module"] == module and all(r[k] == v for k, v in got.items())]
    if len({(r["generation"], r["db_sha256"]) for r in rows}) != 1 or rows[0]["generation"] not in ("old", "new"):
        return None, f"view {lef} matches no single database in {VIEWS.name}"
    return rows[0]["generation"], rows[0]["db_sha256"]


KEYS = {"landed", "table", "program", "rtl"}


def bind_gate(files, asbuilt, base, landing, hard_cores=(), trial=False):
    """The bind's call -> (errors, record or None).  None = no lane core with the new head in this bind: nothing is said or changed.
    files = the sources of the elaboration and of bind.f; hard_cores = the plan's hard core entries; their view files tell the database, old or new (identify);
    asbuilt.lane_boot = {"landed", "table", "program": files, "rtl": [the sources the new cores were built from]}."""
    def path(p):
        return Path(p) if Path(p).is_absolute() else Path(base) / p
    key = (asbuilt or {}).get("lane_boot")
    new, old, bad, dbs = set(), set(), [], {}
    for h in hard_cores or ():
        if not re.fullmatch(r"qfd_qc_su_lane_w_l\d", str(h.get("module"))):
            continue
        m = str(h["module"])
        f = [path(h[k]) if isinstance(h.get(k), str) else None for k in ("lef", "lib")]
        kind, what = identify(m, *f)
        if kind is None:
            bad.append(f"QC_LANE_BOOT {m}: {what}; old or new core unknown")
            continue
        (old if kind == "old" else new).add(m)
        dbs[m] = what
    texts = []
    for f in dict.fromkeys(map(str, files)):
        p = Path(f)
        b = p.read_bytes() if p.is_file() else b""
        if NEW.encode() in b or b"qfd_qc_su_lane_w_l" in b:
            texts.append((p.name, b.decode(errors="replace")))
    by, stray = heads(texts)
    if not (new or bad or key or any(h == NEW for v in by.values() for h, _ in v) or any(NEW in x for x in stray)):
        return [], None
    if new and old:
        bad.append(f"QC_LANE_BOOT old and new lane cores mixed: old {sorted(old)}, new {sorted(new)}")
    if not isinstance(key, dict) or set(key) - KEYS:
        if new or any(h == NEW for v in by.values() for h, _ in v) or any(NEW in x for x in stray) or key:
            bad = bad + ["QC_LANE_BOOT new su lane cores in this bind, but asbuilt.lane_boot does not name landed / table / program / rtl"]
        return bad, dict(verdict="FAIL", problems=bad)
    shas = {}

    def read(k, f):
        b = path(f).read_bytes()
        shas[k] = hashlib.sha256(b).hexdigest()
        return b
    try:
        sha = hashlib.sha256(Path(landing).read_bytes()).hexdigest()
        d = {k: json.loads(read(k, key[k])) for k in KEYS - {"rtl"} if k in key}
        if key.get("rtl"):
            texts = [(Path(f).name, read(f"rtl {f}", f).decode(errors="replace")) for f in key["rtl"]]
    except (OSError, ValueError) as exc:
        return bad + [f"QC_LANE_BOOT {exc}"], dict(verdict="FAIL")
    v, more, todo = check(texts, sha, d.get("landed"), d.get("table"), d.get("program"))
    if v == "NOT_APPLICABLE_OLD_CORES":
        more = ["asbuilt.lane_boot is set, but its cores have the old head"]
    if v == "OPEN":
        v = "TRIAL" if trial else "FAIL"
    if bad or more:
        v = "FAIL"
    rec = dict(verdict=v, problems=bad + more, open=todo, landing_sha256=sha, files_sha256=shas, new_views=sorted(new), view_dbs=dbs)
    if v == "TRIAL":
        rec["DO_NOT_COUNT"] = "start program not proven"
    return bad + [f"QC_LANE_BOOT {x}" for x in more + (todo if v == "FAIL" else [])], rec


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", nargs="+", required=True)
    for f in ("landing", "landed", "table", "program", "out"):
        ap.add_argument("--" + f)
    ap.add_argument("--trial-no-program", action="store_true")
    a = ap.parse_args(argv)

    def js(p):
        return json.loads(Path(p).read_text()) if p else None
    sha = hashlib.sha256(Path(a.landing).read_bytes()).hexdigest() if a.landing else None
    v, bad, todo = check([(p, Path(p).read_text()) for p in a.src], sha, js(a.landed), js(a.table), js(a.program))
    if v == "OPEN":
        v = "TRIAL" if a.trial_no_program else "FAIL"
    r = dict(schema="opentallas.qc.lane_boot_check.v1", verdict=v, problems=bad, open=todo, landing_sha256=sha)
    if v == "TRIAL":
        r["DO_NOT_COUNT"] = "start program not proven"
    if a.out:
        Path(a.out).write_text(json.dumps(r, indent=1) + "\n")
    print(f"QC_LANE_BOOT {v}" + (" DO_NOT_COUNT" if v == "TRIAL" else "") + "".join("\n  " + q for q in bad + todo))
    return {"PROVEN": 0, "NOT_APPLICABLE_OLD_CORES": 0, "TRIAL": 3}.get(v, 1)


if __name__ == "__main__":
    sys.exit(main())
