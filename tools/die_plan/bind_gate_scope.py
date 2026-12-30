#!/usr/bin/env python3
"""bind_gate_scope: which plan-gate findings stop a bind that emits only some types (GATE-SCOPE 12-25, COORD).

A bind with OT_BIND_ONLY_TYPES / --types was refused by findings on blocks it does not build (six QC binds, three findings on
"glue").  In such a bind
  stop    findings on the bound types, on their direct neighbours, every plan-wide finding, and every finding whose block is not certain;
  listed  findings that are certainly about other blocks, and registers inside a core of a neighbour (INSIDE): printed as NOT JUDGED HERE and kept in OUT/plan_gate_scope.json.
A full bind (no type list) judges everything.  The whole gate still runs, so a block that is not listed there WAS judged and passed.

Direct neighbour: a block at the other end of a lane or port of the bound type, a block whose clock landing or reset relay drives it (or
is driven by it), or a block whose outline is within one reset hop of it (seams).  The die clock and reset root is no neighbour just
because it is the common source.

The kit takes the file along.  Its sign-off record and the tally row carry the mark PLAN GATE PARTLY UNJUDGED (plan sha, types); it refuses
nothing.  The mark goes when a later full gate has passed on a plan in which the type is unchanged, and the record is judged again:
  python3 -I bind_gate_scope.py clear --kit KIT --plan FULL_PLAN.json --record PRE.json      (PRE.json: plan_gate_pre.py check --json, no --types)"""
import argparse
import hashlib
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_policy as GP  # noqa: E402

MARK = "PLAN GATE PARTLY UNJUDGED"
NOTE = "plan_gate_scope.json"
CLEAR = "plan_gate_full.json"
SCHEMA = "opentallas.plan_gate_scope.v1"

# FAIL classes whose line names its own block; the group is the block (type or partition).  A class that is not here ALWAYS stops.
_T = r"(?:type )?([A-Za-z_]\w*)(?=[\s:/\[]|$)"
SUBJECT = {c: _T for c in ("LANDREMAP", "LANDREMAP-BIND", "LANDREMAP-NOREMAP", "TAPNAME", "TAPNAME-RETAP", "TAPOFF-MISSING", "RESETPUB",
                           "RESETID", "MACROGHOST", "MACROGHOST-PHYS", "GENDRY", "GEOM-EXCEPTION", "GEOM-STATION-IN-CORE", "GEOM-START-BUILT",
                           "KITFIT-CORE-AREA", "KITFIT-OUTLINE", "KITFIT-OVERLAP", "KITFIT-HALO", "SITEGRID", "PINTRACK", "KVHALO",
                           "DERIVEDNAME", "STARTRAW", "ENTRYFOOT", "LEAFPARAM", "ADV-SITE-OFF-OUTLINE", "ADV-C2-REACH")}
OWN_ONLY = {"STARTRAW"}      # classes on the inside of one block: a finding on a finished neighbour that is not built does not touch the bound type
INSIDE = {"GEOM-STATION-IN-CORE", "GEOM-START-BUILT"}      # COORD 12-26: a register inside a core of its own block stops the bind of that type and the full bind, never a neighbour's
SUBJECT["RELAYNAMES"] = r"NAMES ([A-Za-z_]\w*):"
SUBJECT["RELAYSINK"] = r"relay_depth ([A-Za-z_]\w*):"
SUBJECT["EMITNAME"] = r"partition ([A-Za-z_]\w*):"
SUBJECT["RELAYPLACE"] = r"hop to ([A-Za-z_]\w*):"
_REMAP_RUN = re.compile(r"^FAIL LANDREMAP RUN landing_remap: .* --types (\S+) ")
_PATHS = re.compile(r"(?<!\S)(?:/\S+|\S+\.(?:json|lef|lib|py|sv|v|tcl|odb))(?=[\s,;:)]|$)")


def _box(t, p):
    o = t["outline_um"]
    if isinstance(o[0], (list, tuple)):
        xs, ys = [q[0] for q in o], [q[1] for q in o]
        w, h = max(xs), max(ys)
    else:
        w, h = o[0], o[1]
    if str(p.get("orient") or "").upper() in ("R90", "R270", "MXR90", "MYR90", "W", "E", "FW", "FE"):
        w, h = h, w
    x, y = p["origin_um"][:2]
    return float(x), float(y), float(x) + float(w), float(y) + float(h)


