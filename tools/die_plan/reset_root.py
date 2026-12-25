"""RESETROOT (S81 T28 12-25, COORD): the die reset root is named in the plan, and plan and bind agree on it.

Why: without reset.root_part reset_tree takes the open partition nearest to the die rst_n pin.  On S81 T28 the grown outlines moved leaf
t11 (354 um) in front of the street that was the root on T27 (745 um, 20 um before).  t11 would have been bound with the die's root
synchroniser, every release clock would have started elsewhere, and nothing said so.  Naming the root alone then failed too: the stored
tree (reset.parent_pins, reset.die_relays) still hung from t11.

plan_findings(raw, braw)  plan gate class RESETROOT, seconds, no solve (wavefront plans only):
  no root_part                      FAIL when the base names a root, or on a die of STOP_DIES when the plan stores a solved tree (parent_pins);
                                    else WARN
  root_part is no partition         FAIL
  stored [parent, site] pins        FAIL: the root has a parent, or a chain of pins runs in a circle and never reaches the root
  die_relays against parent_pins    FAIL: a relay row names another parent or site than the pin of the same part
  another root than the base        WARN (named: every release clock moves)
bind_errors(raw, W)       W = reset_tree.wf_plan: the bound root is the named one, and the entry ("sync" = the root synchroniser, "relayed")
  each type's published clock.landing_contract.collector_tree states is the entry the bind gives it
"""


STOP_DIES = ("s81",)      # COORD 12-25: from T29 on; KV, QC and HEAD get the warning until their lanes have named their root


def _wave(raw):
    return ((raw or {}).get("reset") or {}).get("release") == "wavefront"


def _some(names, n=6):
    names = sorted(names)
    return ", ".join(names[:n]) + (" ..." if len(names) > n else "")


def circles(pins, root):
    """parts whose stored [parent, site] chain comes back to a part already passed (a loose or missing pin ends a chain: the solve
    decides there)"""
    state = {root: False}
    for p in pins:
        way = []
        while p not in state and p not in way:
            way.append(p)
            v = pins.get(p)
            if not (isinstance(v, list) and v):
                state[p] = False
                break
            p = v[0]
        bad = p in way and p not in state or state.get(p, False)
        for q in way:
            state.setdefault(q, bad)
    return {p for p, b in state.items() if b}


def plan_findings(raw, braw=None):
    if not _wave(raw):
        return []
    r = raw["reset"]
    import die_name
    try:
        die = die_name.key_die(raw)
    except ValueError:
        die = None
    root, pins, rel = r.get("root_part"), r.get("parent_pins") or {}, r.get("die_relays") or {}
    broot = ((braw or {}).get("reset") or {}).get("root_part")
    if not root:
        lvl = "FAIL" if broot or pins and die in STOP_DIES else "WARN"
        return [f"{lvl} RESETROOT reset.root_part is not set: the open partition nearest to the die rst_n pin becomes the reset root, and any "
                f"outline change can move it" + (f" (base: {broot})" if broot else "") + "; name the root partition"]
    out = []
    if root not in {p["name"] for p in raw.get("partitions") or []}:
        out.append(f"FAIL RESETROOT reset.root_part {root} is not a partition")
    if root in pins or root in rel:
        out.append(f"FAIL RESETROOT the root {root} has a stored parent {pins.get(root) or rel[root].get('parent')}: the stored tree was solved "
                   "from another root")
    bad = circles(pins, root)
    if bad:
        out.append(f"FAIL RESETROOT {len(bad)} stored reset parent(s) run in a circle and never reach the root {root}: {_some(bad)}")
    bad = {p for p, d in rel.items() if isinstance(pins.get(p), list) and list(pins[p]) != [d.get("parent"), d.get("site")]}
    if bad:
        out.append(f"FAIL RESETROOT {len(bad)} reset.die_relays row(s) name another parent or site than reset.parent_pins: {_some(bad)}")
    if braw is not None and _wave(braw) and broot and broot != root:
        out.append(f"WARN RESETROOT the reset root changed: {broot} in the base, {root} here; every release clock moves")
    return out


def bind_errors(raw, W):
    if not _wave(raw):
        return []
    out, root = [], raw["reset"].get("root_part")
    if root and W.get("root") != root:
        out.append(f"RESETROOT: the bind's reset root is {W.get('root')}, the plan names {root}")
    bad = []
    for tn, t in (raw.get("partition_types") or {}).items():
        want = (((t.get("clock") or {}).get("landing_contract") or {}).get("collector_tree") or {}).get("entry")
        have = ((W.get("types") or {}).get(tn) or {}).get("entry")
        if want and have and want != have:
            bad.append(f"{tn} (plan {want}, bind {have})")
    if bad:
        out.append(f"RESETROOT: {len(bad)} type(s) get another reset entry than the plan states: {_some(bad)}")
    return out
