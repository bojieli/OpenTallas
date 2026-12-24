#!/usr/bin/env python3
"""grown_row_checks.py: faults a grown row can carry besides taps/sinks (growth_tap_check covers those). One entry point,
grown_row_report(), for grow.py, grow_kv3 and the gate. CLI:
  grown_row_checks.py check BASE_PLAN GROWN_PLAN TYPE --anchor-x=low|high --anchor-y=low|high [--fix OUT_PLAN]
(a) ORIGIN   every partition of the type: grown origin_um == base origin_um + (-(W1-W0) if anchor-x high, -(H1-H0) if anchor-y high)
             (grow.py prints this as GROW-ORIGIN-SHIFT; an unshifted origin puts every face window off by exactly the growth, e.g. t7 604.8 um).
(b) RELAYS   reset.die_relays: declared parent/site vs the wavefront solve (reset_tree.wf_solve); mismatching names; --fix replaces only those
             entries with reset_tree.plan_die_relays (the SVC-LO-RTL privfix.py rule: a full replacement differs from the base in 15 of 47 entries).
(c) ANCHORS  clock.reset_tree_anchor: a type-scoped dry run of the bind's reset_anchor.resolve; every remap and its distance, and every anchor error
             (anchors recorded in the old frame fail or remap far).
Not covered: the landing_local_resets copy depth (no definition of the fault is available); the exit code is 1 on any problem."""
import copy, json, sys, os


def expected_origin_shift(base_t, grown_t, ax, ay):
    (W0, H0), (W1, H1) = base_t["outline_um"], grown_t["outline_um"]
    return (-(W1 - W0) if ax == "high" else 0.0, -(H1 - H0) if ay == "high" else 0.0)


def check_origin(base_raw, grown_raw, tn, ax, ay, tol=1e-3):
    """-> [problem strings]; empty when every partition of the type sits where the extend rule puts it."""
    dx, dy = expected_origin_shift(base_raw["partition_types"][tn], grown_raw["partition_types"][tn], ax, ay)
    bp = {p["name"]: p for p in base_raw.get("partitions", [])}
    out = []
    for p in grown_raw.get("partitions", []):
        if p.get("type") != tn: continue
        b = bp.get(p["name"])
        if b is None: out.append(f"ORIGIN {p['name']}: not in the base plan"); continue
        got = [p["origin_um"][0] - b["origin_um"][0], p["origin_um"][1] - b["origin_um"][1]]
        if abs(got[0] - dx) > tol or abs(got[1] - dy) > tol:
            out.append(f"ORIGIN {p['name']}: moved by ({got[0]:.4f}, {got[1]:.4f}), the extend rule needs ({dx:.4f}, {dy:.4f})")
    return out


def apply_origin(base_raw, grown_raw, tn, ax, ay):
    dx, dy = expected_origin_shift(base_raw["partition_types"][tn], grown_raw["partition_types"][tn], ax, ay)
    bp = {p["name"]: p for p in base_raw.get("partitions", [])}; n = 0
    for p in grown_raw.get("partitions", []):
        if p.get("type") == tn and p["name"] in bp:
            p["origin_um"] = [round(bp[p["name"]]["origin_um"][0] + dx, 4), round(bp[p["name"]]["origin_um"][1] + dy, 4)]; n += 1
    return n


def die_relay_mismatches(declared, solved_parent):
    """declared {name: {parent, site, ...}}, solved_parent {name: (parent, site, ...)} -> sorted names whose parent/site differ or have no solved parent"""
    bad = []
    for n, x in declared.items():
        pr = solved_parent.get(n)
        if pr is None or (x.get("parent"), x.get("site")) != tuple(pr[:2]): bad.append(n)
    return sorted(bad)


def merge_die_relays(declared, solved_parent, planned):
    """the privfix rule: a mismatching entry becomes the planned one (dropped when none is needed), missing planned entries are added, matching entries stay"""
    new = dict(declared); fixed = die_relay_mismatches(declared, solved_parent)
    for n in fixed:
        if n in planned: new[n] = planned[n]
        else: new.pop(n, None)
    for n in planned:
        if n not in declared: new[n] = planned[n]; fixed.append(n)
    return new, sorted(set(fixed))