def _gap(a, b):
    """distance along x plus distance along y between two boxes (0 = they touch or overlap)"""
    return max(a[0] - b[2], b[0] - a[2], 0.0) + max(a[1] - b[3], b[1] - a[3], 0.0)


def neighbours(raw, bound):
    """{type: why} of the direct neighbours of the bound types.  A plan that cannot be read this way raises: the caller then judges everything."""
    types, parts = raw["partition_types"], {p["name"]: p for p in raw["partitions"]}
    ty = {n: p["type"] for n, p in parts.items()}
    mine = {n for n, t in ty.items() if t in bound}
    if set(bound) - set(ty.values()):
        raise ValueError(f"bound type(s) with no block in the plan: {sorted(set(bound) - set(ty.values()))[:4]}")
    why = {}

    def add(names, text):
        for n in names:
            if n in ty and ty[n] not in bound:
                why.setdefault(ty[n], text)

    def ends(row):
        return {(row.get(k) or {}).get("part") for k in ("src", "dst")} - {None}
    ports = {p["id"]: ends(p) for p in raw.get("ports") or []}
    for pid, e in ports.items():
        if e & mine:
            add(e, f"port {pid}")
    for ln in raw.get("lanes") or []:
        e = set().union(*(ports[x] for x in ln.get("ports") or [])) if ln.get("ports") else set()
        if e & mine:
            add(e, f"lane {ln.get('id')}")
    root = [((raw.get(k) or {}).get("source") or {}) for k in ("clock", "reset")]
    root = {(r.get("part"), r.get("bus")) for r in root if isinstance(r, dict) and r.get("part")}
    for e in ((raw.get("clock") or {}).get("landing_network") or {}).get("edges") or []:
        src = e.get("src") or {}
        if (src.get("part"), src.get("bus")) not in root and ends(e) & mine:
            add(ends(e), f"clock landing {e.get('id')}")
    rows = (raw.get("reset") or {}).get("die_relays") or {}
    for child, row in (rows.items() if isinstance(rows, dict) else ((r.get("part"), r) for r in rows)):
        if row.get("parent") not in {r for r, _bus in root} and {child, row.get("parent")} & mine:
            add({child, row.get("parent")}, f"reset relay {row.get('parent')} -> {child}")
    reach = float((raw.get("reset") or {}).get("hop_um") or 405.0)
    box = {n: _box(types[p["type"]], p) for n, p in parts.items()}
    for n in sorted(mine):
        for q in box:
            if q not in mine and _gap(box[n], box[q]) <= reach:
                add({q}, f"within {reach:g} um of {n}")
    return why


