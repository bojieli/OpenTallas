#!/usr/bin/env python3
"""rows_kv_pvresetrefs.py PLAN_IN PLAN_OUT REPORT [--types RE] [--plan-dir DIR] [--tree DIR]   (KV-AREA-PVTILE 12-08)

After a row re-arranges a pv type and its taps are renumbered, some reset references still name a tap relay the type's collector tree
does not have (bind EMIT: "collector source X: reset tap rst_n_t<k> absent", "reset-tree relay absent", "reader / writer START raw reset
rst_n_t<k> has no registered wavefront driver").  Only such ABSENT references are touched, by the rule the contract is composed with:
the tap nearest the object (Manhattan; collector source: its pin_xy_um; START stage: its xy_um), among the taps whose rst_n_t<i>
relay the tree holds.  Present references are left as they are (many do not name their nearest tap; counted in the report).
Self-check: every reference of every selected type resolves in its tree after the row; any type left with an absent one fails (rc 1)."""
import argparse
import json
import os
import re
import sys
from pathlib import Path

RST = re.compile(r"^rst_n_t(\d+)$")
START_KEYS = ("landing_reader_start", "landing_writer_start")


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def tap_index(name):
    return 0 if name == "clk" else int(name[5:])


def fix_type(t, taps):
    """taps: [(name, x, y)] of the type's die tap grid.  -> record"""
    ck = t.get("clock") or {}
    c = ck.get("landing_contract") or {}
    relays = {r.get("q") for r in (c.get("collector_tree") or {}).get("relays") or []}
    cand = [(tap_index(n), x, y) for n, x, y in taps if "rst_n_t%d" % tap_index(n) in relays]
    rec = dict(sources_absent=0, sources_fixed=0, stages_absent=0, stages_fixed=0, left=[], not_nearest_untouched=0, moves=[])
    if not relays or not cand:
        rec["left"].append("no collector tree relays" if not relays else "no tap with a relay")
        return rec

    def nearest(xy):
        i, x, y = min(cand, key=lambda a: (man((a[1], a[2]), xy), a[0]))
        return i, round(man((x, y), xy), 1)
    for s in c.get("collector_local_sources") or []:
        node = s.get("node") or ("rst_n_t%s" % s.get("tap"))
        if node in relays:
            continue
        rec["sources_absent"] += 1
        pin = s.get("pin_xy_um") or s.get("xy_um")
        if not pin:
            rec["left"].append(("source", s.get("name"), "no pin_xy_um"))
            continue
        i, d = nearest(pin)
        rec["moves"].append(("source", s.get("name"), node, "rst_n_t%d" % i, d))
        s["tap"], s["node"] = i, "rst_n_t%d" % i
        rec["sources_fixed"] += 1
    for ch in c.get("collector_children") or []:        # a child collector hangs at a tap too ("collector rst_n_t<k>: reset-tree relay absent")
        node = ch.get("node") or ("rst_n_t%s" % ch.get("tap", 0))
        if node in relays or node == "rst_root_n":
            continue
        rec["sources_absent"] += 1
        i, d = nearest(ch["xy_um"]) if ch.get("xy_um") else (None, None)
        if i is None:
            rec["left"].append(("child", ch.get("part"), "no xy_um"))
            continue
        rec["moves"].append(("child", ch.get("part"), node, "rst_n_t%d" % i, d))
        ch["tap"], ch["node"] = i, "rst_n_t%d" % i
        rec["sources_fixed"] += 1
    for k in START_KEYS:
        for br, v in ((ck.get(k) or {}).get("branches") or {}).items():
            for n, st in enumerate(v.get("stages") or []):
                m = RST.match(str(st.get("raw_reset")))
                if not m or st["raw_reset"] in relays:
                    continue
                rec["stages_absent"] += 1
                if not st.get("xy_um"):
                    rec["left"].append((k, br, n, "no xy_um"))
                    continue
                i, d = nearest(st["xy_um"])
                rec["moves"].append((k + ":" + br, n, st["raw_reset"], "rst_n_t%d" % i, d))
                st["raw_reset"] = "rst_n_t%d" % i
                rec["stages_fixed"] += 1
    return rec


