#!/usr/bin/env python3
"""relay_names_check.py: the reset tree of one type must name every relay once.

  relay_names_check.py PLAN TYPE        exit 0 clean, 1 a name or net is used twice (or the tree cannot be built), 2 usage

gen_phys stops a kit with "native reset requires unique explicit relay names/nets" when two relays of the tree share an instance name or a
q net (c3x_low 12-24: a tap relay u_rrl_841 and the declared stand-in rst_rl_841 both became u_rrl_841 under rt 24c4bd2075e6, found only after
bind and kit).  This builds the tree the way the bind does (reset_tree.for_type, with reset.extra_relays applied) and says it in seconds.
grow_chain.py runs it after the append step, before the tap check."""
import collections, copy, json, os, sys


def warm(P, types):
    """RELAYNAMES-FAST 12-25: solve the trees of `types` that no earlier class solved, in reset_tree.prewarm's fork pool.  -> the types whose tree for_type(P, tn) then
    reads from the process-wide cache.  The others (not cacheable, cache off, pool failed) need a fresh Plan of their own, as before"""
    import reset_tree
    try:
        reset_tree.prewarm(P, types)
        return {tn for tn in types if reset_tree._xp_key(P, tn, None) in reset_tree._XP_TREES}
    except Exception as exc:            # costs only time: check_relay_names solves and judges every type itself
        print(f"relay_names_check: warm-up skipped: {type(exc).__name__}: {exc}", file=sys.stderr)
        return set()


def check_relay_names(raw, tn, P=None):
    """-> list of problem strings (empty = clean).  P: a schema.Plan of raw that holds the solved tree of tn (warm); without it a fresh Plan is built, and a
    wavefront plan then solves the reset of the whole die again for this one type"""
    import schema, reset_tree
    if tn not in (raw.get("partition_types") or {}):
        return [f"NAMES {tn}: no such partition type in the plan (names like svc_hi_dsdv_svc_rs__t4_att; e.g. {sorted(raw.get('partition_types') or {})[:2]})"]
    try:
        tree = reset_tree.for_type(P if P is not None else schema.Plan(copy.deepcopy(raw)), tn)
    except Exception as exc:           # the stand-in rules (name beyond every generated relay, parent, reach) raise ResetError here
        return [f"NAMES {tn}: the reset tree cannot be built: {exc}"]
    relays = tree.get("relays") or []
    out = []
    if not relays:                      # the kit refuses a native reset without explicit relays
        out.append(f"NAMES {tn}: the reset tree has no relays (the kit stops on that)")
    for key, what in (("name", "instance name"), ("q", "q net")):
        for v, c in sorted(collections.Counter(r.get(key) for r in relays).items(), key=lambda x: str(x[0])):
            if c > 1:
                kinds = sorted({r.get("kind") for r in relays if r.get(key) == v})
                out.append(f"NAMES {tn}: relay {what} {v} used {c} times (kinds {', '.join(map(str, kinds))})")
    return out


def main(argv):
    if len(argv) != 2 or any(a.startswith("--") for a in argv):
        print(__doc__, file=sys.stderr); return 2
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    probs = check_relay_names(json.load(open(argv[0])), argv[1])
    for p in probs: print(p)
    print(("FAIL" if probs else "OK"), argv[1], f"{len(probs)} problem(s)")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
