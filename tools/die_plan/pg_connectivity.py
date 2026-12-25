#!/usr/bin/env python3
"""Physical PG connectivity of a routed block ODB, a blocking sign-off check (PG-AUDIT 2026-12-03).

pg_connectivity.tcl (OpenROAD, ODB only, no liberty / SPEF) does
  (a) a census: every POWER / GROUND MTerm of every instance is on a supply net; macros without any supply pin flagged;
  (b) OpenROAD PSM check_power_grid per supply net: every pin shape and grid piece is connected into one network
      (a supply net without a block terminal is checked with -dont_require_terminals and FAILs for that reason).
      PSM's check is a single-component test: it walks from ONE node on the net's highest metal layer and reports
      everything not reached.  Block terminals are NOT sources of the check (they are only required to exist), so a
      second component that carries its own block-terminal boxes is reported too (ir_solver.cpp IRSolver::checkOpen).

GATE2 (COORD 2026-12-03):
  census          cells inserted after the flow's last global connect (dont_touch clock buffers, ECO pads, fillers)
      have supply ITerms with no net.  The tcl applies the DB's stored global-connect rules in memory, re-takes the
      census (open_before_global_connect / open_after) and runs PSM on that connected state, so those pins are looked
      at physically.  Sign-off only judges: the database is never written (supply_iterms_connected_by_signoff=N).
  islands         analyze() classifies the PSM-unconnected shapes into components (same-layer overlap + vias):
        island    carries block-terminal boxes of the net; listed in die_obligations (information for the die PG plan;
                  optional die-level evidence pg_die_obligation.json is judged by judge_evidence; a macro supply-join
                  receipt (physical/die_plan/supply_join/) lets one TIED box discharge the pin boxes it joins)
        floating  no block terminal (floating_shapes)

WHAT BLOCKS (owner ruling 2026-12-03, relayed by COORD): ONLY a measured physical defect: a macro supply pin shape in
an unconnected component that has no block-terminal box of its net, on a net that has block terminals (the unpowered
COL3 / qfd_tile pattern) -> result["blocking"], check verdict FAIL.  EVERYTHING ELSE IS REPORT-ONLY (check verdict
REPORT, the measurement in finding_verdict): not run / crash / missing output / missing record, census findings,
islands with terminals (with or without evidence), floating stubs, std-cell or signal findings, no block terminal.

Measurement verdict of a result (finding_verdict in the record's check):
  PASS     openroad rc 0, one verdict line, census 0 after the in-memory connect, PSM rc 0 for every supply net, or
           only floating stubs that overlap no pin and no signal shape
  PASS-WITH-DIE-OBLIGATION   as PASS but for terminal-carrying islands whose die evidence is accepted
  PASS-WITH-BLOCK-RAIL-OBLIGATION   DIE MODE (env PG_BLOCK_RAIL): as PASS with the supply ITerms of listed die cells that
           sit on block rails disconnected in memory (block_rail_obligation = accepted / rejected / listed / file /
           sha256).  The proof of those rails is the listed file, not this check.  Any rejected line is a FAIL.
  FAIL     a measured finding
  NOT RUN  tool crash, missing or inconsistent output, any other PSM error, unreadable DB
parse() / analyze() / judge_evidence() / check_of() are pure; run() never raises.
"""
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import time
from pathlib import Path

SCHEMA = "opentallas.pg_connectivity.v1"
OBLIGATION_SCHEMA = "opentallas.pg_die_obligation.v1"
OBLIGATION_NAME = "pg_die_obligation.json"    # in the kit; env OT_PG_DIE_OBLIGATION overrides
PASS_DIE = "PASS-WITH-DIE-OBLIGATION"
PASS_RAIL = "PASS-WITH-BLOCK-RAIL-OBLIGATION"
PASSING = ("PASS", PASS_DIE, PASS_RAIL)
RAIL_ENV = "PG_BLOCK_RAIL"
VERDICTS = PASSING + ("FAIL", "NOT RUN")
BLOCK_MARK = "unpowered macro supply pin"     # the reason text of the one blocking defect
TCL_NAME = "pg_connectivity.tcl"
FAST_FILES = ("pg_fast.py", "pg_uf.cpp")      # PG-FAST 12-07
OUT_NAME = "pg_connectivity"          # <sign-off out dir>/pg_connectivity/: log, census.tsv, psm_<NET>.err, cmd.sh
LOG_NAME = "pg_check.log"
FIRST_N = 20
PSM_UNCONNECTED = "PSM-0069"          # check_power_grid: "Check connectivity failed" (the measured result)

_NET = re.compile(r"^PGCHK NET (\S+) (POWER|GROUND) sshapes=(\d+) bterms=(\d+) iterms=(\d+)\s*$")
_INSTS = re.compile(r"^PGCHK INSTS total=(\d+) macros=(\d+) macros_without_supply_pin=(\d+) "
                    r"open_macro_supply_iterms=(\d+) open_stdcell_supply_iterms=(\d+)\s*$")
_OPEN = re.compile(r"^PGCHK OPEN_ITERMS master=(\S+) n=(\d+)\s*$")
_GC = re.compile(r"^PGCHK GC rules=(\d+) unprotected=(\d+) open_stdcell_before=(\d+) open_stdcell_after=(\d+) "
                 r"open_macro_before=(\d+) open_macro_after=(\d+)\s*$")
