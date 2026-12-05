"""Derive START raw sources and literal ring reset copies from solved trees."""
import math


def _index(tree):
    nodes = {node["q"]: node for node in tree["relays"]}
    if len(nodes) != len(tree["relays"]):
        raise ValueError("multiple drivers in solved reset tree")
    return nodes


def signature(tree, nodes, q, cell):
    phases = []
    while q in nodes:
        if len(phases) >= len(nodes):
            raise ValueError("cycle in solved reset tree")
        node = nodes[q]
        phases.append(cell(tree, node))
        q = node["d"]
    return q, tuple(phases)


def derive_start(old, new, site, old_q, ported, cell, reach):
    """Match the entire registered release equation, then minimize wire length."""
    before, after = _index(old), _index(new)
    phase = signature(old, before, old_q, cell)
    if not phase[1]:
        raise ValueError(f"missing prior registered reset {old_q}")
    candidates = []
    for q, node in after.items():
        if q in ported or node["depth"] != before[old_q]["depth"]:
            continue
        distance = sum(abs(a-b) for a,b in zip(site, node["xy"], strict=True))
        if distance <= reach and signature(new, after, q, cell) == phase:
            candidates.append((distance, q))
    if not candidates:
        raise ValueError(f"no equal-phase reset within {reach} of {site}")
    return min(candidates)


def derive_ring(branch, old_branch, old, new, tap, cell, reach):
    """A ring relay copies its tap driver's D. Walk upstream from that D."""
    before, after = _index(old), _index(new)
    fields = [(branch, "base")] + [(stage, "original") for stage in branch["stages"][:-1]]
    prior = [old_branch["base"]] + [s["original"] for s in old_branch["stages"][:-1]]
    if branch["stages"][-1]["original"] != old_branch["stages"][-1]["original"] or len(prior) != len(fields):
        raise ValueError("ring branch shape or endpoint changed")
    cursor = after[tap]["d"]
    chain = []
    for q in reversed(prior):
        if signature(old, before, q, cell) != signature(new, after, cursor, cell) or cursor not in after:
            raise ValueError(f"release phase changed from {q} to {cursor}")
        chain.append(cursor)
        cursor = after[cursor]["d"]
    chain.reverse()
    points = [after[chain[0]]["xy"], *(s["xy_um"] for s in branch["stages"])]
    longest = max(sum(abs(a-b) for a,b in zip(x,y,strict=True)) for x,y in zip(points, points[1:]))
    if not math.isfinite(longest) or longest > reach:
        raise ValueError(f"ring copy span {longest} exceeds {reach}")
    for (row, key), q in zip(fields, chain, strict=True):
        row[key] = q
    return chain, longest
