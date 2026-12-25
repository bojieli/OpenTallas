#!/usr/bin/env python3
"""subst_grown_row.py: put a grown type row into another plan WITH the origins of the type's partitions.

  subst_grown_row.py BASE_PLAN GROWN_PLAN TYPE OUT_PLAN --anchor-x=low|high --anchor-y=low|high

Copies partition_types[TYPE] from GROWN_PLAN into BASE_PLAN and moves the origin_um of every partition of TYPE by the extend rule
(grown_row_checks.expected_origin_shift: -(W1-W0) on a high x anchor, -(H1-H0) on a high y anchor, W/H = BASE row vs GROWN row outline),
so origin + window of every face is unchanged in the die frame. A row-only substitution leaves the origins and puts every port window of
the type off by the growth (port_geometry_precheck / schema.port_geom_conflicts: rs__t4_att into f7n = 4 ports off, 6 G0 errors).
grow.py prints GROW-ORIGIN-SHIFT but never writes it into its output plan, so a grown plan taken from grow.py has the row only.
Checks before writing (exit 1, nothing written): TYPE in both plans; every partition of TYPE in BASE has an origin_um; the written plan passes
grown_row_checks.check_origin against BASE. Prints one line per moved partition (name, old, new). Options only as --name=value. Exit 0 written, 1 refused, 2 usage."""
import copy, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grown_row_checks as C


def substitute(base, grown, tn, ax, ay):
    """-> (new plan, [(name, old, new)]); raises ValueError when the substitution cannot be made safely"""
    for nm, pl in (("base", base), ("grown", grown)):
        if tn not in pl.get("partition_types", {}): raise ValueError(f"type {tn} is not in the {nm} plan")
    out = copy.deepcopy(base)
    dx, dy = C.expected_origin_shift(base["partition_types"][tn], grown["partition_types"][tn], ax, ay)
    out["partition_types"][tn] = copy.deepcopy(grown["partition_types"][tn])
    moved = []
    for p in out.get("partitions", []):
        if p.get("type") != tn: continue
        if "origin_um" not in p: raise ValueError(f"partition {p.get('name')} of {tn} has no origin_um")
        old = list(p["origin_um"]); p["origin_um"] = [round(old[0] + dx, 4), round(old[1] + dy, 4)]
        moved.append((p["name"], old, p["origin_um"]))
    # the row is already the grown one in BASE (shift 0) or the origins moved by exactly the rule: check_origin(base, out) is that statement
    bad = C.check_origin(base, out, tn, ax, ay)
    if bad: raise ValueError("origin check after substitution: " + "; ".join(bad[:3]))
    return out, moved


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    bare = [a for a in argv if a.startswith("--") and "=" not in a]
    opts = dict(a[2:].split("=", 1) for a in argv if a.startswith("--") and "=" in a)
    if bare or len(args) != 4 or opts.get("anchor-x") not in ("low", "high") or opts.get("anchor-y") not in ("low", "high"):
        print(__doc__, file=sys.stderr); return 2
    base, grown, tn, out = args
    try:
        new, moved = substitute(json.load(open(base)), json.load(open(grown)), tn, opts["anchor-x"], opts["anchor-y"])
    except ValueError as e:
        print("SUBST-REFUSED", e, file=sys.stderr); return 1
    for n, o, w in moved: print(f"SUBST-ORIGIN {n} {o} -> {w} dx={w[0]-o[0]:.4f} dy={w[1]-o[1]:.4f}")
    json.dump(new, open(out, "w"), sort_keys=True, indent=1)
    print(f"SUBST-OK {tn} partitions moved {len(moved)} -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
