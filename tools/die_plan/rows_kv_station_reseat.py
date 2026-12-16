#!/usr/bin/env python3
"""rows_kv_station_reseat.py PLAN_IN PLAN_OUT --spec SPEC.json [--tol-um 0.01]

KV-HUBC 12-16 (COORD): a receipted form of a designed station / reset-tap re-seat, so the plan's receipt chain reaches the plan of
record.  It replaces the lane-private reseat_ft5_s5.py (KV-AREA-R59 12-13: kv3_hub_Wi ft5 station 5 (462.75, 598.7998) -> (330.0, 488.0),
same edit as hubV1d, GRT 1,429 vs 2,617-5,044; plus the reset local tap west of core_prompt that the wide row's prompt move would bury).

SPEC (JSON):
    {"type": "kv3_hub_Wi",
     "why": "free text, recorded in the receipt",
     "ft_regs":          [{"slot": "ft5", "index": 5, "from": [462.75, 598.7998], "to": [330.0, 488.0]}],
     "reset_local_taps": [{"from": [138.24, 630.72], "to": [51.84, 622.08]}]}

Every move names the point it expects at `from` (within --tol-um); a point that is not there refuses the whole row (writes nothing):
the edit is only valid on the plan it was designed on.  A `to` outside the type outline refuses.  ft_regs moves change one
ft_slots[slot].regs_um[index] entry (the register count is unchanged); reset_local_taps moves change one reset.local_taps_um entry
(the one at `from`; refused if none or more than one).  No other byte of the plan's content changes: the clock record (tap names,
sites, added_taps) is untouched, so tap_rebind sees no rebind from this row.

Writes PLAN_OUT (json indent 1, trailing newline) and PLAN_OUT.receipt.json bound to the written bytes:
    {schema, tool, plan_in, plan_in_sha256, out, out_sha256, type, why, moves: [{kind, slot?, index?, from, to}], utc}
tap_rebind.receipt_chain follows it through plan_in (sha-verified) like any other override hop.  Never touches PLAN_IN; refuses an
existing PLAN_OUT."""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

SCHEMA = "opentallas.rows_kv_station_reseat.v1"
RECEIPT_SUFFIX = ".receipt.json"


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _near(a, b, tol):
    return abs(float(a[0]) - float(b[0])) <= tol and abs(float(a[1]) - float(b[1])) <= tol


def _xy(v, what):
    if not (isinstance(v, (list, tuple)) and len(v) == 2 and all(isinstance(q, (int, float)) for q in v)):
        raise ValueError("%s: want [x, y], got %r" % (what, v))
    return [float(v[0]), float(v[1])]


def apply(plan, spec, tol=0.01):
    """-> (new plan, [move records], [refusals]); the input plan is not modified"""
    tn = spec.get("type")
    out = json.loads(json.dumps(plan))
    refused, moves = [], []
    t = (out.get("partition_types") or {}).get(tn)
    if not isinstance(t, dict):
        return out, moves, ["type %r not in the plan" % (tn,)]
    W, H = t.get("outline_um") or (None, None)

    def inside(xy):
        return W is None or (0.0 <= xy[0] <= float(W) and 0.0 <= xy[1] <= float(H))

    slots = {s.get("name"): s for s in t.get("ft_slots") or [] if isinstance(s, dict)}
    for i, m in enumerate(spec.get("ft_regs") or []):
        try:
            frm, to = _xy(m.get("from"), "ft_regs[%d].from" % i), _xy(m.get("to"), "ft_regs[%d].to" % i)
        except ValueError as e:
            refused.append(str(e))
            continue
        s = slots.get(m.get("slot"))
        regs = s.get("regs_um") if isinstance(s, dict) else None
        k = m.get("index")
        if not isinstance(regs, list) or not isinstance(k, int) or not 0 <= k < len(regs):
            refused.append("ft_regs[%d]: no ft_slots %r regs_um[%r]" % (i, m.get("slot"), k))
            continue
        if not _near(regs[k], frm, tol):
            refused.append("ft_regs[%d]: %s regs_um[%d] is %s, not %s" % (i, m.get("slot"), k, regs[k], frm))
            continue
        if not inside(to):
            refused.append("ft_regs[%d]: target %s outside the outline %sx%s" % (i, to, W, H))
            continue
        regs[k] = to
        moves.append({"kind": "ft_reg", "slot": m.get("slot"), "index": k, "from": frm, "to": to})
    lt = ((t.get("reset") or {}).get("local_taps_um"))
    for i, m in enumerate(spec.get("reset_local_taps") or []):
        try:
            frm, to = _xy(m.get("from"), "reset_local_taps[%d].from" % i), _xy(m.get("to"), "reset_local_taps[%d].to" % i)
        except ValueError as e:
            refused.append(str(e))
            continue
        hit = [j for j, q in enumerate(lt or []) if isinstance(q, (list, tuple)) and len(q) >= 2 and _near(q, frm, tol)]
        if len(hit) != 1:
            refused.append("reset_local_taps[%d]: %d local taps at %s (want exactly 1)" % (i, len(hit), frm))
            continue
        if not inside(to):
            refused.append("reset_local_taps[%d]: target %s outside the outline %sx%s" % (i, to, W, H))
            continue
        lt[hit[0]] = to
        moves.append({"kind": "reset_local_tap", "from": frm, "to": to})
    if not moves and not refused:
        refused.append("the spec names no move")
    return out, moves, refused


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in")
    ap.add_argument("plan_out")
    ap.add_argument("--spec", required=True)
    ap.add_argument("--tol-um", type=float, default=0.01)
    a = ap.parse_args(argv)
    pin, pout = Path(a.plan_in), Path(a.plan_out)
    if pout.exists():
        print("ROWS-KV-STATION-RESEAT REFUSED: %s exists (never clobbers)" % pout, file=sys.stderr)
        return 2
    spec = json.loads(Path(a.spec).read_text())
    plan = json.loads(pin.read_text())
    out, moves, refused = apply(plan, spec, a.tol_um)
    if refused:
        print("ROWS-KV-STATION-RESEAT REFUSED:\n  " + "\n  ".join(refused), file=sys.stderr)
        return 2
    pout.write_text(json.dumps(out, indent=1) + "\n")
    rc = {"schema": SCHEMA, "tool": "rows_kv_station_reseat.py", "plan_in": str(pin.resolve()), "plan_in_sha256": sha256_file(pin),
          "out": str(pout.resolve()), "out_sha256": sha256_file(pout), "type": spec.get("type"), "why": spec.get("why"),
          "spec": str(Path(a.spec).resolve()), "moves": moves, "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    Path(str(pout) + RECEIPT_SUFFIX).write_text(json.dumps(rc, indent=1) + "\n")
    for m in moves:
        print("ROWS-KV-STATION-RESEAT %s %s -> %s" % (m["kind"] + (" %s[%d]" % (m["slot"], m["index"]) if m["kind"] == "ft_reg" else ""),
                                                      m["from"], m["to"]))
    print("ROWS-KV-STATION-RESEAT wrote %s sha256 %s (%d moves; receipt %s)" % (pout, rc["out_sha256"], len(moves), pout.name + RECEIPT_SUFFIX))
    return 0


if __name__ == "__main__":
    sys.exit(main())
