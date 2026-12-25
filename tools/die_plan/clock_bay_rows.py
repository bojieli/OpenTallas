#!/usr/bin/env python3
"""clock_bay_rows.py -- one command: die clock reservation rows for the UNBUILT types of a die (DIE-INTEG CLKBAY).

  clock_bay_rows.py --die KV --plan PLAN.json --tree KIT/clock/tree.json --ctree-tcl KIT/clock/ctree.tcl \\
                    --type-status TYPE-STATUS.tsv --out NEWDIR [--lane NAME]

  1. eligible types = the die's TYPE-STATUS rows that are not signed on any plan and whose furthest stage is before
     placement is finished (none / synth / floorplan); every other type goes to the bay-map path after it finishes;
  2. FREEZE: the tree is legalised onto row / polarity / site-legal positions (clock_bay_legal, --row-sites, reach kept)
     -> tree_rowlegal.json + ctree_rowlegal.tcl.  The rows below are valid for THIS tree only;
  3. clksite_reserve on that tree: clock.reserved_sites_um, placement blockage over the merged rect, M1-M2 obstruction over
     it, M3-M8 obstructions over the cell windows (split form), planned register points protected;
  4. coverage check (every clock cell window of an eligible type lies in its rows), area cost, plan_ops.v1 ops, and the G0
     check (check.py) on the plan and on a patched COPY (report only: nothing is applied).
Types in --status-place-running of TYPE-STATUS (a placement job is running) are listed in a second ops file.
"""
import argparse
import copy
import csv
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
EARLY = ("none", "synth", "floorplan")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def type_status(path, die):
    """{type: row} of one die's not-signed types"""
    lines = [l for l in Path(path).read_text().splitlines() if l and not l.startswith("#")]
    return {r["type"]: r for r in csv.DictReader(lines, delimiter="\t", quoting=csv.QUOTE_NONE)
            if r["die"] == die and r["kind"] == "type"}


def eligibility(plan_types, status):
    """-> ({type: 'idle' | 'placing'}, {type: why skipped})"""
    ok, skip = {}, {}
    for t in plan_types:
        r = status.get(t)
        if r is None:
            skip[t] = "signed (not in the not-signed list): bay-map path"
        elif r["signed_any_plan"] != "no":
            skip[t] = f"has a signed view ({r['signed_any_plan']}): bay-map path"
        elif r["stage"] not in EARLY:
            skip[t] = f"kit past placement (furthest stage {r['stage']}): bay-map path after it finishes"
        else:
            ok[t] = "placing" if r.get("cause_class") == "RUNNING" else "idle"
    return ok, skip


def to_ops(raw_plan, rows, row_name):
    """rows {type: {'clock.reserved_sites_um': [...]}} -> plan_ops.v1 against the raw plan JSON.  row_gate applies replace
    ops only: a type without the key gets its whole clock object replaced."""
    key = "partition_types" if "partition_types" in raw_plan else "types"
    ops = []
    for tn, v in sorted(rows.items()):
        new = v["clock.reserved_sites_um"]
        ck = raw_plan[key][tn]["clock"]
        if "reserved_sites_um" in ck:
            ops.append(dict(op="replace", path=f"/{key}/{tn}/clock/reserved_sites_um", old=ck["reserved_sites_um"], value=new))
        else:
            ops.append(dict(op="replace", path=f"/{key}/{tn}/clock", old=ck, value=dict(ck, reserved_sites_um=new)))
    return dict(schema="plan_ops.v1", row=row_name, class_id="C-DIECLOCK-BAY", ops=ops)


def apply_ops(raw_plan, ops):
    d = copy.deepcopy(raw_plan)
    for op in ops["ops"]:
        parts = op["path"].strip("/").split("/")
        node = d
        for p in parts[:-1]:
            node = node[p]
        if op["op"] == "replace" and node[parts[-1]] != op["old"]:
            raise ValueError(f"{op['path']}: plan does not hold the row's old value")
        node[parts[-1]] = op["value"]
    return d


