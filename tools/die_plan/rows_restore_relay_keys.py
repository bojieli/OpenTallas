#!/usr/bin/env python3
"""PROP-SEATKEY row RESTORE-RELAY-KEYS (C-RELAY-SEAT-KEYMISS): put back relay_sites keys that an earlier row dropped by mistake.

For every partition type matching --types, each relay_sites key of the SOURCE plan that matches --keys (fullmatch) and is absent
from the current plan is added with its source seat.  A key the current plan already has is left as it is.  Used for the QC
st_a btab select copies (u_sel.m[], live under OT_BTAB_S4R) that R-BTAB-SELM-DROP removed from r002g.  Keys only, 0 cycles.

usage: rows_restore_relay_keys.py IN OUT REPORT --from PLAN --types REGEX --keys REGEX [--expect N]"""
import argparse
import hashlib
import json
import re
import sys


def apply(plan, source, types_re, keys_re):
    """edit plan in place -> {type: [added keys]}"""
    added = {}
    for tn, s in sorted(source["partition_types"].items()):
        if not re.search(types_re, tn):
            continue
        keys = [k for k in (s.get("relay_sites") or {}) if re.fullmatch(keys_re, k)]
        if not keys:
            continue
        t = plan["partition_types"].get(tn)
        if t is None:
            continue
        rs = t.setdefault("relay_sites", {})
        w, h = t["outline_um"][:2]
        for k in keys:
            if k in rs:
                continue
            x, y = s["relay_sites"][k][:2]
            if not (0 <= x <= w and 0 <= y <= h):
                raise SystemExit(f"RESTORE-RELAY-KEYS: {tn} {k} source seat {x},{y} is outside the current outline {w}x{h}")
            rs[k] = s["relay_sites"][k]
            added.setdefault(tn, []).append(k)
    return added


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src"), ap.add_argument("dst"), ap.add_argument("rep")
    ap.add_argument("--from", dest="source", required=True)
    ap.add_argument("--types", required=True)
    ap.add_argument("--keys", required=True)
    ap.add_argument("--expect", type=int, help="fail unless exactly N keys are added")
    a = ap.parse_args(argv)
    raw, sraw = open(a.src, "rb").read(), open(a.source, "rb").read()
    plan = json.loads(raw)
    added = apply(plan, json.loads(sraw), a.types, a.keys)
    n = sum(len(v) for v in added.values())
    if not n or (a.expect is not None and n != a.expect):
        sys.exit(f"RESTORE-RELAY-KEYS: {n} keys to add, expected {a.expect if a.expect is not None else 'at least 1'}")
    with open(a.dst, "w") as f:
        json.dump(plan, f, indent=1, ensure_ascii=False)
        f.write("\n")
    json.dump({"row": "RESTORE-RELAY-KEYS", "base_sha256": hashlib.sha256(raw).hexdigest(),
               "source_sha256": hashlib.sha256(sraw).hexdigest(), "added": added}, open(a.rep, "w"), indent=1)
    print(f"RESTORE-RELAY-KEYS: {n} keys added on {len(added)} types")


if __name__ == "__main__":
    main()
