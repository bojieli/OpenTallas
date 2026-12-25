"""Emit a GRT-only measurement plan for a private M9 copy of an M11 kit.

Run outside both kits, inspect stdout, then install it as resume.json only
in the idle M9 copy and run with OT_STAGE=1, goal grt. Never use for production routing.
With --pair15-m11 provide an additional idle M11 copy. Both new copies must
have exactly 15 iterations from a 10-iteration source. Inspect both plans
and install the M9 and M11 JSON values separately in the corresponding
copies only. The two logs still need independent iteration and layer checks.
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
    cfg = (source / "config.mk").read_bytes()
    return _plan(source, copy, cfg, "M9")[0]


def pair15(source, low, high):
    source, low, high = (Path(k).absolute() for k in (source, low, high))
    if any(k.resolve(strict=True) != k for k in (source, low, high)):
        raise ValueError("use canonical kit paths without symlinks or parent traversal")
    if any(a.samefile(b) or a in b.parents or b in a.parents
           for a, b in ((source, low), (source, high), (low, high))):
        raise ValueError("need three disjoint kits")
    cfg = (source / "config.mk").read_bytes()
    # Restrict this mode to flat generated configs. Includes, continuations
    # and computed assignments could change the effective routing arguments.
    for line in cfg.split(b"\n"):
        if (line.endswith(b"\\") or re.search(rb"\$[(\{]\s*eval\b", line)
                or not re.fullmatch(rb"(?:#.*|(?:override )?export [A-Za-z0-9_]+ [+?]?= .*)?", line)):
            raise ValueError("expected flat generated config.mk")
    prefix = b"export GLOBAL_ROUTE_ARGS = -congestion_report_iter_step 5 -verbose -congestion_iterations "
    args = prefix + b"10"
    if (cfg.count(b"MAX_ROUTING_LAYER") != 1 or cfg.count(b"GLOBAL_ROUTE_ARGS") != 1
            or cfg.count(b"-congestion_iterations") != 1 or args not in cfg.split(b"\n")):
        raise ValueError("expected a single generated 10-iteration GLOBAL_ROUTE_ARGS")
    expected = cfg.replace(args, prefix + b"15")
    copies = {"M9": str(low), "M11": str(high)}
    plans = {}
    for layer, k in (("M9", low), ("M11", high)):
        if os.path.lexists(k / "run_grt.log") or os.path.lexists(k / "NEXT_ITERATION.json"):
            raise ValueError("stale routing history")
        for path in k.rglob("*"):
            if path.is_symlink() or (path.is_file() and path.stat().st_nlink != 1):
                raise ValueError(f"need private files: {path}")
        rec, hashes = _plan(source, k, expected, layer)
        rec["changed"].append("GLOBAL_ROUTE_ARGS")
        rec["pair15"] = dict(iterations=15, layer=layer, copies=copies, sha256_source_copy=hashes)
        rec["why"] = f"Private paired {layer} 15-iteration GRT measurement on M11 CTS"
        plans[layer] = rec
    if (cfg != (source / "config.mk").read_bytes()
            or plans["M9"]["pair15"]["sha256_source_copy"] != plans["M11"]["pair15"]["sha256_source_copy"]):
        raise ValueError("source changed during planning")
    return plans


def _plan(source, copy, cfg, layer):
    if os.path.lexists(copy / "private_leaf.tcl"):
        raise ValueError("private_leaf.tcl may rewrite the CTS database before GRT")
    if os.path.lexists(copy / kr.RESUME_FILE) or kr.resume_cap(str(copy)):
        raise ValueError("existing resume plan or cap")
    if (len(re.findall(rb"(?m)^[^#\n]*\bMAX_ROUTING_LAYER\b", cfg)) != 1
            or not re.search(rb"(?m)^export MAX_ROUTING_LAYER = M11$", cfg)
            or (copy / "config.mk").read_bytes() != re.sub(
                rb"(?m)^export MAX_ROUTING_LAYER = M11$", f"export MAX_ROUTING_LAYER = {layer}".encode(), cfg)):
        raise ValueError(f"expected exact {layer} config from M11 source")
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
    rec = dict(schema=kr.SCHEMA, auto=False, start="grt", reused_steps=list(kr.STEPS[:kr.IDX["grt"]]),
               source=dict(host=os.uname().nodename, kit=str(source), attempt_dir=str(source), relay=False),
               links=[], route_reuse=None, changed=["MAX_ROUTING_LAYER"] if layer == "M9" else [], applied=time.time(),
               why=f"{layer} GRT-only measurement on M11 CTS, not a production resume")
    if layer == "M9":
        rec["m9_probe"] = dict(kit=str(copy), sha256_m11_m9=hashes)
    return rec, hashes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("m11")
    parser.add_argument("m9")
    parser.add_argument("--pair15-m11", metavar="COPY", help="plan both 15-iteration probes together")
    args = parser.parse_args()
    try:
        result = (pair15(args.m11, args.m9, args.pair15_m11) if args.pair15_m11 is not None
                  else plan(args.m11, args.m9))
        print(json.dumps(result, indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
