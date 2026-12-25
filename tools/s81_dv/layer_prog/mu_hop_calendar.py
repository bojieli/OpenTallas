#!/usr/bin/env python3
"""Stage-hop dates of the S81 token program, computed from the plan's lane cycles: sender_start, event_delay, turnaround, RL and KIT.

    mu_hop_calendar.py PLAN.json CALENDAR.json TERMS.json [--out BOOK.json]

Nothing is chosen by hand.  The stage program says when its first hidden-state beat leaves (h_first) and when the next stage needs the
first and the last one (h_need, h_need_last); the next die's start follows from these dates and the built path.  With t = sampling edges after the KS of the sending die A:

    ring   = h_first(A) + ring lane C -> lep                               first beat on ro of the s_0N lep (pair A)
    link   = tile_tx + max over the two cables of (coll lane out + cable + coll lane in) + tile_rx; the receive FIFO waits for both.
             tile_tx = lo of the lep -> coll port of the partition (landing + lane tile), tile_rx = coll port -> li of the lep
    late(n)= ceil(n / rate) - n + jitter                                   beat n of the hop: the link carries fewer beats than the ring offers
    tag    = ring + ro_to_lo + link + li_to_rt                             first mu_rt at the lep of B (beat n: + n + late(n))
    ri     = ring + ro_to_lo + link + li_to_ri + ring lane lep -> C        first beat in the slice of B
    KS(B) - KS(A)  = later of ri + late(0) - h_need(B) and ri + last + late(last) - h_need_last(B)   (the issuer phase of B is sealed to it)
    event_delay(w) = ring + beats * w - lead - out(A) - 1                  window w; mu_c is visible after KS + D + 1
    turnaround(w)  = lead + ro_to_lo + link + li_to_rt + beats - 1 + late(last of w)   mu_c at the lep of A -> LAST tag of window w at the lep of B
    RL(B)  = first edge after the last tag has been sampled, and later than every event of B itself; KIT(B) = RL - kit_to_return

The beats of one h follow each other without a gap, so lead is 1: the lep faults when a window is opened while the last one still has beats to
come (legal: 1 <= lead <= gap + 1).  Lep edges are measured values (tools/s81_slice/lep_hop.sh) plus the registers the type's defines select (lep_rip).  TERMS supplies them, the
cable, the lane tiles, the link rate, kit_to_return and the program dates per stage, each as {"edges": n, "source": text}.  A missing term is listed in not_known and the
values that need it stay null.  A torn interface group (iface_groups) or an unbooked query relay cycle stops the tool.
exit 0 every stage computed, 1 a value does not fit the RTL or a term is missing, 2 unusable input"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from layer_prog import bound_ctl_lanes as BC, iface_groups as IG, lep_rip as LR  # noqa: E402

SCHEMA, TERMS_SCHEMA = 'opentallas.s81.mu_hop_calendar.v1', 'opentallas.s81.mu_hop_terms.v1'
EP, OUT_LANES, IN_LANES = '0N', ('coll__s_0N_LP__lk_WN0', 'coll__s_0N_LP__lk_WN1'), ('coll__lk_WN2__s_0N_LP', 'coll__lk_WN3__s_0N_LP')
LEP_TERMS = ('ro_to_lo', 'li_to_rt', 'li_to_ri', 'lead')
PATH_TERMS = ('cable', 'tile_tx', 'tile_rx', 'jitter')
STAGE_TERMS = ('h_first', 'h_need', 'h_need_last', 'kit_min')
D_BITS = 21                                                    # event delay field of CSR 0x16


def term(d, key, what, missing):
    t = (d or {}).get(key)
    if t is None:
        missing.append(what)
        return None
    if not isinstance(t, dict) or type(t.get('edges')) is not int or not str(t.get('source') or '').strip():
        raise ValueError(f'{what}: needs integer edges and a source')
    return t['edges']


def link_rate(terms, missing):
    r = terms.get('rate')
    if r is None:
        missing.append('rate')
        return None
    if not all(type(r.get(k)) is int and r[k] > 0 for k in ('beats', 'edges')) or r['beats'] > r['edges'] or not str(r.get('source') or '').strip():
        raise ValueError('rate: needs integer beats <= edges and a source')
    return r['beats'], r['edges']


def die_path(plan):
    """cycles of the plan's own lanes and lep registers on the hop, for one die"""
    torn = IG.torn(plan)
    if torn:
        raise ValueError('torn interface groups: ' + '; '.join(f"{r['group']} at {r['where']} {r['cycles']}" for r in torn))
    BC.query_relay_cycles(plan)
    lanes = (plan.get('latency') or {}).get('lanes') or {}
    miss = [k for k in (*OUT_LANES, *IN_LANES, 'kd_s_0N', 'ku_s_0N', *BC.MU_LANES) if type((lanes.get(k) or {}).get('cycles')) is not int]
    if miss:
        raise ValueError(f'plan latency.lanes lacks {miss}')
    cyc = lambda k: lanes[k]['cycles']
    typ = next((p['type'] for p in plan['partitions'] if p.get('name') == 's_0N_LP'), None)
    if typ is None:
        raise ValueError('plan has no partition s_0N_LP')
    df = plan['partition_types'][typ].get('verilog_defines') or []
    rx, ros = LR.lep_rx_rxq(df), LR.lep_ro_ros(df)
    return dict(mu=BC.mu_transport({k: cyc(k) for k in BC.MU_LANES}), ring_out=cyc('kd_s_0N'), ring_in=cyc('ku_s_0N'),
                link_out=[cyc(k) for k in OUT_LANES], link_in=[cyc(k) for k in IN_LANES],
                add=dict(ro_to_lo=ros + LR.lep_tx_txp(df), li_to_rt=rx, li_to_ri=rx + LR.lep_ri_rip(df)), lep_type=typ, defines=df)


