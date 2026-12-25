#!/usr/bin/env python3
"""split_receipts_table.py TREE [--table FILE]: does TREE hold the RTL that a receipted split-lane reference stands for?

The live references (plan_of_record/split_lane_reference_*.json, 14 MB) are not in git, so an RTL edit of one of their modules
was only noticed when a KV bind stopped with SPLIT_LANE_REFERENCE (12-25: ot_qwen_tp8_pv_wide_ctl_tbf.sv, 9af2dc262b).  The
table physical/die_plan/qwen_kvsys/plan_of_record/split_lane_receipts.json holds, per receipted reference, its sha256 and the
body sha256 of every module.  The tree must match ONE of them completely; a mixture of two is no match.

After an RTL edit of a listed module: write a new reference with split_lane_reference_export.py --rereceipt (its proof must
pass), then --add NAME REF.json puts it into the table.  Never edit a hash by hand."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_elab as E  # noqa: E402

TABLE = "physical/die_plan/qwen_kvsys/plan_of_record/split_lane_receipts.json"


def body_sha(tree, file, module):
    p = Path(tree) / file
    body = E.module_body(p, module) if p.is_file() else None
    return hashlib.sha256(body.encode()).hexdigest() if body else None


def check(tree, table):
    """-> (name of the matching reference or None, {name: [modules that differ]})"""
    seen, bad = {}, {}
    for name, ref in table["references"].items():
        bad[name] = []
        for m in ref["modules"]:
            key = (m["file"], m["module"])
            if key not in seen:
                seen[key] = body_sha(tree, *key)
            if seen[key] != m["sha256"]:
                bad[name].append(m["module"])
        if not ref["modules"]:
            bad[name].append("(empty module list)")
    return next((n for n, b in bad.items() if not b), None), bad


def entry(ref_path):
    raw = Path(ref_path).read_bytes()
    ref = json.loads(raw)
    mods = [dict(module=e["module"], file=e["file"], sha256=e["sha256"]) for e in ref["rtl_sources"] if e.get("kind") == "module"]
    rec = Path(str(ref_path) + ".rereceipt.json")
    proof = {m: v["proof"] for m, v in json.loads(rec.read_text())["modules"].items()} if rec.is_file() else {}
    return dict(sha256=hashlib.sha256(raw).hexdigest(), payload_sha256=ref["payload_sha256"], proof=proof,
                modules=sorted(mods, key=lambda m: m["module"]))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tree")
    ap.add_argument("--table")
    ap.add_argument("--add", nargs=2, metavar=("NAME", "REF"))
    a = ap.parse_args(argv)
    path = Path(a.table) if a.table else Path(a.tree) / TABLE
    table = json.loads(path.read_text()) if path.is_file() else dict(references={})
    if a.add:
        table["references"][a.add[0]] = entry(a.add[1])
        path.write_text(json.dumps(table, indent=1) + "\n")
    name, bad = check(a.tree, table)
    for n, b in bad.items():
        print(f"SPLIT_RECEIPTS {n}: " + ("matches" if not b else f"{len(b)} differ: {', '.join(b)}"))
    print(f"SPLIT_RECEIPTS {'PASS ' + name if name else 'FAIL no receipted reference stands for this RTL; run split_lane_reference_export.py --rereceipt'}")
    return 0 if name else 1


if __name__ == "__main__":
    sys.exit(main())