def mirror_plan(plan, patched, root):
    """a symlink mirror of the plan's repository tree in which only the plan file is the patched copy (the die tree is never
    written; plan-relative and repository-relative sidecars resolve as in the tree) -> the mirrored plan path"""
    plan = plan.resolve()
    repo = next((p for p in plan.parents if p.name == "physical"), plan.parent).parent
    src, dst = repo, root
    for part in plan.relative_to(repo).parts:
        dst.mkdir()
        for item in src.iterdir():
            if item.name != part:
                (dst / item.name).symlink_to(item)
        src, dst = src / part, dst / part
    shutil.copy2(patched, dst)
    return dst


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--die", required=True, help="TYPE-STATUS die name (S81, HEAD, QC, KV)")
    ap.add_argument("--plan", required=True)
    ap.add_argument("--tree", required=True)
    ap.add_argument("--ctree-tcl")
    ap.add_argument("--type-status", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--reach-um", type=float, default=405.0)
    ap.add_argument("--lane", default="CLKBAY")
    ap.add_argument("--skip-g0", action="store_true")
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True)                      # never into an existing directory
    import clock_bay_legal as L
    import clksite_reserve as R
    import abstract_cutout as AC
    import die_trial as D
    import schema as S
    raw = json.loads(Path(a.plan).read_text())
    P = S.Plan(S.load(a.plan), Path(a.plan))
    ok, skip = eligibility(sorted(P.types), type_status(a.type_status, a.die))
    (out / "eligibility.json").write_text(json.dumps(dict(eligible=ok, skipped=skip), indent=1) + "\n")
    summary = dict(die=a.die, plan=a.plan, plan_sha256=sha(a.plan), tree=a.tree, tree_sha256=sha(a.tree),
                   type_status_sha256=sha(a.type_status), types=len(P.types), eligible=len(ok),
                   idle=sum(v == "idle" for v in ok.values()), placing=sum(v == "placing" for v in ok.values()))
    if not ok:
        summary["verdict"] = "NO-ROWS (no unbuilt type)"
        (out / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
        print(json.dumps(summary))
        return 0
    legal, bay_ok = L.body_rules(D.SiteMap(P))
    tree = json.loads(Path(a.tree).read_text())
    tree, rep = L.snap_tree(P, tree, None, True, a.reach_um, legal=legal, bay_ok=bay_ok)
    tf = out / "tree_rowlegal.json"
    tf.write_text(json.dumps(tree) + "\n")
    if a.ctree_tcl:
        (out / "ctree_rowlegal.tcl").write_text(L.retcl(Path(a.ctree_tcl).read_text(), tree["sites"]))
    summary.update(frozen_tree_sha256=sha(tf), legalise={k: v for k, v in rep.items() if k != "maps"})
    sites = AC.tree_sites(tf)
    win, _ = D.island_windows(P, sites, snap=0.0, margin=0.25, native_origins=True)
    body, _ = D.island_windows(P, sites, snap=0.0, margin=0.0, native_origins=True)
    done = {}
    for group in ("idle", "placing"):
        names = [t for t, g in ok.items() if g == group and t in win]
        if not names:
            continue
        rows, per = R.plan_rows(P, {t: win[t] for t in names}, layers="M1-M2", stack_layers="M3-M8", protect_points=True,
                                lane=a.lane)
        ops = to_ops(raw, rows["rows"], f"CLKBAY-RSV-{a.die}-{group}")
        (out / f"ops_{group}.json").write_text(json.dumps(ops, indent=1) + "\n")
        patched = apply_ops(raw, ops)
        unc = R.uncovered_types({t: patched.get("partition_types", patched.get("types"))[t] for t in names},
                                {t: body[t] for t in names})
        area = sum(v["area_out_um2"] for v in per.values())
        frac = {t: per[t]["area_out_um2"] / (P.types[t]["outline_um"][0] * P.types[t]["outline_um"][1]) for t in per}
        summary[group] = dict(types=len(rows["rows"]), rects=sum(v["rects_out"] for v in per.values()),
                              walls=sum(v["walls"] for v in per.values()), area_um2=round(area, 1),
                              area_frac_max=round(max(frac.values()), 5), uncovered_types=unc,
                              cell_windows=sum(len(body[t]) for t in names),
                              windows_requested=sum(len(win[t]) for t in names),
                              windows_in_rows=sum(per[t]["rects_in"] for t in per))
        (out / f"report_{group}.json").write_text(json.dumps(per, indent=1) + "\n")
        done[group] = ops
    summary["eligible_without_cells"] = sorted(t for t in ok if t not in win)
    if not a.skip_g0 and done:
        both = dict(schema="plan_ops.v1", ops=[o for g in done.values() for o in g["ops"]])
        # a sibling copy keeps the plan-relative sidecars; removed afterwards
        copy_path = out / "plan_patched.json"
        copy_path.write_text(json.dumps(apply_ops(raw, both)))
        g0 = {}
        patched = mirror_plan(Path(a.plan), copy_path, out / "mirror")
        for label, plan, extra in (("base", Path(a.plan), []), ("patched", patched, ["--repo-root", str(out / "mirror")])):
            r = subprocess.run([sys.executable, str(HERE / "check.py"), str(plan), "--quiet", "--out", str(out / f"g0_{label}"),
                                *extra], capture_output=True, text=True, timeout=1800)
            verdict = [l for l in r.stdout.splitlines() if l.startswith("G0 ")]
            g0[label] = dict(rc=r.returncode, line=verdict[-1] if verdict else None)
            (out / f"g0_{label}.log").write_text(r.stdout + r.stderr)
        summary["g0"] = g0
    summary["verdict"] = "ROWS"
    (out / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    sys.exit(main())
