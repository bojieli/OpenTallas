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


def check_type(t):
    """number of reference objects still absent from the tree"""
    ck = t.get("clock") or {}
    c = ck.get("landing_contract") or {}
    relays = {r.get("q") for r in (c.get("collector_tree") or {}).get("relays") or []}
    bad = [s.get("name") for s in c.get("collector_local_sources") or [] if (s.get("node") or "rst_n_t%s" % s.get("tap")) not in relays]
    for k in START_KEYS:
        for br, v in ((ck.get(k) or {}).get("branches") or {}).items():
            bad += [(br, st["raw_reset"]) for st in v.get("stages") or [] if RST.match(str(st.get("raw_reset"))) and st["raw_reset"] not in relays]
    return bad


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in"), ap.add_argument("plan_out"), ap.add_argument("report")
    ap.add_argument("--types", default=r"^kv3_pv")
    ap.add_argument("--plan-dir", help="directory of the plan's files; default: PLAN_IN's")
    ap.add_argument("--tree", default=os.environ.get("OT_REPO_ROOT", "."))
    ap.add_argument("--tools", help="die_plan tools directory (default: this file's directory)")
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
    for tn in sorted(raw["partition_types"]):
        t = raw["partition_types"][tn]
        if not rx.search(tn) or not (t.get("clock") or {}).get("landing_contract"):
            continue
        rep[tn] = fix_type(t, [tuple(v) for v in schema.tap_grid(plan, tn)])
        left = check_type(t)
        rep[tn]["absent_after"] = len(left)
        if left or rep[tn]["left"]:
            bad[tn] = left or rep[tn]["left"]
        if rep[tn]["sources_absent"] or rep[tn]["stages_absent"] or left:
            r = rep[tn]
            print("PVRESETREFS", tn, "sources", r["sources_absent"], "->", r["sources_fixed"], "stages", r["stages_absent"], "->",
                  r["stages_fixed"], "absent after", len(left), flush=True)
    Path(a.plan_out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(a.report).write_text(json.dumps(dict(row="KV-PV-RESETREFS", types=rep, failed=bad), indent=1) + "\n")
    print("PVRESETREFS types", len(rep), "fixed", sum(r["sources_fixed"] + r["stages_fixed"] for r in rep.values()), "types left with an absent reference",
          len(bad), flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
