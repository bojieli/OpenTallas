#!/usr/bin/env python3
"""Smallest seqhost return latency RL that the lanes of a die plan need.

    rx_return_need.py PLAN [--book BOOK.json] [--rl N | --kit N --kit-to-return N]

RL is an output of the program compiler (KIT issue + fixed seqhost offset), not a plan constant.  This prints what the lanes
need: depths from the plan's latency.lanes, sender start / event delay / turnaround from BOOK (bound_ctl_lanes.rx_arrivals).
Terms nobody supplied are listed as not_known, never defaulted.  A program RL below the need is an advisory.
exit 0 printed (also with advisories or unknown terms), 1 the needed RL does not fit the RTL boot register, 2 unusable plan"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from layer_prog import bound_ctl_lanes as BC  # noqa: E402


def plan_ages(plan):
    lanes = (plan.get('latency') or {}).get('lanes') or {}
    miss = [k for k in BC.MU_LANES if type((lanes.get(k) or {}).get('cycles')) is not int]
    if miss:
        raise ValueError(f'plan latency.lanes lacks {miss}')
    return {k: lanes[k]['cycles'] for k in BC.MU_LANES}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('plan')
    ap.add_argument('--book')
    g = ap.add_mutually_exclusive_group()
    g.add_argument('--rl', type=int)
    g.add_argument('--kit', type=int)
    ap.add_argument('--kit-to-return', type=int, help='RL - KIT issue of the bound seqhost (timing receipt '
                                                      'f_ks_pin_event_plus_kit_issue_to_t_kd - 1); needed with --kit')
    a = ap.parse_args(argv)
    if (a.kit is None) != (a.kit_to_return is None):
        ap.error('--kit and --kit-to-return go together')
    try:
        plan = json.loads(Path(a.plan).read_text())
        BC.query_relay_cycles(plan)                      # stops when OT_S81SL_LEP_RXQ1 is on and its relay cycle is not booked
        mu = BC.mu_transport(plan_ages(plan))
        book = json.loads(Path(a.book).read_text()) if a.book else None
        r = BC.judge_return_latency(mu, book, a.rl if a.kit is None else a.kit + a.kit_to_return)
    except (ValueError, OSError) as exc:
        print(f'RX_RETURN_NEED unusable input: {exc}', file=sys.stderr)
        return 2
    longest = max(s['out'] + t['ret'] for s in mu.values() for t in mu.values() if 'ret' in t)
    print(json.dumps(dict(r, lanes=mu, longest_out_plus_return=longest)))
    return 1 if r['fits'] is False else 0


if __name__ == '__main__':
    sys.exit(main())
