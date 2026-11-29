"""kit_proto.py (TOOL-PROTO 11-29): kit_wave's reader of the standard prototype verdict (tools/proto/ot_proto.py, schema
opentallas.proto.v1).  Only typed fields of proto.json are read: never a hand-written review line.

  latest(die, item, root=PROTO_ROOT)  -> the newest complete proto.json record for die/item on this host, or None
  summary(rec)                        -> {overall, setup, hold, overflow, tap_load, cell_cap, street, ...} flat, typed
  advisory(rec)                       -> one status token: PROTO-GOOD | PROTO-BAD(<blocking checks>) | PROTO-UNSURE | PROTO-NOT-RUN
"""
import glob
import json
import os

SCHEMA = "opentallas.proto.v1"
PROTO_ROOT = "/srv/opentallas-scratch2/claude/proto"
CHECKS = ("setup", "hold", "overflow", "tap_load", "cell_cap", "street", "drv")


def load(path):
    try:
        with open(path) as f:
            rec = json.load(f)
    except (OSError, ValueError):
        return None
    return rec if isinstance(rec, dict) and rec.get("schema") == SCHEMA else None


def latest(die, item, root=PROTO_ROOT, complete_only=True, kit=None, src_mtime=None):
    """newest record by meta.started (a later `verdict` recompute rewrites the file, so mtime would promote an old run);
    kit / src_mtime given: only a record of that kit path and that source DB mtime (a stale or another kit's run never answers)"""
    best = None
    for p in glob.glob(os.path.join(root, die, item, "*", "proto.json")):
        rec = load(p)
        if not rec or (complete_only and not rec.get("complete")):
            continue
        m = rec.get("meta") or {}
        if kit is not None and os.path.realpath(m.get("kit") or "") != os.path.realpath(kit):
            continue
        if src_mtime is not None and m.get("src_odb_mtime") != int(src_mtime):
            continue
        rec["_path"] = p
        k = (m.get("started") or "", os.path.getmtime(p))
        if best is None or k > best[0]:
            best = (k, rec)
    return best[1] if best else None


def summary(rec):
    v = rec or {}
    ch = v.get("checks") or {}
    out = {"overall": v.get("overall") or "NOT-RUN", "thresholds": v.get("thresholds_rev"), "kit": (v.get("meta") or {}).get("kit"),
           "path": (rec or {}).get("_path")}
    for c in CHECKS:
        x = ch.get(c) or {}
        out[c] = x.get("verdict")
        if "value" in x:
            out[c + "_value"] = x.get("value")
    out["street_class"] = (ch.get("street") or {}).get("class")
    out["blocking_bad"] = sorted(c for c, x in ch.items() if isinstance(x, dict) and x.get("verdict") == "BAD" and not x.get("advisory"))
    return out


def advisory(rec):
    s = summary(rec)
    if s["overall"] == "BAD":
        return "PROTO-BAD(%s)" % ",".join(s["blocking_bad"])
    return "PROTO-" + s["overall"]
