#!/usr/bin/env python3
"""param_in_rtl.py BINDDIR : "parameters missing in bound RTL" check (KVC1 12-09).  Every plan_leaf_params parameter that bind.py recorded in
param_regen.json (plan_leaf_params + derived rows) must appear as an explicit override .PARAM(value) in the bound RTL of its type
(BINDDIR/rtl/<type>.sv); a stale pair image used to drop them silently (EX_ADD0..3 of kv3_hg_v1p2).  Also prints the hook state:
hook_failed / PENDING.  exit 0 = all present, 3 = missing (listed), 2 = no param_regen.json when a plan leaf_params type exists."""
import json, re, sys
from pathlib import Path


def check(bind_dir):
    b = Path(bind_dir)
    pr = b / "param_regen.json"
    if not pr.is_file():
        return 2, ["no param_regen.json"], {}
    r = json.loads(pr.read_text())
    miss, seen = [], 0
    for row in r.get("plan_leaf_params") or []:
        t = row["type"]
        f = b / "rtl" / (t + ".sv")
        txt = f.read_text(errors="replace") if f.is_file() else ""
        for k, v in row["params"].items():
            seen += 1
            if not re.search(r"\.%s\s*\(\s*%s\s*\)" % (re.escape(k), re.escape(str(v))), txt):
                miss.append(f"{t}: .{k}({v}) not in bound RTL" + ("" if f.is_file() else f" ({f.name} missing)"))
    state = dict(checked=seen, hook_failed=(r.get("record") or {}).get("hook_failed"), status=(r.get("record") or {}).get("status"))
    return (3 if miss else 0), miss, state


if __name__ == "__main__":
    rc, miss, state = check(sys.argv[1])
    print("PARAM-IN-RTL", state)
    for m in miss:
        print("PARAM-IN-RTL MISSING", m)
    print("PARAM-IN-RTL", "FAIL %d" % len(miss) if rc else "PASS")
    sys.exit(rc)