_GC_ERR = re.compile(r"^PGCHK GC_ERROR (.*)$")
_PSM = re.compile(r"^PGCHK PSM net=(\S+) mode=(bterm|noterm) rc=(\d+) msg=(.*)$")
_RAIL = re.compile(r"^PGCHK BLOCK_RAIL listed=(\d+) accepted=(\d+) rejected=(\d+) file_sha256=([0-9a-f]{64}|-)\s*$")
_VERDICT = re.compile(r"^PGCHK VERDICT (PASS|FAIL)(?: (\S+))?\s*$")
_UNC_INST = re.compile(r"PSM-0039\] Unconnected instance (\S+) at location \(([^)]*)\)")
_UNC_NODE = re.compile(r"PSM-0038\] (Unconnected .*)$")


def not_run(reason, **kw):
    return dict(schema=SCHEMA, verdict="NOT RUN", reason=reason, **kw)


# ---- GATE2 ruling 1: islands and floating shapes ----------------------------------------------------------------------
_CELL = 20000                          # spatial hash pitch, DBU
FLOAT_LIST = 50                        # floating boxes listed per net
PROBLEM_LIST = 12


class _Index:
    """closed-interval overlap queries of rectangles per layer"""

    def __init__(self):
        self.h = {}

    def add(self, layer, r, key):
        for gx in range(r[0] // _CELL, r[2] // _CELL + 1):
            for gy in range(r[1] // _CELL, r[3] // _CELL + 1):
                self.h.setdefault((layer, gx, gy), []).append((r, key))

    def hits(self, layer, r):
        out = set()
        for gx in range(r[0] // _CELL, r[2] // _CELL + 1):
            for gy in range(r[1] // _CELL, r[3] // _CELL + 1):
                for q, key in self.h.get((layer, gx, gy), ()):
                    if r[0] <= q[2] and r[2] >= q[0] and r[1] <= q[3] and r[3] >= q[1]:
                        out.add(key)
        return out


def analyze(net, text):
    """geometry dump isl_<net>.tsv of pg_connectivity.tcl -> dict(problems, obligations, floating, stats).
    Raises ValueError on an incomplete or malformed dump."""
    dbu, unconnected, vias, bterms, pins, insts, signals, scan, end = None, [], [], [], [], [], [], None, None
    box = lambda f: tuple(int(x) for x in f)
    for line in text.splitlines():
        f = line.split("\t")
        if f[0] == "DBU":
            dbu = int(f[1])
        elif f[0] == "U":
            unconnected.append((f[1], box(f[2:6])))
        elif f[0] == "V":
            vias.append([(f[i], box(f[i + 1:i + 5])) for i in range(1, len(f), 5)])
        elif f[0] == "B":
            bterms.append((f[1], box(f[2:6])))
        elif f[0] == "P":
            pins.append(dict(inst=f[1], master=f[2], block=f[3] == "1", pin=f[4], same=f[5] == "1", layer=f[6], r=box(f[7:11])))
        elif f[0] == "I":
            insts.append((f[1], f[2], f[3] == "1"))
        elif f[0] == "S":
            signals.append((f[1], f[2], box(f[3:7])))
        elif f[0] == "Z":
            scan = f[1]
        elif f[0] == "END":
            end = int(f[1])
    if not dbu or end is None or end != len(unconnected) or not unconnected or scan not in ("signal=done", "signal=skipped"):
        raise ValueError(f"incomplete island dump of {net}")
    elems = [[u] for u in unconnected] + vias
    parent = list(range(len(elems)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    index = _Index()
    for i, rects in enumerate(elems):
        for layer, r in rects:
            for j in index.hits(layer, r):
                parent[find(i)] = find(j)
        for layer, r in rects:
            index.add(layer, r, i)
    comps = {}
    for i in range(len(unconnected)):
        comps.setdefault(find(i), dict(shapes=[], bterms=set(), pins=[], signals=[]))["shapes"].append(unconnected[i])

    def touched(layer, r):
        return {c for c in (find(i) for i in index.hits(layer, r)) if c in comps}

    reached_bterm = False                # a terminal box outside every unconnected component: PSM's component has one
    for b in bterms:
        hit = touched(*b)
        reached_bterm |= not hit
        for c in hit:
            comps[c]["bterms"].add(b)
    inst_comps = {}
    for p in pins:
        for c in touched(p["layer"], p["r"]):
            comps[c]["pins"].append(p)
            if p["same"]:
                inst_comps.setdefault(p["inst"], set()).add(c)
    for s in signals:
        for c in touched(s[1], s[2]):
            comps[c]["signals"].append(s[0])

    um = lambda r: [round(v / dbu, 4) for v in r]
    bbox = lambda sh: (min(r[0] for _, r in sh), min(r[1] for _, r in sh), max(r[2] for _, r in sh), max(r[3] for _, r in sh))
    layers = lambda sh: {l: sum(1 for x, _ in sh if x == l) for l in sorted({x for x, _ in sh})}
    area = lambda sh: round(sum((r[2] - r[0]) * (r[3] - r[1]) for _, r in sh) / dbu ** 2, 6)
    order = sorted(comps, key=lambda c: (bbox(comps[c]["shapes"]), sorted(comps[c]["shapes"])))
    problems, obligations, loose, unpowered = [], [], [], {}
    if not bterms:
        problems.append("net has no block-terminal box")
    elif not reached_bterm:
        problems.append("no block-terminal box in the component PSM reached")
    for c in order:
        k = comps[c]
        sh = k["shapes"]
        if k["bterms"]:
            foreign = sorted({f"{p['inst']}/{p['pin']}" for p in k["pins"] if not p["same"]})
            if foreign:
                problems.append(f"island touches a pin of another net: {foreign[0]}")
            macros = sorted({(p["inst"], p["master"]) for p in k["pins"] if p["same"] and p["block"]})
            obligations.append(dict(
                net=net, island=len(obligations), bbox_um=um(bbox(sh)), shapes=len(sh), layers=layers(sh),
                boxes=[dict(layer=l, bbox_um=um(r)) for l, r in sorted(k["bterms"])],
                macro_instances=[dict(inst=i, master=m) for i, m in macros],
                instances_on_island=len({p["inst"] for p in k["pins"] if p["same"]})))
            continue
        loose.append(k)
        where = f"at {um(bbox(sh))} {'/'.join(layers(sh))}"
        if bterms:               # THE blocking defect: a macro supply pin shape on no block terminal of its net
            for p in k["pins"]:
                if p["same"] and p["block"]:
                    u = unpowered.setdefault((p["inst"], p["pin"]), dict(net=net, inst=p["inst"], master=p["master"],
                                                                         pin=p["pin"], shapes=set()))
                    u["shapes"].add((p["layer"], p["r"]))
        if k["pins"]:
            p = k["pins"][0]
            problems.append(f"floating shape touches pin {p['inst']}/{p['pin']} {where}")
        if k["signals"]:
            problems.append(f"floating shape touches signal net {k['signals'][0]} {where}")
        if scan != "signal=done":
            problems.append(f"floating shape not checked against signal shapes (scan skipped) {where}")
    island_ids = {c for c in comps if comps[c]["bterms"]}
    for name, master, _ in insts:
        got = inst_comps.get(name, set())
        if not got or got - island_ids:
            problems.append(f"unconnected instance {name} ({master}) is not on a terminal-carrying island")
    floating = None
    if loose:
        sh = [s for k in loose for s in k["shapes"]]
        floating = dict(components=len(loose), shapes=len(sh), layers=layers(sh), area_um2=area(sh),
                        touching_pin=sum(1 for k in loose if k["pins"]),
                        touching_signal=sum(1 for k in loose if k["signals"]), signal_scan=scan.split("=")[1],
                        boxes=[dict(layer=l, bbox_um=um(r)) for l, r in sorted(sh)[:FLOAT_LIST]],
                        truncated=len(sh) > FLOAT_LIST)
    if len(problems) > PROBLEM_LIST:
        problems = problems[:PROBLEM_LIST] + [f"... {len(problems) - PROBLEM_LIST} more"]
    defects = [dict(u, shapes=len(u["shapes"]), first=[dict(layer=l, bbox_um=um(r)) for l, r in sorted(u["shapes"])[:2]])
               for _, u in sorted(unpowered.items())]
    return dict(problems=problems, obligations=obligations, floating=floating, macro_defects=defects,
                stats=dict(unconnected_shapes=len(unconnected), components=len(comps), vias=len(vias),
                           unconnected_instances=len(insts)))


def pin_coverage(fast_json):
    """R25(5): what the fast pass looked at, per supply net: every instance supply-pin rectangle, the pieces of pins no grid
    shape reaches, and macro pins wired to the wrong supply (REPORT: the blocking rule is unchanged).  No readable
    fast.json -> {"checked": False}: nothing here may read as covered."""
    try:
        d = json.loads(Path(fast_json).read_text())
        nets = {n: {k: v.get(k) for k in ("pin_rects", "pins", "untouched", "pieces", "partial_pins", "unreached_pieces")} for n, v in d["nets"].items()}
    except (OSError, ValueError, KeyError, AttributeError):
        return dict(checked=False)
    if not nets:
        return dict(checked=False)
    return dict(checked=True, nets=nets, miswired_count=d.get("miswired_count"), miswired=(d.get("miswired") or [])[:10],
                unreached_pieces=sum(v["unreached_pieces"] or 0 for v in nets.values()),
                untouched_pins=sum(v["untouched"] or 0 for v in nets.values()))


# ---- what the sign-off record carries -----------------------------------------------------------------------------------
def check_of(res):
    """a result (or a stored check) -> checks.pg_connectivity.  verdict FAIL only for the blocking defect, PASS for a
    clean measurement, REPORT for everything else (never a sign-off reason); finding_verdict keeps the measurement."""
    if not isinstance(res, dict):
        res = {}
    found = res.get("finding_verdict", res.get("verdict"))
    if found not in VERDICTS:
        return dict(res, verdict="REPORT", finding_verdict="NOT RUN", blocking=False,
                    reason=res.get("reason") or "ERROR: no valid pg_connectivity result")
    blocking = bool(res.get("blocking") and res.get("blocking_defects"))
    return dict(res, verdict="FAIL" if blocking else "PASS" if found == "PASS" else "REPORT", finding_verdict=found,
                blocking=blocking)


# ---- GATE2 ruling 1: die obligation evidence --------------------------------------------------------------------------
def _read_json(path):
    return json.loads(Path(path).read_text())


def kit_binding(kit):
    """{block_type, plan_sha256: {sha: source}} of the die plan the kit was generated from (empty when unknown)"""
    out = dict(block_type=None, plan_sha256={})
    if not kit or not Path(kit).is_dir():
        return out
    k = Path(kit)
    for name in ("freeze.json", "kit_topology.json"):
        try:
            out["block_type"] = _read_json(k / name)["type"]
            break
        except (OSError, ValueError, KeyError, TypeError):
            pass
    plans = [(k / "kit_plan.json", "kit_plan.json")]
    try:
        p = _read_json(k / "kit_env_provenance.json")["plan"]
        plans.append((Path(p), p))
    except (OSError, ValueError, KeyError, TypeError):
        pass
    for path, label in plans:
        try:
            out["plan_sha256"][_sha256(path)] = label
        except (OSError, TypeError):
            pass
    return out


# ---- macro supply-join receipts (12-18) ---------------------------------------------------------------------------------
# A hard macro's abstract LEF hides its internal mesh, so each of its supply-pin stripes is its own island here.  A receipt
# (opentallas.macro_supply_join.v1, proven on the macro's own routed database) records that all pin rects of a supply net are
# ONE conductor inside the macro; then one die tie on any of those pins discharges the joined set (join_groups / judge_evidence).
RECEIPT_SCHEMA = "opentallas.macro_supply_join.v1"
RECEIPT_ENV = "OT_PG_SUPPLY_JOIN"                       # a receipt file or a dir of them
RECEIPT_DIR = "supply_join"                             # <kit>/supply_join/ and physical/die_plan/supply_join/
SUPPLY_NETS = ("VDD", "VSS")
JOIN_TOL_UM = 0.001
_HEX64 = re.compile(r"^[0-9a-f]{64}$")


def load_receipts(kit=None):
    """-> {master: [receipt, ...]} of every *.json with RECEIPT_SCHEMA in env OT_PG_SUPPLY_JOIN (file or dir),
    <kit>/supply_join/ and the repo's physical/die_plan/supply_join/.  Unreadable files are skipped; nothing is validated
    here beyond the schema (join_groups decides which receipt may be used)."""
    srcs = []
    env = os.environ.get(RECEIPT_ENV)
    if env:
        srcs.append(Path(env))
    if kit:
        srcs.append(Path(kit) / RECEIPT_DIR)
    repo = Path(__file__).resolve().parents[2] / "physical" / "die_plan" / RECEIPT_DIR
    if repo.is_dir():
        srcs.append(repo)
    out, seen = {}, set()
    for s in srcs:
        files = [s] if s.is_file() else sorted(s.glob("*.json")) if s.is_dir() else []
        for f in files:
            try:
                r = _read_json(f)
            except (OSError, ValueError):
                continue
            if not isinstance(r, dict) or r.get("schema") != RECEIPT_SCHEMA or not isinstance(r.get("master"), str):
                continue
            key = json.dumps(r, sort_keys=True)
            if key not in seen:
                seen.add(key)
                out.setdefault(r["master"], []).append(r)
    return out


def _receipt_nets(r, lef_sha):
    """{net: {layer: [rect_um]}} of a receipt usable against a LEF of sha lef_sha ({} = do not use it).  Only supply nets
    whose proof says one component holding every listed pin rect."""
    hexok = lambda x: isinstance(x, str) and bool(_HEX64.match(x))
    if not (hexok(lef_sha) and r.get("lef_sha256") == lef_sha and hexok(r.get("odb_sha256"))
            and isinstance(r.get("proof"), dict) and hexok(r["proof"].get("tool_sha256"))):
        return {}
    res, out = r["proof"].get("result") or {}, {}
    try:
        for n in r.get("nets") or []:
            net, pins = n["net"], n["pins"]
            p = res.get(net) if isinstance(res, dict) else None
            if (net not in SUPPLY_NETS or not isinstance(p, dict) or p.get("components") != 1
                    or p.get("pin_rects_in_component") != len(pins)):
                continue
            for q in pins:
                rect = [float(v) for v in q["rect_um"]]
                if len(rect) == 4:
                    out.setdefault(net, {}).setdefault(q["layer"], []).append(rect)
    except (KeyError, TypeError, ValueError):
        return {}
    return out


def _fits(box, rect, t):
    return all(abs(box[i] - (rect[i] + t[i % 2])) <= JOIN_TOL_UM for i in range(4))


def join_groups(obligations, receipts, lef_sha):
    """-> [[(obligation index, box index), ...], ...]: the obligation boxes one receipt joins into one conductor (join_details)"""
    return [g["members"] for g in join_details(obligations, receipts, lef_sha)]


def join_details(obligations, receipts, lef_sha):
    """-> [dict(inst, net, master, receipt_lef_sha256, receipt_odb_sha256, members=[(obligation index, box index), ...])]:
    the obligation boxes one receipt joins into one conductor.  The join is a net-level proof: the receipt says all pin stripes
    of the net are one conductor inside the macro.  Per (inst, net) of a single-macro obligation on a supply net, ONE translation
    T (macro frame -> block frame) is inferred: the one that maps most boxes onto receipt rects of the same net and layer (every
    corner within 0.001 um).  There is no orientation check: boxes of a mirrored or rotated instance that do not map onto receipt
    rects under T stay out of the group and keep needing their own ties, so mirroring can only make the check stricter, never
    looser.  Groups of fewer than 2 boxes are dropped."""
    lef_sha = lef_sha or {}
    cand = {}
    for oi, o in enumerate(obligations or []):
        mi = o.get("macro_instances") or []
        if len(mi) != 1 or o.get("net") not in SUPPLY_NETS:
            continue
        inst, master = mi[0].get("inst"), mi[0].get("master")
        for bi, y in enumerate(o.get("boxes") or []):
            try:
                box = [float(v) for v in y["bbox_um"]]
            except (KeyError, TypeError, ValueError):
                continue
            if len(box) == 4:
                cand.setdefault((inst, o["net"], master), []).append(((oi, bi), y.get("layer"), box))
    groups = []
    for (inst, net, master), boxes in sorted(cand.items(), key=lambda kv: tuple(map(str, kv[0]))):
        best = None
        for r in (receipts or {}).get(master) or []:
            rects = _receipt_nets(r, lef_sha.get(master)).get(net) or {}
            ts = sorted({(round(b[0] - q[0], 4), round(b[1] - q[1], 4)) for _, l, b in boxes for q in rects.get(l, ())})
            for t in ts:
                hit = [k for k, l, b in boxes if any(_fits(b, q, t) for q in rects.get(l, ()))]
                if best is None or len(hit) > len(best[0]):
                    best = (hit, r)
        if best and len(best[0]) >= 2:
            groups.append(dict(inst=inst, net=net, master=master, receipt_lef_sha256=best[1]["lef_sha256"],
                               receipt_odb_sha256=best[1]["odb_sha256"], members=sorted(best[0])))
    return groups


def judge_evidence(evidence, obligations, binding, groups=None):
    """-> list of reasons the die-level evidence does not discharge the obligations ([] = every box TIED).
    groups (join_groups): a box of a group is discharged when ANY box of its group is TIED."""
    e, b = evidence, binding or {}
    if not isinstance(e, dict) or e.get("schema") != OBLIGATION_SCHEMA:
        return [f"evidence is not {OBLIGATION_SCHEMA}"]
    bad = []
    if not b.get("block_type") or e.get("block_type") != b["block_type"]:
        bad.append(f"block type {e.get('block_type')!r} != kit {b.get('block_type')!r}")
    if e.get("die_plan_sha256") not in (b.get("plan_sha256") or {}):
        bad.append(f"die plan sha {str(e.get('die_plan_sha256'))[:12]} is not the plan of this kit "
                   f"({', '.join(x[:12] for x in b.get('plan_sha256') or {}) or 'unknown'})")
    if not e.get("tool") or not re.search(r"(?<![0-9a-zA-Z])[0-9a-f]{7,64}(?![0-9a-zA-Z])", str(e.get("tool_sha") or "")):
        bad.append("no checking tool + sha")
    n = e.get("block_instances_checked")
    if not isinstance(n, int) or n < 1:
        bad.append("block_instances_checked < 1")
    try:
        have = [(x["net"], y["layer"], [float(v) for v in y["bbox_um"]], y.get("result"))
                for x in e["nets"] for y in x["boxes"]]
    except (KeyError, TypeError, ValueError):
        return bad + ["malformed nets / boxes"]
    by = {}
    for net, layer, r, res in have:
        by.setdefault((net, layer), []).append((r, res))
    found = {(oi, bi): [res for r, res in by.get((o["net"], y["layer"]), ())
                        if len(r) == 4 and all(abs(p - q) <= 0.001 for p, q in zip(r, y["bbox_um"]))]
             for oi, o in enumerate(obligations) for bi, y in enumerate(o["boxes"])}
    tied = lambda k: bool(found.get(k)) and all(x == "TIED" for x in found[k])
    joined = {tuple(k) for g in groups or () if any(tied(tuple(m)) for m in g) for k in g}
    missing, untied = [], []
    for oi, o in enumerate(obligations):
        for bi, y in enumerate(o["boxes"]):
            if (oi, bi) in joined:
                continue
            res = found[(oi, bi)]
            name = f"{o['net']} {y['layer']} {y['bbox_um']}"
            if not res:
                missing.append(name)
            elif any(x != "TIED" for x in res):
                untied.append(f"{name} {res}")
    if missing:
        bad.append(f"{len(missing)} box(es) not in the evidence, first {missing[0]}")
    if untied:
        bad.append(f"{len(untied)} box(es) not TIED, first {untied[0]}")
    if not any(o["boxes"] for o in obligations):
        bad.append("no obligation box")
    return bad


def _obligation_joins(obligations, kit):
    """join_details of the obligations against the receipts, with the sha256 of the LEF each master has in the kit
    (<kit>/macros/<master>.lef); no kit or no LEF -> that master is never joined"""
    if not kit:
        return []
    lef_sha = {}
    for o in obligations:
        for m in o.get("macro_instances") or []:
            f = Path(kit) / "macros" / f"{m.get('master')}.lef"
            if m.get("master") not in lef_sha and f.is_file():
                lef_sha[m["master"]] = _sha256(f)
    if not lef_sha:
        return []
    return join_details(obligations, load_receipts(kit), lef_sha)


def apply_obligation(res, kit=None):
    """judge a result whose only open item is its die obligations against the evidence (embedded once accepted, else
    <kit>/pg_die_obligation.json or env OT_PG_DIE_OBLIGATION).  Pure re-judgement: returns a new dict."""
    if not res.get("die_obligations"):
        if res.get("verdict") == PASS_DIE:
            return dict(res, verdict="NOT RUN", reason=f"ERROR: {PASS_DIE} without die_obligations")
        return res
    res = dict(res)
    if not res.get("die_obligation_only") or res.get("verdict") == "NOT RUN":
        if res.get("verdict") in PASSING:
            res.update(verdict="FAIL", reason="die obligations beside other defects")
        return res
    ev = res.get("die_obligation_evidence")
    try:
        if not (isinstance(ev, dict) and isinstance(ev.get("content"), dict)):
            path = os.environ.get("OT_PG_DIE_OBLIGATION") or (str(Path(kit) / OBLIGATION_NAME) if kit else None)
            if not path or not Path(path).is_file():
                raise ValueError(f"no die-level evidence ({path or OBLIGATION_NAME})")
            ev = dict(file=path, sha256=_sha256(path), content=_read_json(path))
        joins = _obligation_joins(res["die_obligations"], kit)
        bad = judge_evidence(ev["content"], res["die_obligations"], res.get("die_obligation_binding"),
                             groups=[g["members"] for g in joins] or None)
        if isinstance(ev["content"], dict):     # evidence that names a database must name the one this result judged
            for k in ("record_odb_sha256", "odb_sha256"):
                if ev["content"].get(k) is not None and ev["content"][k] != res.get("odb_sha256"):
                    bad.append(f"evidence is for another database ({k} {str(ev['content'][k])[:12]} != "
                               f"{str(res.get('odb_sha256'))[:12]})")
    except (OSError, ValueError) as exc:
        bad, joins = [str(exc)[:200]], []
    res.pop("die_obligation_joined", None)
    if joins:
        res["die_obligation_joined"] = [dict({k: g[k] for k in ("inst", "net", "master", "receipt_lef_sha256",
                                                                "receipt_odb_sha256")}, boxes=len(g["members"])) for g in joins]
    n = len(res["die_obligations"])
    if bad:
        res.pop("die_obligation_evidence", None)
        res.update(verdict="FAIL", reason=f"die_obligation_unproven: {n} terminal-carrying supply island(s): "
                   + "; ".join(bad[:3]), die_obligation_problems=bad[:20])
    else:
        res.pop("die_obligation_problems", None)
        res.update(verdict=PASS_DIE, reason=None, die_obligation_evidence=ev)
    return res


def parse(text, rc=0, first_n=FIRST_N, islands=None, block_rail=None):
    """OpenROAD log of pg_connectivity.tcl + exit code -> result dict (verdict PASS | FAIL | NOT RUN).
    islands: {net: analyze(dump)} for nets PSM reports unconnected; without it such a net FAILs.
    block_rail: dict(file, sha256) of the PG_BLOCK_RAIL file the run was given (then its line is required)."""
    islands = islands or {}
    nets, psm, opened, verdicts, insts = {}, {}, {}, [], None
    unc_inst, unc_node = [], []
    gc, gc_errors, rail = [], [], []
    n_inst = n_node = 0
    for line in text.splitlines():
        if m := _NET.match(line):
            nets[m[1]] = dict(type=m[2], sshapes=int(m[3]), bterms=int(m[4]), iterms=int(m[5]))
        elif m := _INSTS.match(line):
            insts = dict(instances=int(m[1]), macros=int(m[2]), macros_without_supply_pin=int(m[3]),
                         open_macro_supply_iterms=int(m[4]), open_stdcell_supply_iterms=int(m[5]))
        elif m := _OPEN.match(line):
            opened[m[1]] = int(m[2])
        elif m := _GC.match(line):
            gc.append(dict(zip(("rules", "unprotected", "open_stdcell_before", "open_stdcell_after",
                                "open_macro_before", "open_macro_after"), map(int, m.groups()))))
        elif m := _GC_ERR.match(line):
            gc_errors.append(m[1][:200])
        elif m := _PSM.match(line):
            psm[m[1]] = dict(mode=m[2], rc=int(m[3]), msg=m[4].strip()[:300])
        elif m := _RAIL.match(line):
            rail.append(dict(listed=int(m[1]), accepted=int(m[2]), rejected=int(m[3]),
                             file=(block_rail or {}).get("file"), sha256=None if m[4] == "-" else m[4]))
        elif m := _VERDICT.match(line):
            verdicts.append((m[1], [r for r in (m[2] or "").split(",") if r]))
        elif m := _UNC_INST.search(line):
            n_inst += 1
            if len(unc_inst) < first_n:
                unc_inst.append(f"{m[1]} at ({m[2]})")
        elif m := _UNC_NODE.search(line):
            n_node += 1
            if len(unc_node) < first_n:
                unc_node.append(m[1].strip()[:200])
    measured, errors = [], []
    if rc != 0:
        errors.append(f"openroad rc {rc}")
    if len(verdicts) != 1:
        errors.append("no PGCHK VERDICT line" if not verdicts else f"{len(verdicts)} PGCHK VERDICT lines")
    tcl_verdict, tcl_reasons = verdicts[0] if len(verdicts) == 1 else (None, [])
    if insts is None:
        errors.append("no PGCHK INSTS census line")
    else:
        std, mac = insts["open_stdcell_supply_iterms"], insts["open_macro_supply_iterms"]
        before = after = std + mac
        std_after = std
        if gc:
            if len(gc) != 1 or (gc[0]["open_stdcell_before"], gc[0]["open_macro_before"]) != (std, mac):
                errors.append("inconsistent PGCHK GC line")
            else:
                std_after = gc[0]["open_stdcell_after"]
                after = std_after + gc[0]["open_macro_after"]
        insts.update(open_stdcell_supply_iterms=std_after, open_before_global_connect=before, open_after=after,
                     supply_iterms_connected_by_signoff=before - after)
        if gc_errors:
            measured.append("global_connect_error")
        measured += [f"{k}={insts[k]}" for k in ("open_macro_supply_iterms", "open_stdcell_supply_iterms",
                                                 "macros_without_supply_pin") if insts[k]]
        for kind in ("POWER", "GROUND"):
            if not any(v["type"] == kind for v in nets.values()):
                measured.append(f"no_{kind}_net")
    if block_rail and not rail:
        errors.append("no PGCHK BLOCK_RAIL line")
    if rail:
        r = rail[0]
        if len(rail) != 1 or r["accepted"] + r["rejected"] != r["listed"]:
            errors.append("inconsistent PGCHK BLOCK_RAIL line")
        if not r["sha256"] or (block_rail and r["sha256"] != block_rail["sha256"]):
            errors.append("PGCHK BLOCK_RAIL file sha256 missing or not that of the given file")
        if r["rejected"]:
            measured.append(f"block_rail_rejected={r['rejected']}")
    for name, v in nets.items():
        v["psm"] = psm.get(name)
        if v["iterms"] and not v["sshapes"]:
            measured.append(f"net_{name}_has_no_special_wires")
        if (v["iterms"] or v["sshapes"]) and name not in psm:
            errors.append(f"no PSM result for net {name}")
    resolved, obligations, floating, island_fail, defects = set(), [], {}, [], []
    for name, p in psm.items():          # also without a NET line: a definite PSM failure is never dropped
        if p["rc"] != 0:
            if PSM_UNCONNECTED in p["msg"]:
                a = islands.get(name)
                defects += (a or {}).get("macro_defects") or []
                if a and a.get("floating"):
                    floating[name] = a["floating"]
                if a and not a.get("problems"):
                    resolved.add(f"psm_{name}_unconnected")
                    obligations += a.get("obligations") or []
                else:
                    measured.append(f"psm_{name}_unconnected")
                    island_fail += [f"{name}: {x}" for x in (a or {}).get("problems") or []]
            else:
                errors.append(f"check_power_grid {name} error: {p['msg'][:120]}")
        if p["mode"] == "noterm":
            measured.append(f"net_{name}_has_no_block_terminal")
    if insts is not None and not psm:
        errors.append("no PSM result for any net")
    left = [r for r in tcl_reasons if r not in resolved]
    explained = tcl_verdict == "FAIL" and bool(resolved) and not left
    if tcl_verdict == "FAIL" and not measured and not errors and not explained:
        measured += left or ["tcl_verdict_FAIL"]
    obligation_only = bool(obligations) and not measured and not errors
    if measured:
        verdict = "FAIL"
        reason = ", ".join(dict.fromkeys(measured + island_fail[:4]))
        first = unc_inst[0] if unc_inst else (unc_node[0] if unc_node else None)
        if first:
            reason += f"; first {first}"
    elif errors or not (tcl_verdict == "PASS" or explained):
        verdict, reason = "NOT RUN", "ERROR: " + ("; ".join(errors) or "no PASS verdict")
    elif obligations:
        verdict, reason = "FAIL", f"die_obligation_unproven: {len(obligations)} terminal-carrying supply island(s)"
    else:
        verdict, reason = (PASS_RAIL if rail and rail[0]["accepted"] else "PASS"), None
    extra = dict(blocking=bool(defects))
    if rail:
        extra["block_rail_obligation"] = rail[0]
    if defects:
        d = defects[0]
        verdict = "FAIL"
        reason = (f"{BLOCK_MARK}(s): {len(defects)} macro supply pin(s) with shapes on no block terminal of their net, "
                  f"first {d['inst']}/{d['pin']} ({d['master']}) {d['first'][0]['layer']} {d['first'][0]['bbox_um']}; "
                  + (reason or ""))
        extra["blocking_defects"] = defects[:50]
        extra["blocking_defect_count"] = len(defects)
    if floating:
        extra["floating_shapes"] = floating
    if obligations:
        extra.update(die_obligations=obligations, die_obligation_only=obligation_only)
    if island_fail:
        extra["island_problems"] = island_fail[:50]
    if gc:
        extra["global_connect"] = gc[0]
    return dict(**extra, schema=SCHEMA, verdict=verdict, reason=reason, tcl_verdict=tcl_verdict, tcl_reasons=tcl_reasons,
                errors=errors, rc=rc, nets=nets, **(insts or {}), open_by_master=opened,
                unconnected_instances=unc_inst, unconnected_instance_messages=n_inst,
                unconnected_nodes=unc_node, unconnected_node_messages=n_node)


def _err_violations(path):
    """number of violations in a PSM -error_file (OpenROAD caps its log warnings, not this file)"""
    try:
        with open(path, errors="replace") as fh:
            return sum(1 for line in fh if line.startswith("violation type:"))
    except OSError:
        return None


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 22), b""):
            h.update(block)
    return h.hexdigest()


def run(odb, out, image, openroad, docker="sudo docker", tag="", stage_label="", threads=4, kit=None):
    """run the check on the routed database `odb` in the sign-off image; evidence in <out>/pg_connectivity/.
    -> result dict; never raises (anything unexpected is NOT RUN, which blocks)."""
    t0 = time.time()
    info = dict(odb=str(odb), image=image)
    try:
        db = Path(odb).resolve()
        if not db.is_file():
            return not_run(f"ERROR: routed database missing: {odb}", **info)
        od = Path(out).resolve() / OUT_NAME
        od.mkdir(parents=True, exist_ok=True)
        for old in [od / LOG_NAME, od / "census.tsv", od / "fast_ok.txt", od / "fast.json", *od.glob("psm_*.err"), *od.glob("isl_*.tsv*")]:  # own outputs
            old.unlink(missing_ok=True)
        shutil.copyfile(Path(__file__).resolve().with_name(TCL_NAME), od / TCL_NAME)
        info["tcl_sha256"] = _sha256(od / TCL_NAME)
        info["odb_sha256"] = _sha256(db)
        info["log"] = str(od / LOG_NAME)
        rail, rail_args = None, ""
        if os.environ.get(RAIL_ENV):                      # DIE MODE: block-rail proof list, mounted read-only
            listing = Path(os.environ[RAIL_ENV]).resolve()
            if not listing.is_file():
                return not_run(f"ERROR: {RAIL_ENV} file missing: {listing}", **info)
            rail = dict(file=str(listing), sha256=_sha256(listing))
            rail_args = (f" -v {shlex.quote(str(listing))}:/block_rail.tsv:ro -e {RAIL_ENV}=/block_rail.tsv"
                         f" -e {RAIL_ENV}_SHA={rail['sha256']}")
        name = f"so_{os.getpid()}_pg_{tag or info['odb_sha256'][:10]}"
        run_cmd = f"{openroad} -threads {int(threads)} -no_init -exit /out/{TCL_NAME}"
        fast = [Path(__file__).resolve().with_name(n) for n in FAST_FILES]
        if rail is None and os.environ.get("OT_PG_FAST", "1") != "0" and all(f.is_file() for f in fast):
            for f in fast:
                shutil.copyfile(f, od / f.name)
            # the fast pass first; whatever it cannot prove (or any failure of it) is left to PSM in the tcl
            run_cmd = "bash -c " + shlex.quote(f"{openroad} -no_init -python -exit /out/{FAST_FILES[0]} || rm -f /out/fast_ok.txt; exec {run_cmd}")
        cmd = (f"{docker} run --rm --name {shlex.quote(name)}{stage_label} --cpu-shares=1024 --oom-score-adj=0 -v {shlex.quote(str(db))}:/input.odb:ro "
               f"-v {shlex.quote(str(od))}:/out -e PG_ODB=/input.odb -e PG_OUT=/out{rail_args} {shlex.quote(image)} {run_cmd}")
        (od / "cmd.sh").write_text(cmd + "\n")
        with open(od / LOG_NAME, "w") as lf:
            rc = subprocess.call(cmd, shell=True, stdout=lf, stderr=subprocess.STDOUT)
        text = (od / LOG_NAME).read_text(errors="replace")
        res = parse(text, rc, block_rail=rail)
        islands = {}
        for net, v in res["nets"].items():
            dump = od / f"isl_{net}.tsv"
            if v.get("psm") and v["psm"]["rc"] and dump.is_file():
                try:
                    islands[net] = analyze(net, dump.read_text(errors="replace"))
                except Exception as exc:  # noqa: BLE001 - an unreadable dump never resolves a PSM failure
                    islands[net] = dict(problems=[f"island analysis failed: {type(exc).__name__}: {str(exc)[:160]}"])
        if islands:
            res = parse(text, rc, islands=islands, block_rail=rail)
        if res.get("die_obligations"):
            res["die_obligation_binding"] = kit_binding(kit)
        for net, v in res["nets"].items():
            if v.get("psm") and v["psm"]["rc"]:
                v["psm"]["error_file"] = str(od / f"psm_{net}.err")
                v["psm"]["error_file_violations"] = _err_violations(od / f"psm_{net}.err")
        res.update(info, wall_s=round(time.time() - t0, 1), pin_coverage=pin_coverage(od / "fast.json"))
        return apply_obligation(res, kit)
    except Exception as exc:  # noqa: BLE001 - fail closed: a crash of the check is not a PASS
        return not_run(f"ERROR: {type(exc).__name__}: {str(exc)[:200]}", wall_s=round(time.time() - t0, 1), **info)


if __name__ == "__main__":                 # stand-alone: pg_connectivity.py <routed.odb> <out dir> [image]
    import sys
    r = run(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else os.environ.get("ORFS_IMAGE", "openroad/orfs:latest"),
            "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad", docker=os.environ.get("SIGNOFF_DOCKER", "docker"),
            kit=os.environ.get("PG_KIT"))
    print(json.dumps(r, indent=1))
    sys.exit(1 if check_of(r)["blocking"] else 0)
