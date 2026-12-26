#!/usr/bin/env python3
"""The phases of one frame against each other (XS4-RTL 2026-12-26).

frame_return_plan / xs_bf plan every phase alone.  In the field calendar (xs_field_calendar) the next phase starts while the
return words of the previous one are still in the tree, so words of two phases can take one exit edge, or a word can find a
partner of the wrong phase inside the merge window (the tags of two phases differ only by the element's 2-bit op tag, which
is not part of the plan).  sequence_faults() puts the element words of all phases, each moved by its real start, into ONE
calculation of the traced return tree and compares the words that leave the frame with those of the phases taken alone.
Empty list = no collision, no lost word, no wrong merge.  A phase whose dates are not known is refused, never skipped.

This is a calculation of the return tree only.  How soon an element can take the next start is the measured minimum period
of the op (xs_field_calendar.FLOORS); bf_min_distance() adds a phase's own late start of single BF columns to it.
"""
from __future__ import annotations

import collections


class PhaseSequenceFault(ValueError):
    pass


def leaf_words(plan):
    """{element pv port: [(edge after the phase start, tag, value, err)]} of a planned phase: ROM (plan_phase) or BF (bf_plan)"""
    import frame_return_plan as P
    if plan.get('calendar') == 'empty_frame':
        return {}
    em = plan.get('emission')
    if not em or plan.get('calendar') == 'calendar_unmeasured' or plan.get('faults'):
        raise PhaseSequenceFault(f'a phase without a fault-free return calendar (calendar {plan.get("calendar")}, '
                                 f'faults {plan.get("faults")}) cannot be placed in a sequence')
    vals = {int(r): v for r, v in plan['rows_vals'].items()}
    if 'leaves' in em:                                   # BF: one word per row, two rows per column
        import static_return_calendar as C
        out = {}
        for R, p in enumerate(plan['pairs']):
            import xs_bf as X
            for j in range(2):
                leaf = X.leaf(p, j)
                if leaf in em['leaves']:
                    r = 2 * R + j
                    out[leaf] = [(e, C._mk((P.OPTAG << 14) | r, plan['seg'], 0, plan['nseg']), vals[r][plan['seg']], 0)
                                 for e in em['leaves'][leaf]]
        if set(out) != set(em['leaves']):
            raise PhaseSequenceFault(f'BF columns without a row: {sorted(set(em["leaves"]) - set(out))}')
        return out
    assign, edge = collections.defaultdict(list), {}
    for it in plan['placement']:
        e = em['edges'][f'e{it["pair"]}']
        assign[it['pair']].append((it['super_row'], it['seg'], it['nseg']))
        edge[it['pair'], it['seg']] = e[it.get('slot', 0)] if isinstance(e, (list, tuple)) else e
    return dict(P.leaves_for(assign, lambda p, s, *a: edge[p, s], vals, max(len(v) for v in assign.values())))


def sequence_faults(topo, phases):
    """phases: [(name, start edge, plan)].  All phases in one tree against each phase alone; a list of findings"""
    import frame_return_plan as P
    whole, want, bad = collections.defaultdict(list), collections.Counter(), []
    for name, start, plan in phases:
        lv = leaf_words(plan)
        if not lv:
            continue
        rep, ret = P.compose(topo, lv)
        if P.nfaults(rep):
            bad.append(f'{name}: {P.nfaults(rep)} faults in the phase alone')
        want.update((e + start, t, d, er) for e, t, d, er in ret)
        for k, ws in lv.items():
            whole[k] += [(w[0] + start,) + tuple(w[1:]) for w in ws]
    if not whole:
        return bad
    names = ', '.join(p[0] for p in phases)
    rep, ret = P.compose(topo, whole)
    for n, r in sorted(rep.items()):
        bad += [f'{names}: {f[0]} at node {n}, edge {f[1]}' for f in r['faults']]
    got = collections.Counter(tuple(w[:4]) for w in ret)
    lost, new = want - got, got - want
    if lost or new:
        bad.append(f'{names}: {sum(lost.values())} return words missing or changed, {sum(new.values())} not expected, first '
                   f'at edge {min(w[0] for w in list(lost) + list(new))}')
    return bad


def neighbours(phases, topo):
    """groups of consecutive phases whose words can meet: a phase and every later one that starts before its last word has left"""
    import frame_return_plan as P
    ph = []
    for name, start, plan in sorted(phases, key=lambda p: p[1]):
        lv = leaf_words(plan)
        if lv:
            first = min(w[0] for ws in lv.values() for w in ws)
            ph.append((start + first, start + max(w[0] for w in P.compose(topo, lv)[1]), (name, start, plan)))
    out = []
    for i, (_, end, p) in enumerate(ph):
        g = [q for a, _, q in ph[i + 1:] if a <= end]
        if g:
            out.append([p] + g)
    return out


def check(topo, phases, where):
    """refuse a sequence in which any two phases disturb each other in the return tree; returns the number of groups checked"""
    groups = neighbours(phases, topo)
    for g in groups:
        bad = sequence_faults(topo, g)
        if bad:
            raise PhaseSequenceFault(f'{where}: {len(bad)} findings between phases; ' + '; '.join(bad[:4]))
    return len(groups)


def bf_min_distance(floor, plan):
    """smallest distance from this BF phase to the next BF start: the next start relabels a segment that is still open, and a
    column that starts later keeps its segment open for as many edges longer"""
    return floor + max([0] + [int(v) for v in (plan.get('start_shift') or {}).values()])