def check_die_relays(raw, fix=False):
    import schema, reset_tree
    P = schema.Plan(copy.deepcopy(raw))
    sol = reset_tree.wf_solve(P)
    declared = (raw.get("reset") or {}).get("die_relays") or {}
    bad = die_relay_mismatches(declared, sol["parent"])
    if not fix: return [f"RELAYS die_relays {n}: declared parent/site differ from the solved wavefront parent" for n in bad], None
    decl, _ = reset_tree.plan_die_relays(P)
    new, fixed = merge_die_relays(declared, sol["parent"], decl)
    return [f"RELAYS die_relays {n}: replaced by the planned entry" for n in fixed], new


def check_reset_anchors(raw, root, tn, max_remap_um=None):
    """type-scoped dry run of the bind's reset_anchor.resolve for ONE type (building every other type's tree needs their inputs)"""
    import schema, reset_anchor, reset_tree
    r2 = copy.deepcopy(raw); P = schema.Plan(r2)
    t = r2["partition_types"][tn]
    if not (t.get("clock") or {}).get(reset_anchor.KEY): return []
    try:
        rc = reset_anchor.resolve(tn, t, reset_tree.for_type(P, tn), root)
    except (reset_anchor.AnchorError, OSError) as exc:
        return [f"ANCHOR RESET_ANCHOR {exc}"]
    out = []
    if rc and rc["remaps"]:
        mx = max(x["moved_um"] for x in rc["remaps"])
        if max_remap_um is None or mx > max_remap_um:
            out.append(f"ANCHOR {rc['type']}: {len(rc['remaps'])} of {rc['anchored']} anchored relays remapped, max {mx:.1f} um (inputs changed: {rc['changed_inputs']})")
    return out


def grown_row_report(base_raw, grown_raw, tn, ax, ay, root=None, relays=True, anchors=True):
    """-> list of problem strings (empty = clean). The one function the growth tools and the gate call."""
    out = check_origin(base_raw, grown_raw, tn, ax, ay)
    if relays and not out:                       # relay/anchor checks read the solved geometry: meaningless with an unshifted origin
        out += check_die_relays(grown_raw)[0]
    if anchors and root is not None and not out:
        out += check_reset_anchors(grown_raw, root, tn)
    return out


def main(argv):
    if not argv or argv[0] != "check": print(__doc__, file=sys.stderr); return 2
    args = [a for a in argv[1:] if not a.startswith("--")]
    bare = [a for a in argv[1:] if a.startswith("--") and "=" not in a]
    if bare or len(args) != 3:       # "--fix OUT" would silently drop the option and the file name: options are --name=value only
        print(f"grown_row_checks: options are written --name=value (got {bare or args[3:]}); positional arguments are BASE GROWN TYPE", file=sys.stderr); return 2
    opts = dict(a[2:].split("=", 1) for a in argv[1:] if a.startswith("--") and "=" in a)
    base, grown, tn = args
    ax, ay = opts.get("anchor-x"), opts.get("anchor-y")
    if ax not in ("low", "high") or ay not in ("low", "high"):
        print("grown_row_checks: --anchor-x and --anchor-y (low|high) are required", file=sys.stderr); return 2
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    b, g = json.load(open(base)), json.load(open(grown))
    root = opts.get("root") or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    probs = grown_row_report(b, g, tn, ax, ay, root)
    for p in probs: print(p)
    print(("FAIL" if probs else "OK"), tn, f"{len(probs)} problem(s)")
    if "fix" in opts and probs:
        n = apply_origin(b, g, tn, ax, ay)
        _, new = check_die_relays(g, fix=True)
        if new is not None: g.setdefault("reset", {})["die_relays"] = new
        json.dump(g, open(opts["fix"], "w"), sort_keys=True, indent=1); print(f"fixed copy written: {opts['fix']} (origins {n}, die_relays merged)")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
