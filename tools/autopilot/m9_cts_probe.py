"""Emit a GRT-only measurement plan for a private M9 copy of an M11 kit.

Run outside both kits, inspect stdout, then install it as resume.json only
in the idle M9 copy and run with OT_STAGE=1, goal grt. Never use for production routing.
The two GRT logs still need independent iteration and layer checks.
"""
import argparse
import json
import os
from pathlib import Path
import re
import time

import kit_resume as kr


def plan(source, copy):
    source, copy = Path(source).resolve(), Path(copy).resolve()
    if os.path.lexists(copy / "private_leaf.tcl"):
        raise ValueError("private_leaf.tcl may rewrite the CTS database before GRT")
    if os.path.lexists(copy / kr.RESUME_FILE) or kr.resume_cap(str(copy)):
        raise ValueError("existing resume plan or cap")
    cfg = (source / "config.mk").read_bytes()
    if (len(re.findall(rb"(?m)^[^#\n]*\bMAX_ROUTING_LAYER\b", cfg)) != 1
            or not re.search(rb"(?m)^export MAX_ROUTING_LAYER = M11$", cfg)
            or (copy / "config.mk").read_bytes() != re.sub(
                rb"(?m)^export MAX_ROUTING_LAYER = M11$", b"export MAX_ROUTING_LAYER = M9", cfg)):
        raise ValueError("expected only export MAX_ROUTING_LAYER = M11 -> M9")
    orig, dest = (kr.checkpoint(str(k)) for k in (source, copy))
    if (dest.get("upto") != "cts" or not orig.get("steps", {}).get("cts", {}).get("passed")
            or orig.get("base") != dest.get("base")):
        raise ValueError("need matching passed checkpoints through CTS")
    base = Path(dest["base"])
    if (source / "config.mk").stat().st_mtime > orig["steps"]["cts"]["end"] + 2:
        raise ValueError("M11 config newer than CTS")
    if any((copy / base).glob("[56]_*")) or any((copy / str(base).replace("/results/", "/logs/")).glob("[56]_*")):
        raise ValueError("stale GRT or later artifacts")
    inputs = set()
    for k in (source, copy):
        files, _ = kr.input_files(str(k))
        inputs.update(f for f in files if not kr.AUTO_SKIP_RE.search(f) and f != "config.mk")
    for rel in sorted(inputs | {"macro_place.tcl"}):
        if Path(rel).is_absolute() or ".." in Path(rel).parts:
            raise ValueError(f"invalid kit input: {rel}")
        if kr.sha256_file(source / rel) != kr.sha256_file(copy / rel):
            raise ValueError(f"input mismatch: {rel}")
    hashes = {}
    for name in kr.STEP_OUT["cts"]:
        a, b = source / base / name, copy / base / name
        if a.samefile(b) or b.resolve() != b or b.stat().st_nlink != 1:
            raise ValueError(f"need private copy: {name}")
        hashes[name] = [kr.sha256_file(p) for p in (a, b)]
        if hashes[name][0] != hashes[name][1]:
            raise ValueError(f"CTS mismatch: {name}")
    return dict(schema=kr.SCHEMA, auto=False, start="grt", reused_steps=list(kr.STEPS[:kr.IDX["grt"]]),
                source=dict(host=os.uname().nodename, kit=str(source), attempt_dir=str(source), relay=False),
                links=[], route_reuse=None, changed=["MAX_ROUTING_LAYER"], applied=time.time(),
                why="M9 GRT-only measurement on M11 CTS, not a production resume",
                m9_probe=dict(kit=str(copy), sha256_m11_m9=hashes))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("m11")
    parser.add_argument("m9")
    args = parser.parse_args()
    try:
        print(json.dumps(plan(args.m11, args.m9), indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