def fix_sidecar(side_type, t, taps):
    """the bind takes the collector sources from the landing sidecar (collector.types.<type>), not from the plan, and the sidecar's own
    tree is the OLD one.  The plan (already fixed) is the authority: a sidecar source takes the node / tap the plan's source of the
    same name holds; a sidecar source the plan does not have takes the nearest tap with a relay in the PLAN's tree.  -> record"""
    c = (t.get("clock") or {}).get("landing_contract") or {}
    relays = {r.get("q") for r in (c.get("collector_tree") or {}).get("relays") or []}
    cand = [(tap_index(n), x, y) for n, x, y in taps if "rst_n_t%d" % tap_index(n) in relays]
    plan_node = {s_["name"]: s_.get("node") or ("rst_n_t%s" % s_.get("tap")) for s_ in c.get("collector_local_sources") or []}
    pkids = c.get("collector_children") or []
    rec = dict(sources=0, fixed=0, not_in_plan=0, left=[])
    kids = side_type.get("children") or []
    if len(kids) == len(pkids):                      # the bind pairs them by index (landing_collector.plan_keyed_sources)
        for ks, kp in zip(kids, pkids):
            want = kp.get("node") or "rst_n_t%s" % kp.get("tap", 0)
            if (ks.get("node") or "rst_n_t%s" % ks.get("tap", 0)) != want:
                ks["node"], ks["tap"] = want, int(want[7:]) if want[7:].isdigit() else 0
                rec["fixed"] += 1
    else:
        rec["left"].append("children count differs: plan %d sidecar %d" % (len(pkids), len(kids)))
    for s_ in side_type.get("local_sources") or []:
        rec["sources"] += 1
        node = s_.get("node") or ("rst_n_t%s" % s_.get("tap"))
        want = plan_node.get(s_.get("name"))
        if want is None:
            rec["not_in_plan"] += 1
            if node in relays:
                continue
            pin = s_.get("pin_xy_um") or s_.get("xy_um")
            if not pin or not cand:
                rec["left"].append(s_.get("name"))
                continue
            i, _x, _y = min(cand, key=lambda a: (man((a[1], a[2]), pin), a[0]))
            want = "rst_n_t%d" % i
        if want != node:
            s_["node"], s_["tap"] = want, int(want[7:])
            rec["fixed"] += 1
    return rec


def sidecar_mismatch(side_type, t):
    """names of sources whose node differs between the sidecar and the plan"""
    c = (t.get("clock") or {}).get("landing_contract") or {}
    plan = {s_["name"]: s_.get("node") or ("rst_n_t%s" % s_.get("tap")) for s_ in c.get("collector_local_sources") or []}
    out = [s_["name"] for s_ in side_type.get("local_sources") or []
           if s_.get("name") in plan and (s_.get("node") or "rst_n_t%s" % s_.get("tap")) != plan[s_["name"]]]
    kp = c.get("collector_children") or []
    ks = side_type.get("children") or []
    out += [("child", i) for i, (a, b) in enumerate(zip(ks, kp))
            if (a.get("node") or "rst_n_t%s" % a.get("tap", 0)) != (b.get("node") or "rst_n_t%s" % b.get("tap", 0))]
    return out


def check_type(t):
    """number of reference objects still absent from the tree"""
    ck = t.get("clock") or {}
    c = ck.get("landing_contract") or {}
    relays = {r.get("q") for r in (c.get("collector_tree") or {}).get("relays") or []}
    bad = [("child", ch.get("part")) for ch in c.get("collector_children") or []
           if (ch.get("node") or "rst_n_t%s" % ch.get("tap", 0)) not in relays and (ch.get("node") or "") != "rst_root_n"]
    bad += [s.get("name") for s in c.get("collector_local_sources") or [] if (s.get("node") or "rst_n_t%s" % s.get("tap")) not in relays]
    for k in START_KEYS:
        for br, v in ((ck.get(k) or {}).get("branches") or {}).items():
            bad += [(br, st["raw_reset"]) for st in v.get("stages") or [] if RST.match(str(st.get("raw_reset"))) and st["raw_reset"] not in relays]
    return bad


