#!/usr/bin/env python3
"""KV-HGRR 12-03: opt-in plan row, hg er-owner hit pre-registration (owner_q -> response_data -143..-290 ps TT post-place).

Usage (row_gate script row, stacked after the KV-HGRELAY row):  rows_kv_hgrr.py PLAN_IN PLAN_OUT REPORT ASBUILT
  --row "script:.../rows_kv_hgrr.py::{in} {out} {report} <the gate's --asbuilt path, tree-relative>"
The owner stage compared dv[5]/da[5] against owner_q and drove 256 response muxes in the same cycle; the compare sits ~0.9 mm
from the response_data bank.  The row rewrites the two owner leaves in the gate tree (literal, count-guarded; main files stay
byte-identical): hit_q[k] <= dv[4][k] && da[4][k] bank == owner_q registers the same compare one edge early, so
hit_q == dv[5]&&da[5]==owner_q in every cycle (owner_id is the static die strap).  0 cycles, no lane price, +4 flops per owner.
Proof: physical/die_plan/qwen_kvsys/hgrr_1203/eq (temporal induction per strap value; the one-stage-early mutant is refuted).
The plan JSON is passed through unchanged.
Split-lane reference: both leaves carry a module receipt in the as-built's split_lane_reference, so the row re-receipts them
with the stock split_lane_reference_export.rereceipt (--interface-modules: deliberate change, identical ports / parameters;
lanes, cells and payload copied untouched, the strict bind still checks source rules and source graph) into a NEW file beside
the old one and points the private fork's as-built at it.  It starts from whatever reference the as-built names, so it chains
after earlier re-receipting rows.  Everything is prepared first: a refusal leaves the tree unchanged.
"""
import json
import os
import re
import stat
import sys
import tempfile
from pathlib import Path

LEAVES = ("rtl/qwen_sys/split_20261014/qkd_astk_er_owner_st.sv",
          "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_er_owner_st_head.sv")
MARK = "KV-HGRR PREHIT"


def _sub(src, old, new, name):
    if src.count(old) != 1:
        raise ValueError(f"KV-HGRR: {name}: expected exactly one {old!r}, found {src.count(old)}")
    return src.replace(old, new)


def transform(src, name="owner leaf", stage=4):
    """stage = the delay-line stage compared early (4 is exact; the proof's mutant uses 3)"""
    if MARK in src:
        raise ValueError(f"KV-HGRR: {name} already carries {MARK}")
    src = _sub(src, "reg [2:0] owner_q;", "reg [2:0] owner_q;\n reg [N-1:0] hit_q;   // " + MARK + ": == dv[5] && da[5] bank == owner_q", name)
    src = _sub(src, "if(dv[5][k] && da[5][11*k+3+:3]==owner_q) begin\n    response_addr", "if(hit_q[k]) begin\n    response_addr", name)
    src = _sub(src, "for(integer k=0;k<6;k=k+1) dv[k]<=0;\n", "for(integer k=0;k<6;k=k+1) dv[k]<=0;\n   hit_q<=0;\n", name)
    src = _sub(src, "next_v<=dv[0]; pv_q<=prev_v;",
               f"next_v<=dv[0]; pv_q<=prev_v;\n   for(integer k=0;k<N;k=k+1) hit_q[k]<=dv[{stage}][k] && da[{stage}][11*k+3+:3]==owner_q;", name)
    src = _sub(src, "response_v[k]<=pv_q[k] || (dv[5][k] && da[5][11*k+3+:3]==((`KVD_ERMUT==2)?(owner_q^3'd1):owner_q));",
               "response_v[k]<=pv_q[k] || ((`KVD_ERMUT==2) ? (dv[5][k] && da[5][11*k+3+:3]==(owner_q^3'd1)) : hit_q[k]);", name)
    src = _sub(src, "if(pv_q[k] && dv[5][k] && da[5][11*k+3+:3]==owner_q) fault<=1;", "if(pv_q[k] && hit_q[k]) fault<=1;", name)
    return src


def _replace(path, text):
    """new inode in a copy-on-write tree: never write through a link into the source tree; the sealed directory is read-only"""
    path.parent.chmod(path.parent.stat().st_mode | stat.S_IWUSR)
    tmp = path.with_name(path.name + ".rowtmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def rereceipt(refrel, old, new):
    """re-receipt both leaf bodies of the reference REFREL (tree-relative) for the texts NEW -> (new rel name, {file: text})"""
    sys.path.insert(0, os.environ.get("OT_DIE_PLAN_TOOLS") or str(Path("tools/die_plan").resolve()))
    import split_lane_reference_export as E
    if not isinstance(refrel, str) or Path(refrel).is_absolute():
        raise ValueError(f"KV-HGRR: as-built split_lane_reference is not a tree-relative file: {refrel!r}")
    newrel = str(Path(refrel).with_name(Path(refrel).stem + "_PREHIT.json"))
    mods = [re.search(r"^module\s+(\w+)", old[rel], re.M).group(1) for rel in LEAVES]
    with tempfile.TemporaryDirectory(prefix="kvhgrr_rr_") as td:
        for tree, texts in (("old", old), ("new", new)):
            for rel in LEAVES:
                p = Path(td) / tree / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(texts[rel])
        out = Path(td) / Path(newrel).name
        summary = E.rereceipt(refrel, Path(td) / "old", Path(td) / "new", out, modules=mods, interface_modules=mods,
                              yosys=os.environ.get("OT_YOSYS") or os.environ.get("OT_BIND_YOSYS"))
        proof = Path(str(out) + ".rereceipt.json")
        rec = json.loads(proof.read_text())
        rec["from_reference"] = refrel
        rec["behaviour_proof"] = "physical/die_plan/qwen_kvsys/hgrr_1203/eq/prehit.py"
        return newrel, {newrel: out.read_text(), newrel + ".rereceipt.json": json.dumps(rec, indent=1) + "\n"}, summary


def main(argv):
    if len(argv) != 4:
        print(__doc__, file=sys.stderr)
        return 2
    src, dst, report, asbuilt = argv
    old = {rel: Path(rel).read_text() for rel in LEAVES}
    new = {rel: transform(old[rel], rel) for rel in LEAVES}           # transform both before writing either
    ab = json.loads(Path(asbuilt).read_text())
    refrel = ab.get("split_lane_reference")
    newrel, files, summary = rereceipt(refrel, old, new)
    plan = json.loads(Path(src).read_text())
    for rel, text in {**new, **files}.items():
        _replace(Path(rel), text)
    ab["split_lane_reference"] = newrel
    _replace(Path(asbuilt), json.dumps(ab, indent=1) + "\n")
    Path(dst).write_text(json.dumps(plan, indent=1) + "\n")
    rep = {"row": "KV-HGRR", "leaves": list(LEAVES), "latency_delta_cycles": 0, "asbuilt": asbuilt,
           "split_lane_reference": {"from": refrel, "to": newrel, **summary}}
    Path(report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
