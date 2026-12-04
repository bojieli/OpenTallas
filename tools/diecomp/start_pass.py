#!/usr/bin/env python3
"""HEAD die START provider as one compiler pass: clean plan + sidecar -> row + ops + stages + report.

Thin driver, no new solver.  Steps:
  1 resolve  tools/die_plan/start_tree_resolve.py resolve (die START tree on the given arrivals and flop-bay maps)
  2 share    one physical START origin for two abutted START inputs (--share-start; from DIE-INTEG stage_v3.py, 12-01)
  3 reseat   move stage clusters that are off a free flop bay (from DIE-INTEG reseat.py, 12-01; uses the resolver Placer)
  4 check    provider check, bay audit per type, origins / ring windows on the same arrivals, ops files (row_gate.apply_ops)
Arrivals are inputs: a placement from step 3 is NOT re-timed on built taps of its own sites.  Nothing is adopted.

PASS ORDER (STRATEGY RULINGS-HEAD-2, 2026-12-03): run this START pass FIRST, then tools/diecomp/count_align.py, from ONE set of
built arrivals -- the ring constants K depend on the START tree, so the two are one solve on one built clock.
Limits: the placer checks that a flop bay is free, not the rail orientation of its row; about half of the W14a flops need the
die cell flipped (FS), and the manifest does not carry the orientation.
"""
import argparse
import collections
import csv
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(TOOLS / "die_plan"), str(TOOLS / "s81_head")]

import clock_bay_legal as legal            # noqa: E402
import clock_free_bays as bays             # noqa: E402
import die_owned                           # noqa: E402
import die_trial                           # noqa: E402
import row_gate                            # noqa: E402
import schema                              # noqa: E402
import start_provider_plan as sp           # noqa: E402
import start_stage_emit                    # noqa: E402
import start_tree_resolve as tr            # noqa: E402


def load(p):
    return json.loads(Path(p).read_text())


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def dump(d, name, value):
    (d / name).write_text(json.dumps(value) + "\n")


def pairs(items):
    return dict(x.split("=", 1) for x in items or [])