def apply_start_settle(raw, side, plan_path, mod=None):
    """re-derive the landing sidecar START boot numbers from the (fixed) plan with rows_start_settle.derive (the tool the PRE START-SETTLE check
    is made for: max wavefront release from reset_tree.wf_plan, ready bound = plan_gate_pre.start_settle_bound, root_settle_cycles = max(recorded,
    ready)).  A collector re-attach changes which taps the collectors hang on, so these numbers have to follow it; never a hand edit.
    -> (side', report); the plan's clock.landing_network.count_aligned_bind.root_settle_cycles follows when present"""
    if mod is None:
        import importlib
        mod = importlib.import_module("rows_start_settle")
    side2, rep = mod.derive(raw, plan_path, side)
    mod.apply_plan(raw, side2["count_aligned"]["root_settle_cycles"])
    return side2, rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in"), ap.add_argument("plan_out"), ap.add_argument("report")
    ap.add_argument("--types", default=r"^kv3_pv")
    ap.add_argument("--plan-dir", help="directory of the plan's files; default: PLAN_IN's")
    ap.add_argument("--tree", default=os.environ.get("OT_REPO_ROOT", "."))
    ap.add_argument("--sidecar", help="landing sidecar json (collector.types.<type>) the bind reads; rewritten to --sidecar-out")
    ap.add_argument("--sidecar-out")
    ap.add_argument("--tools", help="die_plan tools directory (default: this file's directory)")
    ap.add_argument("--start-settle", action="store_true", help="after the collector fix, re-derive the sidecar START boot numbers (needs --sidecar): rows_start_settle.derive")
    a = ap.parse_args(argv)
    if Path(a.plan_in).resolve() == Path(a.plan_out).resolve():
        raise SystemExit("PLAN_OUT must differ from PLAN_IN")
    sys.path.insert(0, str(Path(a.tools or Path(__file__).resolve().parent)))
    tree = Path(a.tree).resolve()
    here = Path(a.plan_dir or Path(a.plan_in).resolve().parent).resolve()
    if not here.is_dir():
        raise SystemExit(f"PVRESETREFS: --plan-dir {here} is not a directory")
    os.environ["OT_REPO_ROOT"] = str(tree)
    os.chdir(tree)
    import schema
    raw = json.loads(Path(a.plan_in).read_text())
    plan = schema.Plan(raw, here / "die_plan.json")
    rx = re.compile(a.types)
    rep, bad = {}, {}
    side = json.loads(Path(a.sidecar).read_text()) if a.sidecar else None
    if side and (not a.sidecar_out or Path(a.sidecar_out).resolve() == Path(a.sidecar).resolve()):
        raise SystemExit("PVRESETREFS: --sidecar needs a different --sidecar-out")
    for tn in sorted(raw["partition_types"]):
        t = raw["partition_types"][tn]
        if not rx.search(tn) or not (t.get("clock") or {}).get("landing_contract"):
            continue
        rep[tn] = fix_type(t, [tuple(v) for v in schema.tap_grid(plan, tn)])
        left = check_type(t)
        rep[tn]["absent_after"] = len(left)
        stype = (((side or {}).get("collector") or {}).get("types") or {}).get(tn)
        if stype:
            rep[tn]["sidecar"] = fix_sidecar(stype, t, [tuple(v) for v in schema.tap_grid(plan, tn)])
            rep[tn]["sidecar"]["mismatch_after"] = len(sidecar_mismatch(stype, t))
            left = left + rep[tn]["sidecar"]["left"] + sidecar_mismatch(stype, t)
        if left or rep[tn]["left"]:
            bad[tn] = left or rep[tn]["left"]
        if rep[tn]["sources_absent"] or rep[tn]["stages_absent"] or left:
            r = rep[tn]
            print("PVRESETREFS", tn, "sources", r["sources_absent"], "->", r["sources_fixed"], "stages", r["stages_absent"], "->",
                  r["stages_fixed"], "absent after", len(left), flush=True)
    if side and a.start_settle:
        side, ss = apply_start_settle(raw, side, here / "die_plan.json")
        rep["_start_settle"] = ss
        print("PVRESETREFS start-settle", ss, flush=True)
    if side:
        Path(a.sidecar_out).write_text(json.dumps(side, separators=(",", ":")) + "\n")
        print("PVRESETREFS sidecar", a.sidecar, "->", a.sidecar_out, "sources fixed", sum(r.get("sidecar", {}).get("fixed", 0) for r in rep.values()), flush=True)
    Path(a.plan_out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(a.report).write_text(json.dumps(dict(row="KV-PV-RESETREFS", types=rep, failed=bad), indent=1) + "\n")
    print("PVRESETREFS types", len(rep), "fixed", sum(r["sources_fixed"] + r["stages_fixed"] for r in rep.values()), "types left with an absent reference",
          len(bad), flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
