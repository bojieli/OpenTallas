#!/usr/bin/env python3
"""overlay_rebase.py OLD_PLAN NEW_PLAN OVERLAY OUT [--why TEXT]

KVPVR-SETTLE step 1b (COORD 12-19).  Re-bases a type-overlay-1 file from OLD_PLAN to NEW_PLAN when the two plans differ
only OUTSIDE the overlay's type, e.g. the apply_cabind_settle_sync.py change (#326) that moves just
clock.landing_network.count_aligned_bind.root_settle_cycles.  type_overlay.apply_overlay refuses an overlay whose
base_plan_sha256 is not the loaded plan's canonical sha, so every overlay made against the old plan stops applying once
the plan of record is synced, although what it changes is untouched.

The only key written is base_plan_sha256 (old canonical sha -> new).  Refuses (rc 1/2, writes nothing) unless:
  * OVERLAY is type-overlay-1 and its base_plan_sha256 equals OLD_PLAN's canonical sha (type_overlay.plan_sha);
  * no path where OLD_PLAN and NEW_PLAN differ lies inside partition_types[T] or budgets.ft_polarity_local_sites_by_type[T]
    (T = the overlay's type): the plan input the overlay reads is the same;
  * the plans do differ (a no-op re-base is refused);
  * apply_overlay(NEW_PLAN, rebased) differs from apply_overlay(OLD_PLAN, OVERLAY) in exactly the OLD->NEW plan paths:
    the overlay does the same thing on the new plan;
  * OUT does not exist (the old overlay is never overwritten; write it beside, e.g. NAME.c5settle.json).

OUT keeps every other byte-level value of OVERLAY (json.dump indent=1, key order kept); OUT + ".receipt.json" records
the overlay/plan shas before and after.  This tool runs apply_overlay only; run `type_overlay.py check NEW_PLAN OUT`
for the full validated path (G0, rtl_projection).
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import type_overlay as TO  # noqa: E402


class RebaseError(Exception):
    pass


def _type_scoped(path, tn):
    return (len(path) >= 2 and path[0] == "partition_types" and path[1] == tn) or \
           (len(path) >= 3 and path[0] == "budgets" and path[1] == "ft_polarity_local_sites_by_type" and path[2] == tn)


def rebase(old, new, ov):
    """-> (rebased overlay dict, plan diff paths).  old/new: loaded plans; ov: loaded overlay (not mutated)."""
    if not isinstance(ov, dict) or ov.get("format") != TO.FORMAT:
        raise RebaseError(f"not a {TO.FORMAT} overlay")
    tn = ov.get("type")
    old_sha, new_sha = TO.plan_sha(old), TO.plan_sha(new)
    if ov.get("base_plan_sha256") != old_sha:
        raise RebaseError(f"overlay base_plan_sha256 {str(ov.get('base_plan_sha256'))[:12]} != OLD_PLAN canonical {old_sha[:12]}")
    pd = list(TO._diff(old, new))
    if not pd:
        raise RebaseError("OLD_PLAN and NEW_PLAN are the same plan: nothing to re-base")
    inside = [p for p in pd if _type_scoped(p, tn)]
    if inside:
        raise RebaseError(f"the plans differ inside type {tn}: {inside[:4]}: the overlay's input changed, rebuild it instead")
    out = dict(ov)
    out["base_plan_sha256"] = new_sha
    try:
        a = TO.apply_overlay(old, ov)
        b = TO.apply_overlay(new, out)
    except TO.OverlayError as e:
        raise RebaseError(f"apply_overlay refused: {e}")
    od = list(TO._diff(a, b))
    if od != pd:
        raise RebaseError(f"overlaid plans differ in {od[:4]}, not exactly the plan diff {pd[:4]}")
    return out, pd


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("old_plan")
    ap.add_argument("new_plan")
    ap.add_argument("overlay")
    ap.add_argument("out")
    ap.add_argument("--why", default="")
    a = ap.parse_args(argv)
    out = Path(a.out)
    if out.exists() or out.is_symlink():
        print(f"overlay_rebase: {out} already exists: refusing to overwrite", file=sys.stderr)
        return 2
    ov_bytes = Path(a.overlay).read_bytes()
    try:
        old, new = TO.load_json(a.old_plan), TO.load_json(a.new_plan)
        rebased, pd = rebase(old, new, json.loads(ov_bytes))
    except (RebaseError, ValueError, OSError) as e:
        print(f"overlay_rebase: {e}", file=sys.stderr)
        return 1
    body = (json.dumps(rebased, indent=1) + "\n").encode()
    with open(out, "xb") as f:
        f.write(body)
    rec = {"schema": "opentallas.overlay_rebase.v1", "utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
           "overlay_in": str(Path(a.overlay).resolve()), "overlay_in_sha256": _sha(ov_bytes),
           "out": str(out.resolve()), "out_sha256": _sha(body), "type": rebased.get("type"),
           "old_plan": str(Path(a.old_plan).resolve()), "old_plan_canonical_sha256": TO.plan_sha(old),
           "new_plan": str(Path(a.new_plan).resolve()), "new_plan_canonical_sha256": TO.plan_sha(new),
           "plan_diff_paths": [".".join(map(str, p)) for p in pd], "why": a.why}
    with open(str(out) + ".receipt.json", "x") as f:
        json.dump(rec, f, indent=1)
        f.write("\n")
    print(f"OVERLAY-REBASE OK {rebased.get('type')} base {rec['old_plan_canonical_sha256'][:12]} -> "
          f"{rec['new_plan_canonical_sha256'][:12]} out={out} plan_diff={rec['plan_diff_paths'][:3]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
