#!/usr/bin/env python3
"""kv_arm_fix.py PLAN_IN PLAN_OUT SIDECAR_IN SIDECAR_OUT REPORT [--base BASE_PLAN]   (KV-REFLOW 12-11; cwd = the launch / view tree, tools/die_plan on its path)

Sidecar-side steps a grown-die KV arm needs after die_frame_stretch + reflow_kv (arm G chain, SIDECAR_STALE + START-SETTLE):
 1. SPLIT ROWS.  die_frame_stretch --split-multi makes copies of a shared type (kv3_hroot__i1) whose instances need other cuts; the landing
    sidecar was composed for the unsplit plan, so every per-type row lacks the copy (bind: SIDECAR_STALE ... collector.types lacks 1 of 94).
    A split copy has exact uniform hardware with its base (type_split / clock_landing_plan: same reset form, same ports), so every sidecar dict
    that holds a row under the base type name gets the same row (deep copy) under the copy name.  Rows already present are kept.
 2. START CONSTANTS.  rows_start_settle.derive(plan, sidecar): collector.boot_budget.raw_reset_release_max_cycles, ready bound and
    count_aligned.root_settle_cycles from reset_tree.wf_plan of THIS plan (the grown die has longer reset paths: 447 -> 472, 796 -> 821);
    the plan's clock.landing_network.count_aligned_bind.root_settle_cycles follows.
 3. check: plan_gate_pre.check_startsettle on the result (the PRE class) is reported.
Nothing is hand-set."""
import copy, json, os, re, sys
from pathlib import Path

SPLIT = re.compile(r"^(.*)__i\d+$")


def clone_rows(o, base, new, path, rep):
    """every dict in the sidecar that holds a row under `base` and none under `new` gets a deep copy under `new`; returns the count"""
    n = 0
    if isinstance(o, dict):
        if base in o and new not in o:
            o[new] = copy.deepcopy(o[base]); n += 1
            rep.setdefault("split_rows", {}).setdefault(new, []).append(path)
        for k, v in list(o.items()):
            if k != new:
                n += clone_rows(v, base, new, path + "." + str(k), rep)
    elif isinstance(o, list):
        for v in o:
            n += clone_rows(v, base, new, path + "[]", rep)
    return n


def add_split_rows(raw, side):
    """rows of every split copy used by the plan (type__iN) copied from its base type; -> report dict; SystemExit when the base row is missing"""
    rep = {"split_rows": {}}
    types = set(raw["partition_types"]); used = {p["type"] for p in raw["partitions"]}
    for tn in sorted(used):
        m = SPLIT.match(tn)
        if not m or m.group(1) not in types:
            continue
        have = (side.get("collector") or {}).get("types") or {}
        if tn in have:
            continue
        if m.group(1) not in have:
            raise SystemExit("sidecar has no row for the base type %s of split copy %s" % (m.group(1), tn))
        clone_rows(side, m.group(1), tn, "", rep)
    return rep


def union(rects):
    return [min(r[0] for r in rects), min(r[1] for r in rects), max(r[2] for r in rects), max(r[3] for r in rects)]


def move_regions(side, old_rects, new_rects, tol=1.0):
    """sidecar.regions[].box_um is a DIE-frame rect: clock_landings assigns every partition to the one region whose box holds its centre
    (`expected one whole-partition region`).  A region whose box equals the union of the OLD rects of its parts (tol um) takes the union of
    their NEW rects (the grown die moved / grew the partitions); any other region is kept and listed.  -> {moved, kept}"""
    rep = {"moved": 0, "kept": []}
    for r in side.get("regions") or []:
        parts = r.get("parts") or []
        if not parts or any(p not in old_rects or p not in new_rects for p in parts):
            rep["kept"].append(r.get("tag")); continue
        ob = union([old_rects[p] for p in parts]); nb = union([new_rects[p] for p in parts])
        if all(abs(a - b) <= tol for a, b in zip(ob, r["box_um"])):
            if nb != r["box_um"]:
                r["box_um"] = [round(v, 6) for v in nb]; rep["moved"] += 1
        else:
            rep["kept"].append(r.get("tag"))
    return rep


def holes(side, rects):
    """partitions whose centre is not in exactly one region box (the bind check), for partitions without a declared part_region"""
    declared = (side.get("part_region") or {}) if isinstance(side.get("part_region"), dict) else None
    out = []
    for pn, r in rects.items():
        if declared is not None and pn in declared:
            continue
        x, y = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
        n = [g["tag"] for g in side.get("regions") or [] if g["box_um"][0] <= x < g["box_um"][2] and g["box_um"][1] <= y < g["box_um"][3]]
        if len(n) != 1:
            out.append((pn, len(n)))
    return out


def main(argv=None):
    a = argv or sys.argv[1:]
    plan_in, plan_out, sc_in, sc_out, report = a[:5]
    sys.path.insert(0, str(Path.cwd() / "tools" / "die_plan"))
    os.environ["OT_PLAN_ROOT"] = os.pathsep.join(x for x in (str(Path(plan_in).resolve().parent), os.environ.get("OT_PLAN_ROOT", "")) if x)
    raw = json.loads(Path(plan_in).read_text())
    side = json.loads(Path(sc_in).read_text())
    used = {p["type"] for p in raw["partitions"]}
    rep = add_split_rows(raw, side)
    base = a[a.index("--base") + 1] if "--base" in a else None
    import schema as S
    P1 = S.Plan(raw, Path(plan_in))
    new_rects = {pn: tuple(P1.rect(pn)) for pn in P1.parts}
    if base:
        P0 = S.Plan(json.loads(Path(base).read_text()), Path(base))
        old_rects = {pn: tuple(P0.rect(pn)) for pn in P0.parts}
        rep["regions"] = move_regions(side, old_rects, new_rects)
    rep["region_holes"] = holes(side, new_rects)
    import rows_start_settle as RS
    new, r2 = RS.derive(raw, plan_in, side)
    rep.update(r2)
    rep["plan_updated"] = RS.apply_plan(raw, r2["new"]["settle"])
    Path(sc_out).write_text(json.dumps(new, separators=(",", ":")) + "\n")
    Path(plan_out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(report).write_text(json.dumps(rep, indent=1) + "\n")
    miss = [tn for tn in used if tn not in new["collector"]["types"]]
    print("kv_arm_fix: split rows", {k: len(v) for k, v in rep["split_rows"].items()}, "| START", rep["old"], "->", rep["new"], "| types still missing in collector.types:", miss)
    print("regions:", rep.get("regions", {}).get("moved"), "moved,", len(rep.get("regions", {}).get("kept", [])), "kept; partitions without exactly one region:", rep["region_holes"][:6])
    return 1 if (miss or rep["region_holes"]) else 0


if __name__ == "__main__":
    sys.exit(main())
