#!/usr/bin/env python3
"""KV-HGRR2 12-03: opt-in plan row, the combined hg tile leaf fixes (TT post-place -150..-310 ps: strap tree, early compares, real
stages on the long macro paths) on top of the er-owner PREHIT row.

Usage (row_gate script row, stacked on K3 or later):
  rows_kv_hgrr2.py PLAN_IN PLAN_OUT REPORT ASBUILT [--leaves DIR] [--b [B_PARTS]]
  --leaves DIR  the committed leaves/ directory (default: beside this tool in its checkout).  Pass its ABSOLUTE path in a row_gate row
                that runs from a copy or a runtime: the gate's cached action only exposes paths named in the row (gate g1 12-03).
  --row "script:.../rows_kv_hgrr2.py::{in} {out} {report} <the gate's --asbuilt path, tree-relative> [--b [parts]]"
  without kf (scoped 11-type gate):  ... <asbuilt> --b bins,krsp,rls,si,soft,efault,leaf
  with kf (+1 on 28 sticky fault lanes: whole-die gate, --types all):  ... <asbuilt> --b bins,krsp,kf,rls,si,soft,efault,leaf
Stage 1  the PREHIT row itself (rows_kv_hgrr.main: owner leaves rewritten, re-receipted, as-built repointed).
Stage 2  the three leaves (ep, er owner, er owner head) of the gate tree are replaced by the committed merged sources
         physical/die_plan/qwen_kvsys/hgrr2_1203/leaves/ (PREHIT + parts A1 A2 A3 + checker G, made by build_leaves.py), only when
         the tree text equals the exact text those sources were built from (leaves/MANIFEST.json), whatever the base plan is.
         Every leaf module with a receipt in the as-built's CURRENT split-lane reference is re-receipted (stock
         split_lane_reference_export.rereceipt, --interface-modules: same ports and parameters; the strict bind still checks source
         rules and graph) into a new <reference>_HGRR2.json and the fork's as-built is pointed at it.
Stage 3  optional (--b): the part B plan row rows_kv_hgrr2_plan.py beside this file (bound-wrapper seats / stations, and part `leaf`:
         the seats of the merged leaf's new flops) on stage 2's plan; default parts = all but kf.
Main's leaf files stay byte-identical; without this row every kit is byte-identical.  Functional cycles: 0 on the token path; score
writes one edge later and the adder-error report on xo[0] one edge later (part A3); no lane price.
Proofs: physical/die_plan/qwen_kvsys/hgrr2_1203/.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rows_kv_hgrr as R  # noqa: E402

SRC = HERE.parents[1] / "physical/die_plan/qwen_kvsys/hgrr2_1203/leaves"
EP = "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv"
LEAVES = (EP,) + R.LEAVES
SUFFIX = "_HGRR2"
B_ROW = HERE / "rows_kv_hgrr2_plan.py"
B_PARTS = "bins,krsp,rls,si,soft,efault,leaf"


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def sources(src=None):
    """-> (manifest, {rel: merged text}), both checked against the manifest"""
    src = Path(src) if src else SRC
    man = json.loads((src / "MANIFEST.json").read_text())
    if set(man["leaves"]) != set(LEAVES):
        raise ValueError(f"KV-HGRR2: manifest lists {sorted(man['leaves'])}")
    new = {rel: (src / Path(rel).name).read_text() for rel in LEAVES}
    for rel, s in new.items():
        if sha(s) != man["leaves"][rel]["post"]:
            raise ValueError(f"KV-HGRR2: committed source {Path(rel).name} does not match its manifest")
    return man, new


def preimage_check(man, current):
    for rel, s in current.items():
        if sha(s) != man["leaves"][rel]["pre"]:
            raise ValueError(f"KV-HGRR2: {rel}: tree text {sha(s)[:12]} is not the text the merged source was built from "
                             f"({man['leaves'][rel]['pre'][:12]}): rebuild (build_leaves.py) and re-prove on this base")


def rereceipt(refrel, old, new):
    """re-receipt every changed leaf module the reference REFREL carries -> (new rel name, {file: text}, summary)"""
    sys.path.insert(0, os.environ.get("OT_DIE_PLAN_TOOLS") or str(Path("tools/die_plan").resolve()))
    import split_lane_reference_export as E
    import bind_elab as BE
    if not isinstance(refrel, str) or Path(refrel).is_absolute():
        raise ValueError(f"KV-HGRR2: as-built split_lane_reference is not a tree-relative file: {refrel!r}")
    newrel = str(Path(refrel).with_name(Path(refrel).stem + SUFFIX + ".json"))
    receipts = {e["module"]: e["file"] for e in json.loads(Path(refrel).read_text()).get("rtl_sources", [])
                if e.get("kind") == "module" and e.get("file") in LEAVES}
    with tempfile.TemporaryDirectory(prefix="kvhgrr2_rr_") as td:
        for tree, texts in (("old", old), ("new", new)):
            for rel in LEAVES:
                p = Path(td) / tree / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(texts[rel])
        mods = sorted(m for m, rel in receipts.items()
                      if BE.module_body(Path(td) / "old" / rel, m) != BE.module_body(Path(td) / "new" / rel, m))
        missing = {rel for rel in LEAVES if old[rel] != new[rel]} - {receipts[m] for m in mods}
        if not mods:
            raise ValueError("KV-HGRR2: the reference carries no receipt of a changed leaf module")
        out = Path(td) / Path(newrel).name
        summary = E.rereceipt(refrel, Path(td) / "old", Path(td) / "new", out, modules=mods, interface_modules=mods,
                              yosys=os.environ.get("OT_YOSYS") or os.environ.get("OT_BIND_YOSYS"))
        rec = json.loads(Path(str(out) + ".rereceipt.json").read_text())
        rec["from_reference"] = refrel
        rec["behaviour_proof"] = "physical/die_plan/qwen_kvsys/hgrr2_1203/"
        summary["leaves_without_receipt"] = sorted(missing)
        return newrel, {newrel: out.read_text(), newrel + ".rereceipt.json": json.dumps(rec, indent=1) + "\n"}, summary


def stage2(asbuilt, leaves=None):
    man, new = sources(leaves)
    old = {rel: Path(rel).read_text() for rel in LEAVES}
    preimage_check(man, old)
    ab = json.loads(Path(asbuilt).read_text())
    refrel = ab.get("split_lane_reference")
    newrel, files, summary = rereceipt(refrel, old, new)
    for rel, text in {**new, **files}.items():
        R._replace(Path(rel), text)
    ab["split_lane_reference"] = newrel
    R._replace(Path(asbuilt), json.dumps(ab, indent=1) + "\n")
    return {"leaves": {rel: man["leaves"][rel]["post"] for rel in LEAVES},
            "split_lane_reference": {"from": refrel, "to": newrel, **summary}}


def main(argv):
    b, leaves = None, None
    if "--b" in argv:
        i = argv.index("--b")
        b, argv = argv[i + 1:], argv[:i]
        if len(b) > 1:
            raise SystemExit("KV-HGRR2: --b [B_PARTS]")
        b = b[0] if b else B_PARTS
    if "--leaves" in argv:
        i = argv.index("--leaves")
        if i + 1 >= len(argv):
            raise SystemExit("KV-HGRR2: --leaves DIR")
        leaves, argv = argv[i + 1], argv[:i] + argv[i + 2:]
    if len(argv) != 4:
        print(__doc__, file=sys.stderr)
        return 2
    src, dst, report, asbuilt = argv
    if b and not B_ROW.is_file():
        raise SystemExit(f"KV-HGRR2: no part B row at {B_ROW}")
    sources(leaves)                                               # refuse a broken source set before anything is written
    rep = {"row": "KV-HGRR2", "latency_delta_lane_cycles": 0, "asbuilt": asbuilt}
    rc = R.main([src, dst, report, asbuilt])
    if rc:
        return rc
    rep["stage1_prehit"] = json.loads(Path(report).read_text())
    rep["stage2_leaves"] = stage2(asbuilt, leaves)
    if b:
        brep = str(report) + ".partB.json"
        stage = str(dst) + ".stage2.json"
        os.replace(dst, stage)
        subprocess.run([sys.executable, "-I", "-B", str(B_ROW), stage, dst, brep, asbuilt, b], check=True)
        rep["stage3_part_b"] = json.loads(Path(brep).read_text())
    Path(report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps({"row": rep["row"], "split_lane_reference": rep["stage2_leaves"]["split_lane_reference"]["to"], "part_b": b or None}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