class Scope:
    """bound types + neighbours of one plan, and the verdict per finding line"""

    def __init__(self, raw, bound):
        self.bound = set(bound)
        self.why = neighbours(raw, self.bound)
        self.judged = self.bound | set(self.why)
        self.types = set(raw["partition_types"])
        try:
            self.build, self.finished = GP.type_list("OT_PRE_BUILD_TYPES"), GP.type_list("OT_PRE_FINISHED_TYPES")
        except ValueError:                                  # the gate's own line on the list stops the bind
            self.build = self.finished = None
        self.part = {p["name"]: p["type"] for p in raw["partitions"]}
        self.items = {}                                     # port and lane names -> the types at their ends
        for p in raw.get("ports") or []:
            self.items[p["id"]] = {self.part.get((p.get(k) or {}).get("part")) for k in ("src", "dst")}
        for ln in raw.get("lanes") or []:
            self.items.setdefault(ln["id"], set()).update(*(self.items.get(x, set()) for x in ln.get("ports") or []))

    def owners(self, name):
        """the types a word may mean (a name can be a type and a block at once)"""
        out = {name} & self.types
        if name in self.part:
            out.add(self.part[name])
        return out | self.items.get(name, set())

    def other_block(self, line):
        """the type a FAIL line is certainly about when that type is neither bound nor a neighbour; None = the line stops the bind"""
        m = _REMAP_RUN.match(line)
        if m:
            names = set(m[1].split(","))
            return sorted(names)[0] if names and names <= self.types and not names & self.judged else None
        w = line.split(None, 2)
        if len(w) < 3 or w[0] != "FAIL":
            return None
        rx = SUBJECT.get(w[1].rstrip(":"))
        if rx is None or "not checked" in line or "UNCHECKED" in line:
            return None
        if w[1] == "RELAYPLACE" and " ...;" in line:         # a cut list may hide a relay inside a bound block
            return None
        m = re.match(rx, w[2])
        own = self.owners(m[1]) if m else set()
        if len(own) != 1:
            return None
        if w[1].rstrip(":") in INSIDE:
            t = next(iter(own))
            return None if t in self.bound else t
        if w[1] in OWN_ONLY:
            t = next(iter(own))
            if t in self.bound or t in (self.build or ()):
                return None
            if GP.finished_only(t, self.build, self.finished, limited=True):
                return t
        named = set().union(*(self.owners(x) for x in re.findall(r"\w+", _PATHS.sub(" ", w[2]))))
        return None if (own | named) & self.judged else next(iter(own))

    def split(self, lines):
        """-> (lines that stay, {type: [FAIL lines set aside]})"""
        keep, aside = [], {}
        for x in lines:
            t = self.other_block(x) if x.startswith("FAIL ") else None
            if t is None:
                keep.append(x)
            else:
                aside.setdefault(t, []).append(x)
        return keep, aside


