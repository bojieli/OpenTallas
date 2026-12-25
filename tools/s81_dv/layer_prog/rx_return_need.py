#!/usr/bin/env python3
"""Smallest seqhost return latency RL a die plan needs, and the check of a program against it.

    rx_return_need.py PLAN --book BOOK.json [--rl N | --kit N --kit-to-return N] [--growth EARLIER_PLAN FINISHED_PLAN]

The lane depths are the plan's latency.lanes (the two mu_rt returns and the four mu_c lanes); BOOK carries the sending die's
start, event delay and turnaround (bound_ctl_lanes.rx_arrivals: no defaults).  RL is not free: it is the program's KIT issue
+ the fixed seqhost offset, so a short RL means a later KIT.
--growth: for a plan whose later steps still add cycles.  The margin is what those same steps added to the worst out + return
pair of an earlier trial (finished minus same step, not below 0).  A finished plan takes no margin: the calendar is static.
exit 0 the RL holds (or only the need was asked), 1 RL too small / too wide, 2 input missing"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from layer_prog import bound_ctl_lanes as BC  # noqa: E402

RL_BITS = 24        # payload of the CSR 0x15 boot word (seqhost_timing_1026/native_boot.py, dsdv_mu_hslot.crl)


def plan_ages(plan):
    lanes = (plan.get('latency') or {}).get('lanes') or {}
    miss = [k for k in BC.MU_LANES if type((lanes.get(k) or {}).get('cycles')) is not int]
    if miss:
        raise ValueError(f'plan latency.lanes lacks {miss}')
    return {k: lanes[k]['cycles'] for k in BC.MU_LANES}


def lane_part(mu_t):
    """longest out + return over every (sending, returning) pair of end LPs"""
    return max(a['out'] + b['ret'] for a in mu_t.values() for b in mu_t.values() if 'ret' in b)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('plan')
    ap.add_argument('--book')
    g = ap.add_mutually_exclusive_group()
    g.add_argument('--rl', type=int)
    g.add_argument('--kit', type=int)
    ap.add_argument('--kit-to-return', type=int, help='RL - KIT issue of the bound seqhost (timing receipt '
                                                      'f_ks_pin_event_plus_kit_issue_to_t_kd - 1); needed with --kit')
    ap.add_argument('--growth', nargs=2, metavar=('EARLIER_PLAN', 'FINISHED_PLAN'))
    a = ap.parse_args(argv)
    if (a.kit is None) != (a.kit_to_return is None):
        ap.error('--kit and --kit-to-return go together')
    try:
        read = lambda p: BC.mu_transport(plan_ages(json.loads(Path(p).read_text())))
        mu = read(a.plan)
        rec = dict(lanes=mu, longest_out_plus_return=lane_part(mu))
        margin = max(0, lane_part(read(a.growth[1])) - lane_part(read(a.growth[0]))) if a.growth else 0
        if not a.book:
            raise ValueError('--book missing: sender start, event delay and turnaround have no default')
        need = BC.required_return_latency(mu, json.loads(Path(a.book).read_text())) + margin
    except (ValueError, OSError) as exc:
        if 'rec' in locals():
            print(json.dumps(rec))
        print(f'RX_RETURN_NEED INPUT MISSING: {exc}', file=sys.stderr)
        return 2
    rl = a.rl if a.kit is None else a.kit + a.kit_to_return
    ok = need < 1 << RL_BITS and (rl is None or need <= rl < 1 << RL_BITS)
    rec.update(margin=margin, required_RL=need, program_RL=rl, verdict='PASS' if ok else 'FAIL')
    if rl is not None and rl < need:
        rec['KIT_later_by'] = need - rl
    print(json.dumps(rec))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
