#!/usr/bin/env python3
"""Tag window offsets D and return latency RL of seqhost, computed from the lanes of a die plan.

    mu_boot_plan.py PLAN PROGRAM.json [--out CONFIG.json]

The seqhost opens a tag window at an end slice with mu_c; the ring word the window belongs to comes from the hub over another
lane.  Both lanes change length with every plan, and a window that comes late tags ring words wrongly without a fault.  So D
is computed here from the plan's lane cycles and is never typed in.

Edges are counted from the KS sampling edge of the user.  mu_c is visible at the seqhost pin after edge D + 1
(native_hwin_calendar), at the end slice mu lane cycles later; a ring word that is visible at the hub pin after edge B is
visible at the end slice ro lane cycles later.  With LEAD edges between the two
    D = B + ro - mu - 1 - LEAD.
PROGRAM (schema opentallas.s81.mu_boot_program.v1) says what the token program knows and the plan does not:
    slot_gaps, kit_issue, kit_to_return, lead (default 4, at least 2),
    windows [{endpoint, first_beat, ab, land, source}]  first_beat = B of the window's first ring word
    rx_book  optional, bound_ctl_lanes.rx_arrivals; without it RL is not checked and that is reported
Up to 8 windows; unused event rows become replay rows without the replay bit, which drive nothing.
The result is the config of seqhost_timing_1026/native_boot.compile_boot plus the lane cycles it was made from."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from layer_prog import bound_ctl_lanes as BC  # noqa: E402
from layer_prog.native_hwin_calendar import ENDPOINTS  # noqa: E402

SCHEMA = 'opentallas.s81.mu_boot_program.v1'
MIN_LEAD, LEAD, ROWS = 2, 4, 8


def lane(plan, name):
    c = (((plan.get('latency') or {}).get('lanes') or {}).get(name) or {}).get('cycles')
    if type(c) is not int or c < 1:
        raise ValueError(f'plan latency.lanes has no cycles for {name}')
    return c


def ages(plan, endpoint):
    """(mu_c lane, ring word lane, torn) of one end slice.  The word is complete when the later of its two lanes (data, last bit)
    is through; torn = they differ, which a register in the receiving end slice has to even out"""
    mu = lane(plan, f'unit__seqhost__{endpoint}_LP')
    kd, last = lane(plan, f'kd_{endpoint}'), lane(plan, f'lepf__{endpoint}_C__{endpoint}_LP')
    return mu, max(kd, last), kd != last


def integer(v, name, lo=0):
    if type(v) is not int or v < lo:
        raise ValueError(f'{name}: integer of at least {lo} required')
    return v


def compute(plan, prog):
    if prog.get('schema') != SCHEMA:
        raise ValueError(f'program of schema {SCHEMA} required')
    gaps = [integer(g, 'slot gap', 1) for g in prog['slot_gaps']]
    slots = 47 if len(gaps) == 1 else len(gaps)
    lead = integer(prog.get('lead', LEAD), 'lead', MIN_LEAD)
    rl = integer(prog['kit_issue'], 'kit_issue') + integer(prog['kit_to_return'], 'kit_to_return', 1) - 1
    if not 1 <= len(prog['windows']) <= ROWS:
        raise ValueError(f'1 to {ROWS} windows required')
    rows, used = [], {}
    for i, w in enumerate(prog['windows']):
        ep = w['endpoint']
        if ep not in ENDPOINTS:
            raise ValueError(f'window {i}: end slice {ep!r} has no mu_c')
        if not str(w.get('source') or '').strip():
            raise ValueError(f'window {i}: source of first_beat missing')
        mu, ro, _ = used.setdefault(ep, ages(plan, ep))
        d = integer(w['first_beat'], f'window {i} first_beat') + ro - mu - 1 - lead
        if not slots + 2 <= d <= rl - 2:
            raise ValueError(f'window {i} at {ep}: D {d} outside {slots + 2} .. {rl - 2} (lanes mu_c {mu}, ring word {ro})')
        a = dict(ab=integer(w['ab'], 'ab'), land=integer(w['land'], 'land'))
        rows.append(dict(kind=0, endpoint=ENDPOINTS.index(ep), delay=d, attributes=[a] * slots))
    while len(rows) < ROWS:
        rows.append(dict(kind=1, endpoint=ENDPOINTS.index('s_0N'), delay=slots + 2, attributes=[dict(ab=0, land=0)] * slots))
    notes = [f'{ep}: ring word is torn in the plan, the later lane ({v[1]}) counts' for ep, v in used.items() if v[2]]
    if prog.get('rx_book') is None:
        notes.append('RL not checked against the return lanes: no rx_book')
    else:
        need = BC.required_return_latency(BC.mu_transport({k: lane(plan, k) for k in BC.MU_LANES}), prog['rx_book'])
        if rl < need:
            raise ValueError(f'RL {rl} below {need}, the last mu_rt would find no start entry')
    return dict(schema='opentallas.s81.seqhost_native_boot.v1', slot_gaps=gaps, kit_issue=prog['kit_issue'],
                return_latency=rl, events=rows), dict(lanes={ep: dict(mu_c=m, ring_word=r) for ep, (m, r, _) in used.items()},
                                                      lead=lead, notes=notes)


def check(plan, config, prog):
    """list of windows of a finished config that do not hold on this plan (for a boot table made on another plan)"""
    bad = []
    wins = [e for e in config['events'] if e['kind'] == 0]
    if len(wins) != len(prog['windows']):
        return [f'{len(wins)} windows in the table, {len(prog["windows"])} in the program']
    for i, (e, w) in enumerate(zip(wins, prog['windows'])):
        ep = ENDPOINTS[e['endpoint']]
        if ep != w['endpoint']:
            bad.append(f'window {i}: at {ep}, the program sends at {w["endpoint"]}')
            continue
        mu, ro, _ = ages(plan, ep)
        lead = w['first_beat'] + ro - (e['delay'] + 1 + mu)
        if lead < MIN_LEAD:
            bad.append(f'window {i} at {ep}: mu_c {lead} edges before the first ring word, at least {MIN_LEAD} needed')
    return bad


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('plan', type=Path)
    ap.add_argument('program', type=Path)
    ap.add_argument('--out', type=Path)
    ap.add_argument('--check', type=Path, help='finished config: only test whether it still holds on PLAN')
    a = ap.parse_args(argv)
    raw = a.plan.read_bytes()
    plan, prog = json.loads(raw), json.loads(a.program.read_text())
    try:
        if a.check:
            bad = check(plan, json.loads(a.check.read_text()), prog)
            print('\n'.join(bad) or 'all windows hold')
            return 1 if bad else 0
        config, info = compute(plan, prog)
    except (ValueError, KeyError) as exc:
        print(f'REFUSED: {exc}', file=sys.stderr)
        return 2
    config['made_from'] = dict(info, plan_sha256=hashlib.sha256(raw).hexdigest())
    if a.out:
        a.out.write_text(json.dumps(config, indent=1) + '\n')
    print(json.dumps(dict(config['made_from'], return_latency=config['return_latency'],
                          D=[e['delay'] for e in config['events'] if e['kind'] == 0]), indent=1))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