# What to do about a stopping class (COORD 12-25: a bind that stops says how to go on).  Longest matching name; from the class notes in plan_gate_pre.py.
FIX = {
    "VIEWSHA": "re-cut the row to the signed view of the signed view table (signed_view_gate.py names file and sha); never edit the table to match a row",
    "SCHEMA": "bind with the tools the plan was made with (or newer), or correct the key in the plan row",
    "SCHEMA-INVALID": "correct the plan row the line names",
    "INPUT": "restore the file, or correct its path in the plan or as-built list",
    "INPUT-NO-ASBUILT": "name the as-built list with --asbuilt",
    "VIEW-NOOBS": "use a view of the core that has its blockages and power pins",
    "START-SETTLE": "raise the settle time to the one the line names, or derive the start table again",
    "PRE-INPUT-STOP": "restore the file, or correct its path in the plan or as-built list",
    "TOOLS": "use one complete tool release instead of files from several",
    "TOOLROOT": "start the bind from the release named in the line",
    "ROWS": "dry-run the rows on the emitted RTL and pass the proof in OT_PRE_ROWS_PROOFS",
    "GEOM": "move the station or relay off the hard core",
    "RESVMACRO": "place the die clock tree clear of every macro of the type (keepouts with halo) and derive the reserved rects again",
    "GEOM-START-BUILT": "complete the entry in tools/die_plan/start_in_core_built.json, or remove it",
    "GEOM-EXCEPTION": "correct the row's station_in_core_exceptions entry",
    "KITFIT": "move the core, or enlarge the outline and regenerate the plan",
    "KVHALO": "set clock.die_bays_macro_halo_um to the wanted value",
    "SITEGRID": "move the site to the legal origin named in the line",
    "PINTRACK": "move the core so that its pins lie on the routing tracks",
    "ADV-SITE-OFF-OUTLINE": "move the site, pin or tap inside the outline",
    "ADV-PHASE-BIND": "correct the clock phase in the row, or bind again if the phase record is old",
    "ADV-C2-REACH": "add a station or move the ends closer",
    "LANDREMAP": "run tools/die_plan/landing_remap.py BASE PLAN OUT --types TYPE",
    "LANDREMAP-NOREMAP": "landing_remap.py cannot do it: place the landing branch again with a plan row",
    "REMAP-BASE-CHAIN": "restore the root plan, or name the base in OT_PLAN_REMAP_BASE",
    "TAPNAME": "give the added taps the expected names",
    "TAPNAME-RETAP": "run retap.py again on this base",
    "TAPOFF-MISSING": "run tools/die_plan/tap_offset_cover.py fill PLAN OUT --types TYPE",
    "TAPREBIND": "run retap.py again on this base, so that every tap name keeps its place",
    "CORETAPMEAN": "run tools/die_plan/coretap_mean.py ops PLAN TREE OUT and apply the result",
    "RESETPUB": "solve and publish the reset rows again: retap.py --republish-reset",
    "RESETID": "solve and publish the reset rows again: retap.py --republish-reset",
    "ANCHORDRY": "record the reset anchor again (reset_anchor record)",
    "ANCHORDRY-ACCEPT": "correct the line in the file OT_ANCHORDRY_ALLOW names; it must be made for exactly this plan",
    "RELAYNAMES": "solve the reset tree again and take the relay names from it",
    "RELAYSINK": "take the relay names from the elaborated die, or remove the row",
    "RELAYPLACE": "add a relay or move this one closer",
    "ROWSINK": "derive the landing table again from this elaboration",
    "R8STALE": "derive the landing table again after the station change",
    "STARTRAW": "run tools/die_plan/reach_rules.py fix --rules 1 on the plan (START stage resets name relays from before the last tap change)",
    "DERIVEDNAME": "run tools/die_plan/landing_remap.py BASE PLAN OUT --resets rstnode",
    "ENTRYFOOT": "move the core taps together with the core (retap.py)",
    "FIXEDCYC": "set the lane's fixed_cycles to its table row",
    "ISTCYC": "run tools/die_plan/plan_gate_pre.py reprice --plan PLAN --baseline-plan BASE --out OUT",
    "ISTPRICE": "refresh the latency table for the lane",
    "SEATMATCH": "correct the relay_sites key so that it names a bound relay",
    "MODULES": "add the source of the module, or correct its name in the as-built list",
    "MACROGHOST": "remove the macro row, or bind the RTL that contains the macro",
    "EMITNAME": "bind with tools that write the same instance name in both places",
    "GENDRY": "correct what the kit generator reports in the line",
    "GENDRY-SKIPPED": "run it with --elab-dir and a finished bind, or give it more time (OT_PRE_GENDRY_TIMEOUT_S)",
    "LEAFPARAM": "correct the leaf's parameter in the plan or the as-built list",
    "DEADIN": "make the dead-input proof again for this source",
    "CABIND": "use the sidecar that belongs to this plan",
    "COMPOSEDROP": "put the row back, or list it in the plan's compose_drop_list",
    "PENDING-COVERED": "finish the items the plan still lists as pending",
}
UNCHECKED_FIX = "the check itself did not run: give it the input named in the line and start again"
NO_FIX = "no fix is noted for this class; see its note in tools/die_plan/plan_gate_pre.py"


def fix(line):
    w = (line.split() + ["", ""])[1].rstrip(":")
    if "UNCHECKED" in w or "not checked" in line:
        return UNCHECKED_FIX
    while w:
        if w in FIX:
            return FIX[w]
        w = w.rpartition("-")[0]
    return NO_FIX


def stop_message(fails, scope, aside, plan):
    """what a refusing gate says last: every stopping finding with its fix, those of the bound types first; findings on other types only as a number"""
    def own(x):
        rest = x.split(None, 2)[2:] or [""]
        return scope is None or bool(set().union(*(scope.owners(w) for w in re.findall(r"\w+", _PATHS.sub(" ", rest[0])))) & scope.bound)
    mine, near = [x for x in fails if own(x)], [x for x in fails if not own(x)]
    out = [f"REFUSED by plan_gate_pre: {len(fails)} finding(s) stop this bind" + (f" of {', '.join(sorted(scope.bound))}" if scope else "")]
    for title, xs in (("on the bound types" if scope else "", mine), ("on direct neighbours or the whole plan", near)):
        if xs and title:
            out.append(f"  {title}: {len(xs)}")
        for x in xs:
            out += [f"  - {x.removeprefix('FAIL ')}", f"    fix: {fix(x)}"]
    n = sum(map(len, aside.values()))
    if n:
        out.append(f"  not stopping: {n} finding(s) on {len(aside)} other type(s), see {NOTE} beside the bind")
    return out + [f"  check again: python3 -I tools/die_plan/plan_gate_pre.py check --tree . --plan {plan}",
                  "  OT_PLAN_GATE_PRE=warn goes on without the fixes; its kits are marked DO_NOT_COUNT for good"]


