#!/usr/bin/env python3
"""QC row C-PG-MACRO-UNPOWERED (PG-AUDIT 12-03): re-pin the qfd_tile_nk/nl_a0c abstracts to their PG-TOP views.

The cut views export the core's PG only on M5 and write the core's own M6 straps as OBS on the tile strap phase, so no
parent strap can via a supply pin (every counted parent unpowered).  The PG-TOP view of the SAME signed core ODB
(tools/die_plan/abstract_pg_top.py) makes the core's M6 straps its VDD / VSS pins; the generic parent macro grid then
vias M6 -> M7.  Signal pins, SIZE, lib and every other OBS are unchanged; 0 cycles, 0 netlist change.

  rows_qc_pgtop_views.py PLAN_IN PLAN_OUT REPORT [--views-dir DIR] [--tree ROOT]

Every hard_cores[] entry of a listed module must hold the replaced view path (already the new one counts as applied);
anything else is a conflict (exit 1, nothing written).  View bytes are bound by path + sha256 (VIEWS_PGTOP_1203.json):
the row installs them under ROOT (default: the tree that holds PLAN_IN, else PLAN_OUT) from --views-dir or the listed source dirs,
never overwriting a different file."""
import argparse
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
VIEWS = HERE.parents[1] / "physical/die_plan/qwen_compute/qcviews_1203_pgtop/VIEWS_PGTOP_1203.json"


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def repin(plan, modules):
    """(changed, applied, types) after re-pinning in place; ValueError lists every conflicting instance."""
    changed = applied = 0
    types, bad = set(), []
    for tn, t in plan["partition_types"].items():
        for c in t.get("hard_cores", []):
            m = modules.get(c.get("module"))
            if m is None:
                continue
            types.add(tn)
            if c.get("lef") == m["path"]:
                applied += 1
            elif c.get("lef") == m["replaces"]["path"]:
                c["lef"] = m["path"]
                changed += 1
            else:
                bad.append(f"{tn}/{c.get('inst')}: lef {c.get('lef')}")
    if bad:
        raise ValueError(f"{len(bad)} instance(s) hold neither the replaced nor the new view: " + "; ".join(bad[:4]))
    if not changed + applied:
        raise ValueError("the plan places none of " + ", ".join(modules))
    return changed, applied, sorted(types)


def install(modules, root, sources):
    """copy each view under root at its plan path, sha256 checked; ValueError when no source holds the exact bytes."""
    done = {}
    for name, m in modules.items():
        dst = Path(root) / m["path"]
        if dst.exists():
            if sha256(dst) != m["sha256"]:
                raise ValueError(f"{dst} exists with other bytes; not overwritten")
            done[name] = str(dst)
            continue
        cand = [Path(d) / name / f"{name}.lef" for d in sources]
        src = next((p for p in cand if p.is_file() and sha256(p) == m["sha256"]), None)
        if src is None:
            raise ValueError(f"{name}: no source with sha256 {m['sha256'][:12]} among {[str(p) for p in cand]}")
        dst.parent.mkdir(parents=True, exist_ok=True)
        tmp = dst.with_name(dst.name + ".tmp")
        shutil.copyfile(src, tmp)
        os.replace(tmp, dst)
        done[name] = str(dst)
    return done


def tree_root(*paths):
    """the tree holding the first of `paths` that lies in one (row_gate hands the input plan inside the forked tree and
    an output plan in its work dir)."""
    for path in paths:
        for p in Path(path).resolve().parents:
            if (p / "physical/die_plan/qwen_compute").is_dir():
                return p
    raise ValueError(f"{paths}: no path inside a tree holding physical/die_plan/qwen_compute (give --tree)")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("plan_in")
    ap.add_argument("plan_out")
    ap.add_argument("report")
    ap.add_argument("--views", default=str(VIEWS))
    ap.add_argument("--views-dir")
    ap.add_argument("--tree")
    a = ap.parse_args(argv)
    spec = json.loads(Path(a.views).read_text())
    modules = spec["modules"]
    plan = json.loads(Path(a.plan_in).read_text())
    try:
        changed, applied, types = repin(plan, modules)
        root = Path(a.tree) if a.tree else tree_root(a.plan_in, a.plan_out)
        sources = ([a.views_dir] if a.views_dir else []) + spec["source_dirs"]
        files = install(modules, root, sources)
    except ValueError as ex:
        print(f"rows_qc_pgtop_views: REFUSED: {ex}", file=sys.stderr)
        return 1
    Path(a.plan_out).write_text(json.dumps(plan, indent=1) + "\n")
    rep = dict(row="C-PG-MACRO-UNPOWERED", changed=changed, already=applied, types=types, installed=files,
               views={n: m["sha256"] for n, m in modules.items()}, cycles=0, flops=0)
    Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print(f"rows_qc_pgtop_views: {changed} instance(s) re-pinned ({applied} already) in {len(types)} types")
    return 0


if __name__ == "__main__":
    sys.exit(main())
