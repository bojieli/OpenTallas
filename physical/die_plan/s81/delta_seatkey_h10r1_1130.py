#!/usr/bin/env python3
"""delta_seatkey_h10r1_1130.py PLAN OUT_OPS.json -- S81-PRECHECK 11-30 (C-RELAY-SEAT-KEYMISS), next delta on FormG2c 71e5c8c300ca.

The col_h10_r1 types carry the relay_sites key u_u_y_xb_5_0.u.  The bound instance u_u_y_xb_5_0 is ot_s81_rly_k (registers r, g_rsreg.rq):
there is no sub-instance u, so seat_match judges the key UNKNOWN and kit_gen_lint seat_miss refuses the kit.  The key never seated a flop;
removing it leaves placement as in every earlier h10_r1 kit.  Emits guarded apply_ops.py rows (test old value, remove).  0 cycles."""
import hashlib
import json
import sys

KEY = "u_u_y_xb_5_0.u"


def ops(raw):
    out = []
    for name, t in sorted(json.loads(raw)["partition_types"].items()):
        rs = t.get("relay_sites") or {}
        if name.startswith("col_h10_r1__") and KEY in rs:
            path = f"/partition_types/{name}/relay_sites/{KEY}"
            out += [dict(op="test", path=path, value=rs[KEY]), dict(op="remove", path=path)]
    return dict(row="S81-PRECHECK-seatkey-h10r1", base_plan_sha256=hashlib.sha256(raw).hexdigest(), cycles=0,
                **{"class": "C-RELAY-SEAT-KEYMISS"}, ops=out)


if __name__ == "__main__":
    doc = ops(open(sys.argv[1], "rb").read())
    with open(sys.argv[2], "w") as f:
        json.dump(doc, f, indent=1)
        f.write("\n")
    print("SEATKEY ops: %d type(s) -> %s" % (len(doc["ops"]) // 2, sys.argv[2]))
