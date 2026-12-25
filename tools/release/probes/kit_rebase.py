#!/usr/bin/env python3
"""probe kit_rebase: the rt's kit-rtl source rebase (tools/die_plan/bind.py kit_rebase_path, called by `bind.py kit-rtl` for every
bind.f / extra_lib / as-built file) on frozen layouts recorded from real kits.  Every rebased path must name a file that exists.

Catches P-KIT-REBASE-POSTBIND (77f2 glue / native59 / sle_fw_v2 / tt_ctlm on the bind host: the as-built lived in the publish_apply
post-bind copy <tree>_postbind_<stamp>, the old_base rule ran before keep, and <copy>/_postbind/out/rtl/*.sv was rebased to
<tree>/_postbind/out/..., which does not exist: "preferred HDL source missing").

Fixture (fixtures/kit_rebase.json): {"cases": [{"name", "files": [rel ...], "old_base": rel, "new_tree": rel, "keep": [rel ...],
"paths": [rel ...], "expect": {rel: rel}?}]} - rel paths under a fresh tmp root; a path with no expect entry must resolve to an
existing file, an expect entry pins the exact result.
"""
import argparse
import importlib.util
import json
import sys
from pathlib import Path


def emit(status, detail, **data):
    print(json.dumps({"status": status, "detail": detail[:600], "data": data}, sort_keys=True))
    return 0


def load_bind(rt):
    d = Path(rt) / "tools/die_plan"
    for p in (str(d), str(Path(rt) / "tools")):
        if p not in sys.path:
            sys.path.insert(0, p)
    spec = importlib.util.spec_from_file_location("bind", d / "bind.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["bind"] = mod
    spec.loader.exec_module(mod)
    return mod


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rt", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--args", default="{}")
    a = ap.parse_args()
    args = json.loads(a.args)
    fx = json.loads(Path(args["fixture"]).read_text())
    B = load_bind(a.rt)
    if not hasattr(B, "kit_rebase_path"):
        return emit("FAIL", "bind.kit_rebase_path missing")
    root = Path(a.work) / "layout"
    bad, n = [], 0
    for case in fx["cases"]:
        base = root / case["name"]
        for rel in case["files"]:
            f = base / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.touch()
        old, new = base / case["old_base"], base / case["new_tree"]
        keep = tuple(base / k for k in case.get("keep", []))
        for rel in case["paths"]:
            n += 1
            got = B.kit_rebase_path(str(base / rel), old, new, keep=keep)
            want = case.get("expect", {}).get(rel)
            if want is not None and got != str(base / want):
                bad.append(f"{case['name']}: {rel} -> {Path(got).relative_to(base) if got.startswith(str(base)) else got}, want {want}")
            elif want is None and not Path(got).is_file():
                bad.append(f"{case['name']}: {rel} -> {Path(got).relative_to(base) if got.startswith(str(base)) else got} (missing)")
    if bad:
        return emit("FAIL", f"{len(bad)}/{n} kit-rtl sources rebased to a wrong or missing path: " + "; ".join(bad[:4]), wrong=bad[:20])
    return emit("PASS", f"{n} kit-rtl sources over {len(fx['cases'])} recorded layouts resolve to existing files")


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:                                  # noqa: BLE001
        emit("FAIL", f"probe error: {type(e).__name__}: {e}")
        sys.exit(0)