def listing(aside):
    def why(x):
        if x.split(None, 2)[1].rstrip(":") in INSIDE:
            return "not bound; it lies inside that block and stops only its own bind"
        return "not bound, and no neighbour or finished and not built" if x.split(None, 2)[1] in OWN_ONLY else "not bound and no neighbour"
    return [f"NOT JUDGED HERE ({t}, {why(x)}): {x}" for t, xs in sorted(aside.items()) for x in xs]


def type_digest(raw, tn):
    """sha256 of what a plan says about one type: its row, its blocks, and the ports and lanes at them"""
    mine = {p["name"] for p in raw["partitions"] if p["type"] == tn}
    ports = [p for p in raw.get("ports") or [] if {(p.get(k) or {}).get("part") for k in ("src", "dst")} & mine]
    ids = {p["id"] for p in ports}
    lanes = [x for x in raw.get("lanes") or [] if ids & set(x.get("ports") or [])]
    body = [raw["partition_types"].get(tn), sorted((p for p in raw["partitions"] if p["name"] in mine), key=lambda p: p["name"]),
            sorted(ports, key=lambda p: p["id"]), sorted(lanes, key=lambda x: x["id"])]
    return hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()


def note(raw, plan_sha, scope, aside, out, skip=(), state="done"):
    return dict(schema=SCHEMA, state=state, time=round(time.time()), plan_sha256=plan_sha, bind_out=str(Path(out).absolute()),
                bound=sorted(scope.bound), neighbours=dict(sorted(scope.why.items())), not_judged=dict(sorted(aside.items())),
                skip=sorted({str(s).upper() for s in skip}), type_digest={t: type_digest(raw, t) for t in sorted(scope.bound)})


def write_note(out, doc):
    """OUT/plan_gate_scope.json; doc None (a full bind) removes an old one"""
    p = Path(out) / NOTE
    if doc is None:
        p.unlink(missing_ok=True)
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(json.dumps(doc, indent=1) + "\n")
    tmp.replace(p)


def _read(p):
    try:
        d = json.loads(Path(p).read_text())
    except FileNotFoundError:
        return None
    except (OSError, ValueError) as e:
        return dict(state="unreadable", error=f"{type(e).__name__}: {str(e)[:120]}")
    return d if isinstance(d, dict) and d.get("schema") == SCHEMA else dict(state="unreadable", error="not a plan gate scope file")


def settled(doc):
    """a file written before the gate had finished: the finished one of the same bind, when it can be read here"""
    if doc and doc.get("state") == "pending":
        live = _read(Path(doc.get("bind_out") or "/nonexistent") / NOTE)
        if live and live.get("state") == "done" and live.get("plan_sha256") == doc.get("plan_sha256") and live.get("bound") == doc.get("bound"):
            return live
    return doc


def is_open(doc):
    """True when something was not judged, or that cannot be told"""
    return bool(doc) and not (doc.get("state") == "done" and doc.get("not_judged") == {})


def to_kit(src, kit):
    """the bind's file (kit RTL copy) goes into the kit when it is open; -> True when it does"""
    doc = settled(_read(src))
    dst = Path(kit) / NOTE
    if not is_open(doc):
        dst.unlink(missing_ok=True)
        return False
    write_note(kit, doc)
    return True


def kit_rtl_to_kit(kit_rtl_json, kit):
    """to_kit for a kit made from bound RTL: its own copy first (sha checked), then the bind folder kit_rtl.json names"""
    import bound_r8_straps as BRS
    j = Path(kit_rtl_json)
    f = BRS.bind_file(j, json.loads(j.read_text()), NOTE) if j.is_file() else None
    return to_kit(f or j.with_name(NOTE), kit)


