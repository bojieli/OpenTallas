#!/usr/bin/env python3
"""KV-HGRR2: build the merged leaf texts from the pinned main leaves.
usage: build_leaves.py OUTDIR [--parts A1,A2,A3,G] [--root TREE] [--check]
Stage 1 is the PREHIT row itself (rows_kv_hgrr.transform, owner leaves).  Stage 2 applies the part edit scripts in parts/ in the fixed
order A1 -> A2 -> A3 -> G (each count-guarded; A2 carries the hand merge with A1, A3 anchors on A1 + A2 text; G is the
integrator's assumption checker and needs A1 and A3).  The files committed under
leaves/ are exactly the output of all three parts; --check compares them.  Subsets are the proof vehicles: "merged minus one part".
Main's leaf files stay byte-identical; only the row (tools/die_plan/rows_kv_hgrr2.py) puts the merged text into a private gate tree."""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv"
OWN = "rtl/qwen_sys/split_20261014/qkd_astk_er_owner_st.sv"
OWNH = "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_er_owner_st_head.sv"
STAT = "rtl/qwen_sys/split_20261014/qkd_astk_static_leaves.sv"
LEAVES = (EP, OWN, OWNH)
PARTS = ("A1", "A2", "A3", "G")


def build(parts=PARTS, root=None):
    """-> {tree-relative path: text} of the three leaves with PREHIT + the given parts"""
    root = Path(root) if root else HERE.parents[3]
    sys.path.insert(0, str(root / "tools/die_plan"))
    import rows_kv_hgrr as R
    if set(parts) - set(PARTS) or ("G" in parts and not {"A1", "A3"} <= set(parts)):
        raise ValueError(f"unknown part, or G without A1 and A3: {parts}")
    with tempfile.TemporaryDirectory(prefix="kvhgrr2_build_") as td:
        t = Path(td)
        for rel in LEAVES + (STAT,):
            (t / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / rel, t / rel)
            (t / rel).chmod(0o644)
        for rel in R.LEAVES:
            (t / rel).write_text(R.transform((t / rel).read_text(), rel))
        run = lambda *a: subprocess.run([sys.executable, "-I", "-B", *map(str, a)], check=True)
        if "A1" in parts:
            run(HERE / "parts/a1_apply.py", t / EP, t / STAT)
        if "A2" in parts:
            run(HERE / "parts/a2_edit.py", t)
        if "A3" in parts:
            run(HERE / "parts/a3_apply.py", t / EP)
        if "G" in parts:
            run(HERE / "parts/g_apply.py", t / EP)
        assert (t / STAT).read_bytes() == (root / STAT).read_bytes()
        return {rel: (t / rel).read_text() for rel in LEAVES}


def manifest(texts, root=None):
    """pre = the tree text the row replaces (after the PREHIT stage), post = the merged source"""
    pre = build((), root)
    sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
    return {"parts": ["PREHIT", *PARTS], "leaves": {rel: {"pre": sha(pre[rel]), "post": sha(texts[rel])} for rel in LEAVES}}


def main(argv):
    parts = tuple(x for x in argv[argv.index("--parts") + 1].split(",") if x) if "--parts" in argv else PARTS
    root = argv[argv.index("--root") + 1] if "--root" in argv else None
    texts = build(parts, root)
    if "--check" in argv:
        bad = [rel for rel, s in texts.items() if (HERE / "leaves" / Path(rel).name).read_text() != s]
        if parts == PARTS and json.loads((HERE / "leaves/MANIFEST.json").read_text()) != manifest(texts, root):
            bad.append("MANIFEST.json")
        print("CHECK", "FAIL " + " ".join(bad) if bad else "OK")
        return 1 if bad else 0
    out = Path(argv[0]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    for rel, s in texts.items():
        (out / Path(rel).name).write_text(s)
        print(hashlib.sha256(s.encode()).hexdigest()[:16], Path(rel).name)
    if parts == PARTS:
        (out / "MANIFEST.json").write_text(json.dumps(manifest(texts, root), indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