def resolve(a, maps):
    d = a.out / "resolve"
    cmd = [sys.executable, "-B", str(TOOLS / "die_plan/start_tree_resolve.py"), "resolve", "--plan", a.plan,
           "--sidecar", a.sidecar, "--stages", a.stages, "--out", str(d)]
    for flag, items in (("--arr", a.arr), ("--stage-arr", a.stage_arr)):
        for x in items or []:
            cmd += [flag, x]
    if a.crossings:
        cmd += ["--crossings", a.crossings]
    for t, f in sorted(maps.items()):
        cmd += ["--bays", f"{t}={f}"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    (a.out / "resolve.log").write_text(r.stdout + r.stderr)
    if r.returncode and not (d / "start_stages.json").exists():
        raise SystemExit(f"resolve failed rc={r.returncode}: see {a.out}/resolve.log\n{r.stderr[-3000:]}")
    return d, r.returncode


def share(a, src):
    """Two START inputs whose pins abut are one physical net: keep the first part's origin, alias the second to it."""
    d = a.out / "share"
    d.mkdir()
    doc, raw = load(src / "start_stages.json"), load(src / "plan.json")
    start = raw["clock"]["landing_network"]["start_tree"]
    start.pop("provider", None)
    removed, done = collections.Counter(), []
    for spec in a.share_start or []:
        keep, follow = spec.split(",")
        out = {o["dst_part"]: o for o in doc["die_outputs"]}
        k, f = out[keep], out[follow]
        if (k["stage"], k.get("launch", "rise")) != (f["stage"], f.get("launch", "rise")):
            raise SystemExit(f"--share-start {spec}: different stage/edge ({k['stage']}, {f['stage']}); not one origin")
        old = f["net"]
        f["logical_net"], f["net"] = old, k["net"]
        stage = next(s for s in doc["stages"] if s["id"] == k["stage"])
        if f.get("launch") == "fall":
            stage["neg_outputs"] = [x for x in stage["neg_outputs"] if x != follow]
            stage["flops"] -= 1
            stage["flop_rects_um"].pop()
            sites = stage["flop_rects_um"]
            stage["rect_um"] = [min(s[0] for s in sites), min(s[1] for s in sites),
                                max(s[2] for s in sites), max(s[3] for s in sites)]
            doc["counts"]["flops"] -= 1
            removed[stage["id"]] += 1
        uses = [u for u in start["uses"] if u["part"] == follow and u["pin"] == "cland_tstart_in"]
        if len(uses) != 1 or uses[0]["net"] != old:
            raise SystemExit(f"--share-start {spec}: unexpected START use {uses}")
        uses[0]["net"] = k["net"]
        done.append(dict(keep=keep, follow=follow, stage=stage["id"], net=k["net"]))
    doc["counts"]["physical_output_nets"] = len({o["net"] for o in doc["die_outputs"]})
    plan = sp.materialize(raw, doc, a.plan)
    status = sp.check(schema.Plan(plan, a.plan), plan["clock"]["landing_network"]["start_tree"]["provider"])
    if status["errors"]:
        raise SystemExit(f"provider check after share: {status['errors'][:8]}")
    dump(d, "plan.json", plan)
    dump(d, "start_stages.json", doc)
    (d / "start_stages.sv").write_text(start_stage_emit.manifest_sv(doc))
    for name in ("sidecar.json", "bind.json"):
        (d / name).write_bytes((src / name).read_bytes())
    with (src / "taps.tsv").open() as inp, (d / "taps.tsv").open("w") as out_:
        rows = csv.DictReader(inp, delimiter="\t")
        wr = csv.DictWriter(out_, fieldnames=rows.fieldnames, delimiter="\t", lineterminator="\n")
        wr.writeheader()
        for row in rows:
            if row["stage"] in removed:
                row["flops"] = str(int(row["flops"]) - removed[row["stage"]])
            wr.writerow(row)
    return d, done


def reseat(a, src, maps):
    """Move clusters with a flop off a free bay of its signed type to a site that keeps every registered edge in reach."""
    out = a.out / "final"
    out.mkdir()
    raw, doc = load(src / "plan.json"), load(src / "start_stages.json")
    P = schema.Plan(raw, a.plan)
    M = {t: bays.BayMap(bays.load_json(f), f) for t, f in maps.items()}
    source_tree = raw["clock"]["landing_network"]["start_tree"]
    provider = source_tree.pop("provider")
    rects = []
    for name, part in P.parts.items():
        x, y = part["origin_um"]
        w, h = P.types[part["type"]]["outline_um"]
        rects.append((name, part["type"], (x, y, x + w, y + h)))
    site_legal = die_trial.SiteMap(P).legal
    rows = {s["id"]: s for s in doc["stages"]}
    rows.update({r["id"]: dict(r, flop_rects_um=[r["rect_um"]], flops=1)
                 for s in doc["stages"] for r in s.get("reset_relays", [])})
    contracts = collections.defaultdict(list)
    for edge in provider["edges"]:
        for x, y in (("src", "dst"), ("dst", "src")):
            if (name := edge.get(f"{x}_stage")) is not None:
                contracts[name].append((edge.get(f"{y}_stage"), edge[f"{y}_rect_um"], edge["max_hop_um"]))

    def placer(omit=None):
        p = tr.Placer(rects, site_legal, M, P.to_type, P.to_die)
        for sid, stage in rows.items():
            if sid != omit:
                for r in stage["flop_rects_um"]:
                    p.take(r)
        return p

    def location(p, rect):
        x0, y0, x1, y1 = rect
        homes = {p.part_at(x, y) for x in (x0 + .001, x1 - .001) for y in (y0 + .001, y1 - .001)}
        if len(homes) != 1:
            return "part_boundary", None
        name, kind = next(iter(homes))
        if kind is None:
            return None, None
        if kind not in M:
            return kind, None
        u, v = P.to_type(name, (x0, y0)), P.to_type(name, (x1, y1))
        loc = tuple(round(min(i, j) * 1000) for i, j in zip(u, v))
        return (None if M[kind].free(*loc) else kind), name

    p = placer()
    queue = {}
    for sid, stage in rows.items():
        failures = sorted({kind for r in stage["flop_rects_um"] if (kind := location(p, r)[0])})
        if failures:
            queue[sid] = failures
    moved, held = {}, {}
    for sid, failures in queue.items():
        stage = rows[sid]
        start = stage["rect_um"]
        p = placer(sid)
        guard = [(rows[n]["rect_um"] if n else rect, reach) for n, rect, reach in contracts[sid]]
        for xy in tr.spiral(tr.centre(start), r_max=405.0):
            if not all(tr.hop([*xy, *xy], other) < reach for other, reach in guard):
                continue
            _, kind = p.part_at(*xy)
            if kind is not None and kind not in M:
                continue
            result = p.place(xy, stage["flops"])
            if result is None:
                continue
            box, flops, mapped = result
            if any(location(p, r)[0] for r in flops):
                continue
            if not all(tr.hop(box, other) <= reach for other, reach in guard):
                continue
            if "node_xy_um" in stage and tr.hop(box, [*stage["node_xy_um"], *stage["node_xy_um"]]) > 405:
                continue
            stage.update(rect_um=box, flop_rects_um=flops, bay_type=mapped)
            if "clock_pin_xy_um" in stage:
                stage["clock_pin_xy_um"] = box[:2]
            moved[sid] = dict(old=start, new=box, old_off=failures, bay_type=mapped)
            break
        else:
            held[sid] = dict(rect=start, reasons=failures, n_flops=stage["flops"])
    for s in doc["stages"]:
        for r in s.get("reset_relays", []):
            row = rows[r["id"]]
            r.update(rect_um=row["rect_um"], bay_type=row.get("bay_type"))
    new = sp.materialize(raw, doc, a.plan)
    check = sp.check(schema.Plan(new, a.plan), new["clock"]["landing_network"]["start_tree"]["provider"])
    if check["errors"]:
        raise SystemExit(f"provider check after reseat: {check['errors'][:6]}")
    for name, value in (("plan", new), ("start_stages", doc), ("source_provider_check", check)):
        dump(out, name + ".json", value)
    for name in ("sidecar.json", "bind.json", "start_stages.sv"):
        (out / name).write_bytes((src / name).read_bytes())
    with (src / "taps.tsv").open() as t, (out / "taps.tsv").open("w") as o:
        rd = csv.DictReader(t, delimiter="\t")
        wr = csv.DictWriter(o, fieldnames=rd.fieldnames, delimiter="\t", lineterminator="\n")
        wr.writeheader()
        for row in rd:
            if row["stage"] in moved:
                s = rows[row["stage"]]
                row["x_um"], row["y_um"] = s.get("clock_pin_xy_um", s["rect_um"][:2])
                row["bay_type"] = s.get("bay_type") or ""
                row["d_now_ps"] = ""
            wr.writerow(row)
    dump(out, "reseat_report.json", dict(moved=moved, held=held, max_hop_um=check["max_hop_um"],
                                          timing_basis="relocated taps need a readout on a built kit"))
    return out, moved, held, check


def bay_audit(a, row, maps):
    plan = schema.Plan(load(row / "plan.json"), a.plan)
    parts = legal.Parts(plan)
    M = {t: bays.BayMap(bays.load_json(f), f) for t, f in maps.items()}
    seats, per_type, failures = collections.Counter(), collections.defaultdict(collections.Counter), []
    for name, x0, y0, x1, y1 in die_owned.load_die_cells(row / "start_stages.json"):
        part = parts.at((x0 + x1) / 2, (y0 + y1) / 2)
        kind = plan.parts[part]["type"] if part else "(channel)"
        if not part:
            state = "channel"
        elif kind not in M:
            state = "unmapped"
        else:
            u, v = plan.to_type(part, (x0, y0)), plan.to_type(part, (x1, y1))
            xy = tuple(round(min(i, j) * 1000) for i, j in zip(u, v))
            state = "mapped" if M[kind].free(*xy) else "off_bay"
        seats[state] += 1
        per_type[kind][state] += 1
        if state in ("unmapped", "off_bay"):
            failures.append([name, state, kind])
    return dict(seats=dict(seats), per_type={k: dict(v) for k, v in sorted(per_type.items())}, failures=failures)


def timing(a, row):
    """Origins, reach and frozen ring windows of the final sites on the GIVEN arrivals (diagnostic: nearest-tap seed)."""
    side = load(a.sidecar)
    bound, ring = tr.bound_origins(side)
    plan = schema.Plan(load(row / "plan.json"), a.plan)
    doc = load(row / "start_stages.json")
    by_region = {s["region"]: s for s in doc["stages"]}
    logical = {s["dst_part"]: s for s in doc["die_outputs"]}
    pins = {part: tuple(sp.pin_rect(plan, part, tr.PIN_IN)[:2]) for part in logical}
    tree = tr.Tree(doc, pins, [])
    for region, node in tree.N.items():
        s = by_region[region]
        node.rect, node.pad, node.fall = s["rect_um"], s["pad"], s["edge_fall"]
        node.neg = {p for p in node.parts if logical[p]["launch"] == "fall"}
    corners = {}
    stage_arr = pairs(a.stage_arr)
    for c, f in pairs(a.arr).items():
        corners[c] = tr.Arrivals(load(f))
        if c in stage_arr:
            corners[c].add_stage_arr(Path(stage_arr[c]).read_text())
    cyc = tr.Cycles(corners, {p: bool(side["count_aligned"]["regions"][p]["edge_fall"]) for p in logical}, pins)
    D = doc["boot_cycles_added_vs_bound_start"]
    result = {}
    for c in corners:
        cyc.main = c
        v, n, got = tr.verify(tree, cyc, bound, D)
        moved = collections.Counter(got[p] - bound[p] for p in got if p in bound)
        result[c] = dict(v, origin_shift_vs_bound_hist={str(k): moved[k] for k in sorted(moved)},
                         parts_off_planned_shift={p: got[p] - bound[p] for p in got if p in bound and got[p] - bound[p] != D})
    out = dict(D_boot_cycles=D, ring=ring, by_corner=result)
    if a.crossings:
        cross = {x["port"]: x for x in load(a.crossings)["crossings"]}
        margins, missing = [], []
        for port, con in side["count_aligned"]["ports"].items():
            v = cross.get(port)
            if v is None:
                missing.append(port)
                continue
            lat = con["sched_lat"] - 1 - int(con.get("freg", 0))
            lo = lat * tr.T_PS + v["d_ps"] - v["p_dn_ps"] - v.get("wander_ps", 0) - 0.5 * tr.T_PS
            hi = (con["depth"] - 0.5) * tr.T_PS - (lat * tr.T_PS + v["d_ps"] + v["p_up_ps"] + v.get("wander_ps", 0))
            margins.append(min(lo, hi))
        out["ring_windows"] = dict(crossings=len(margins), outside=sum(m < 0 for m in margins),
                                   min_margin_ps=round(min(margins), 3) if margins else None, no_crossing_row=missing[:20])
    return out


def replace_ops(old, new, path=""):
    """replace-only ops (the form row_gate.apply_ops takes): recurse while the containers have the same shape."""
    if old == new:
        return []
    if isinstance(old, dict) and isinstance(new, dict) and old.keys() == new.keys() and (path == "" or len(old) > 0):
        return [o for k in old for o in replace_ops(old[k], new[k], f"{path}/{k.replace('~', '~0').replace('/', '~1')}")]
    if isinstance(old, list) and isinstance(new, list) and len(old) == len(new) and path:
        return [o for i, (x, y) in enumerate(zip(old, new)) for o in replace_ops(x, y, f"{path}/{i}")]
    if not path:
        raise SystemExit("top-level keys differ; no replace-only op form")
    return [dict(op="replace", path=path, old=old, value=new)]


def write_ops(a, row):
    result = {}
    for kind, base, new in (("plan", a.plan, row / "plan.json"), ("sidecar", a.sidecar, row / "sidecar.json")):
        old, want = load(base), load(new)
        try:
            ops = replace_ops(old, want)
        except SystemExit as e:
            result[kind] = dict(error=str(e))
            continue
        got = load(base)
        applied, conflicts = row_gate.apply_ops(got, ops)
        f = a.out / f"ops_{kind}.json"
        f.write_text(json.dumps(dict(row="head-start-provider", base_sha256=sha(base), ops=ops)) + "\n")
        result[kind] = dict(file=f.name, ops=len(ops), applied=applied, conflicts=conflicts[:5], json_equal=got == want)
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", required=True, help="clean die plan (no START provider)")
    ap.add_argument("--sidecar", required=True)
    ap.add_argument("--repo-root", required=True, help="OT_REPO_ROOT of the plan (source snapshot)")
    ap.add_argument("--stages", required=True, help="START tree shape / output map manifest (ot_start_stages/1)")
    ap.add_argument("--arr", action="append", required=True, metavar="CORNER=tap_arrivals.json")
    ap.add_argument("--stage-arr", action="append", metavar="CORNER=arr.txt")
    ap.add_argument("--crossings")
    ap.add_argument("--bays-dir", help="directory of <type>.json.gz flop-bay maps (resolve and reseat)")
    ap.add_argument("--reseat-bay", action="append", metavar="TYPE=map.json.gz", help="extra map used by reseat only")
    ap.add_argument("--share-start", action="append", metavar="KEEP,FOLLOW", help="one origin for two abutted START inputs")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--expect", action="append", metavar="FILE=SHA256", help="compare a final/ file")
    a = ap.parse_args()
    os.environ["OT_REPO_ROOT"] = a.repo_root
    a.out.mkdir(parents=True, exist_ok=False)
    maps = {p.name[:-len(".json.gz")]: str(p) for p in sorted(Path(a.bays_dir).glob("*.json.gz"))
            if not p.name.endswith(".bm.json.gz")} if a.bays_dir else {}
    d_resolve, rc = resolve(a, maps)
    d_share, shared = share(a, d_resolve)
    all_maps = dict(maps)
    for t, f in pairs(a.reseat_bay).items():
        if t in all_maps:
            raise SystemExit(f"--reseat-bay {t}: already in --bays-dir")
        all_maps[t] = f
    row, moved, held, check = reseat(a, d_share, all_maps)
    doc = load(row / "start_stages.json")
    audit = bay_audit(a, row, all_maps)
    types = load(a.plan)["partition_types"]
    parts = load(row / "plan.json")["partition_types"]
    tm = timing(a, row)
    ops = write_ops(a, row)
    files = {f.name: sha(f) for f in sorted(row.iterdir())}
    expect = {k: dict(want=v, got=files.get(k), match=files.get(k) == v) for k, v in pairs(a.expect).items()}
    report = dict(
        schema="ot_start_pass/1", plan_in=sha(a.plan), sidecar_in=sha(a.sidecar), resolve_rc=rc,
        inputs=dict(stages=sha(a.stages), arr={k: sha(v) for k, v in pairs(a.arr).items()},
                    bays={t: sha(f) for t, f in sorted(all_maps.items())}),
        counts=doc["counts"], shared=shared, max_start_hop_um=check["max_hop_um"],
        max_clock_access_um=check.get("max_clock_access_um"), provider_errors=len(check["errors"]),
        reset_relay_flops=sum(len(s.get("reset_relays", [])) for s in doc["stages"]),
        origins=len(doc["die_outputs"]), moved_clusters=len(moved), held=held, bay_audit=audit, timing_on_given_arrivals=tm,
        partition_types_changed=sorted(t for t in set(types) | set(parts) if types.get(t) != parts.get(t)),
        ops=ops, files=files, expect=expect)
    (a.out / "report.json").write_text(json.dumps(report, indent=1) + "\n")
    print(json.dumps({k: report[k] for k in ("counts", "max_start_hop_um", "provider_errors", "origins", "moved_clusters", "ops")}))
    print("HELD", json.dumps({k: (v["n_flops"], v["reasons"]) for k, v in held.items()}))
    print("SEATS", json.dumps(audit["seats"]))
    for c, v in tm["by_corner"].items():
        print("TIMING", c, "parts", v["parts"], "origin_errors", v["origin_errors"], "shift", v["origin_shift_vs_bound_hist"])
    print("WINDOWS", json.dumps(tm.get("ring_windows")))
    print("EXPECT", json.dumps({k: v["match"] for k, v in expect.items()}))
    return 1 if expect and not all(v["match"] for v in expect.values()) else 0


if __name__ == "__main__":
    raise SystemExit(main())