def clear_problem(doc, clear):
    """None when `clear` is a passing full gate that covers the kit's type, else the reason"""
    if not isinstance(clear, dict) or not isinstance(clear.get("record"), dict):
        return "no readable gate record"
    r = clear["record"]
    if r.get("record") != "PRE-RECORD-1125" or r.get("types") is not None:
        return "the gate record is not one of a full gate (it is limited to some types)"
    if r.get("result") != "PASS" or r.get("fails") or r.get("crash_warn"):
        return "the full gate did not pass"
    if clear.get("inherited"):
        return f"the full gate passed only against a base plan with {len(clear['inherited'])} old finding(s)"
    more = sorted(set(r.get("skip") or ()) - set(doc.get("skip") or ()) - {"ADVISORY"})
    if more:
        return f"the full gate skipped {', '.join(more)}, which the bind had judged"
    if clear.get("plan_sha256") != r.get("plan_sha256"):
        return "the gate record is of another plan"
    for t, d in (doc.get("type_digest") or {"?": None}).items():
        if not d or (clear.get("type_digest") or {}).get(t) != d:
            return f"type {t} differs between the kit's plan and the plan of the full gate"
    return None


def kit_mark(*kits):
    """None when nothing is open for the kit, else what sign-off writes into the record: a loud mark, never a reason (OWNER 12-03: paperwork never
    blocks; COORD 12-25).  kits: the kit folder, then its parent kit"""
    for k in dict.fromkeys(str(x) for x in kits if x):
        doc = settled(_read(Path(k) / NOTE))
        if not is_open(doc):
            continue
        t = sorted(doc.get("not_judged") or {})
        if doc.get("state") == "unreadable":
            why = f"{k}/{NOTE} cannot be read ({doc['error']})"
        else:
            p = Path(k) / CLEAR
            why = "there is no later full gate"
            if p.exists():
                try:
                    why = clear_problem(doc, json.loads(p.read_text()))
                except (OSError, ValueError) as e:
                    why = f"{CLEAR} cannot be read: {type(e).__name__}"
            if why:
                what = f"findings on {', '.join(t[:6])}{' ...' if len(t) > 6 else ''} were not judged" if t else "the plan gate had not finished"
                why = f"bind limited to {', '.join(doc.get('bound') or ['?'])}: {what}; {why}"
        if why:
            sha = str(doc.get("plan_sha256") or "")
            return dict(mark=f"{MARK} (plan {sha[:12] or 'unknown'}): {why}", plan_sha256=sha, types=t, bound=doc.get("bound") or [])
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("clear", help="store a passing full gate in a kit whose bind left findings unjudged")
    c.add_argument("--kit", required=True)
    c.add_argument("--plan", required=True, help="the plan the full gate judged")
    c.add_argument("--record", required=True, help="its record (plan_gate_pre.py check --json, or a file of the record store)")
    s = sub.add_parser("status", help="exit 1 when something is open")
    s.add_argument("--kit", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "status":
        m = kit_mark(a.kit)
        print(f"GATE-SCOPE {'OPEN ' + m['mark'] if m else 'NOTHING OPEN'}")
        return int(bool(m))
    doc = settled(_read(Path(a.kit) / NOTE))
    if not is_open(doc):
        print("GATE-SCOPE NOTHING OPEN")
        return 0
    if doc.get("state") == "unreadable":
        print(f"GATE-SCOPE REFUSED {kit_mark(a.kit)['mark']}")
        return 1
    blob, rec = Path(a.plan).read_bytes(), json.loads(Path(a.record).read_text())
    raw, r = json.loads(blob), rec.get("pre_record", rec)
    inherited = list(rec.get("inherited") or [])
    clear = dict(schema="opentallas.plan_gate_full.v1", plan=str(Path(a.plan).absolute()), plan_sha256=hashlib.sha256(blob).hexdigest(),
                 type_digest={t: type_digest(raw, t) for t in doc.get("type_digest") or {}}, inherited=inherited, record=r)
    why = clear_problem(doc, clear)
    if why:
        print(f"GATE-SCOPE REFUSED {why}")
        return 1
    (Path(a.kit) / CLEAR).write_text(json.dumps(clear, indent=1) + "\n")
    print(f"GATE-SCOPE CLEARED {a.kit} by the full gate of plan {clear['plan_sha256'][:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