def hop(path, lep, way, rate, a, b, windows, beats, slots, not_tagged):
    """one hop A -> B; a / b = program dates of the two stages (None = not known)"""
    add = path['add']
    r2l, l2t, l2i = (lep[k] + add[k] for k in ('ro_to_lo', 'li_to_rt', 'li_to_ri'))
    link = way['tile_tx'] + max(x + way['cable'] + y for x, y in zip(path['link_out'], path['link_in'])) + way['tile_rx']
    late = lambda n: -(-n * rate[1] // rate[0]) - n + way['jitter']
    total = beats * windows - 1
    out, ring = path['mu'][EP]['out'], None if a['h_first'] is None else a['h_first'] + path['ring_out']
    lead = lep['lead']
    if lead != 1:
        raise ValueError(f'lead {lead}: windows without a gap between them need exactly 1')
    r = dict(link=link, KS_offset=None, sender_start=None, event_delay=None, turnaround=[lead + r2l + link + l2t + beats - 1 + late(beats * w + beats - 1) for w in range(windows)])
    if ring is None:
        return r
    r['event_delay'] = [ring + beats * w - lead - out - 1 for w in range(windows)]
    for d in r['event_delay']:
        if not slots + 2 <= d < 1 << D_BITS:
            raise ValueError(f"event delay {d} outside {slots + 2} .. {(1 << D_BITS) - 1}: the program's first hidden-state beat is too early or too late")
    if b['h_need'] is None or b['h_need_last'] is None:
        return r
    ri = ring + r2l + link + l2i + path['ring_in']
    r['KS_offset'] = max(ri + late(0) - b['h_need'], ri + total + late(total) - b['h_need_last'])
    r['sender_start'] = -r['KS_offset']
    src = 'mu_hop_calendar'
    book = dict(schema=BC.RX_BOOK_SCHEMA, untagged=not_tagged, paths=[
        dict(tx=EP, rx=EP, sender_start=dict(edges=r['sender_start'], source=src), event_delay=dict(edges=d, source=src),
             turnaround=dict(edges=t, source=src)) for d, t in zip(r['event_delay'], r['turnaround'])])
    first = r['sender_start'] + r['event_delay'][0] + 1 + out + lead + r2l + link + l2t + path['mu'][EP]['ret']
    if first < 1:
        raise ValueError(f'first tag reaches seqhost {1 - first} edge(s) before the start of its own user is recorded')
    r['book'], r['required_RL'] = book, BC.required_return_latency(path['mu'], book)
    return r


def compute(plan, calendar, terms):
    if terms.get('schema') != TERMS_SCHEMA:
        raise ValueError(f'terms of schema {TERMS_SCHEMA} required')
    path, miss = die_path(plan), []
    lep = {k: term(terms.get('lep'), k, f'lep.{k}', miss) for k in LEP_TERMS}
    way, rate = {k: term(terms, k, k, miss) for k in PATH_TERMS}, link_rate(terms, miss)
    k2r = term(terms, 'kit_to_return', 'kit_to_return', miss)
    hw = calendar['circuits']['hop_windows']
    windows, beats, slots = hw['windows_per_hop'], hw['beats_per_window'], len(calendar['slots'])
    stages = [s['id'] for s in calendar['stage_model']['stages']]
    prog = {s: {k: term((terms.get('program') or {}).get(s), k, f'program.{s}.{k}', miss) for k in STAGE_TERMS} for s in stages}
    hops, own = {}, {s: 0 for s in stages}
    base = rate is not None and None not in lep.values() and None not in way.values()
    if base:
        for a, b in zip(stages, stages[1:]):
            try:
                h = hops[b] = hop(path, lep, way, rate, prog[a], prog[b], windows, beats, slots, terms.get('untagged') or {})
            except ValueError as exc:
                raise ValueError(f'hop {a} -> {b}: {exc}') from None
            if h['event_delay']:
                own[a] = max(h['event_delay']) + 2            # native_hwin_calendar: D <= RL - 2
    bits, at = BC.rl_field()
    ret, unfit = {}, []
    for i, s in enumerate(stages):
        need = (hops.get(s) or {}).get('required_RL') if i else 1
        sends = i + 1 < len(stages)
        if need is None or k2r is None or prog[s]['kit_min'] is None or (sends and not own[s]):
            ret[s] = dict(RL=None, KIT=None)
            continue
        kit = max(need - k2r, own[s] - k2r, prog[s]['kit_min'])
        ret[s] = dict(RL=kit + k2r, KIT=kit)
        if kit + k2r >= 1 << bits:
            unfit.append(f'{s}: RL {kit + k2r} exceeds the {bits} bits of {at}')
    return dict(schema=SCHEMA, lep_type=path['lep_type'], defines=path['defines'], windows=windows, beats=beats, hops=hops, returns=ret,
                not_known=sorted(miss), unfit=unfit, complete=not miss and not unfit)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for n in ('plan', 'calendar', 'terms'):
        ap.add_argument(n, type=Path)
    ap.add_argument('--out', type=Path)
    a = ap.parse_args(argv)
    try:
        r = compute(*(json.loads(p.read_text()) for p in (a.plan, a.calendar, a.terms)))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'MU_HOP_CALENDAR unusable input: {exc}', file=sys.stderr)
        return 2
    if a.out:
        a.out.write_text(json.dumps(r, indent=1) + '\n')
    n = sum(v['RL'] is not None for v in r['returns'].values())
    print(json.dumps(dict(stages=len(r['returns']), stages_with_RL=n, not_known=len(r['not_known']), first_not_known=r['not_known'][:6],
                          unfit=r['unfit'], complete=r['complete'])))
    return 0 if r['complete'] else 1


if __name__ == '__main__':
    sys.exit(main())
