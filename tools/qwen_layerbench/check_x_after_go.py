#!/usr/bin/env python3
"""Program-level order check of a lowered x-consumer schedule: does any x-operand word reach a slice's tap after that
op's go?  (QC-R3-RDBANK-VERIF 11-30; guard of OT_QC_HC_RDBANK, ot_qfd_xs_leaf HC_RDBANK.)

    check_x_after_go.py LOWERING.json [--slices 2,3,4,5] [--min-slack 1] [--fdn 1]

LOWERING.json: dv_lower_xhead.lower_layer output (or a composed layer carrying native_xhead_consumer.lowering).
Per consumer op and chain slice m (0 = dvs_W5):
  after    the last x word's tap edge is later than the go's tap edge (go_w5 + hr_arrival[m] + go_phase_delay[m] + fdn)
  slack    slack_go[m] = go - (last x + calibrated go_lag - hr_arrival): below --min-slack is a violation when given.
           The calibrated go_lag is for the flat leaf; the HC_RDBANK leaf samples one edge earlier, so the slices that
           carry it need slack >= 1 (--min-slack 1 --slices <those>).
Without --min-slack only 'after' is checked.  Exit 0 = no violation, 1 = violation, 2 = unusable input.
The calibrated go_lag is negative: the compiler places an x-bound go BEFORE the last x word, so 'after' is not empty by
construction and must be checked on the programme that is actually bound (transport included).
"""
import argparse
import json
import sys
from pathlib import Path


def lowering_of(d):
    return d.get('native_xhead_consumer', {}).get('lowering', d)


def check(low, slices=None, min_slack=None, fdn=1):
    """[violation dicts]; raises KeyError / ValueError on an unusable lowering"""
    hr = low['hr_arrival']
    cons = low['consumers']
    if not cons:
        raise ValueError('no consumers')
    bad = []
    for c in cons:
        for m in (range(len(hr)) if slices is None else slices):
            k = str(m) if str(m) in c['last_xt'] else m
            go = c['go_w5'] + hr[m] + c.get('go_phase_delay', [0] * len(hr))[m] + fdn
            gap = go - c['last_xt'][k]
            slack = c['slack_go'][k]
            if gap < 0:
                bad.append(dict(kind='after', matvec=c['matvec'], slice=m, go_minus_last_x=gap))
            if min_slack is not None and slack < min_slack:
                bad.append(dict(kind='slack', matvec=c['matvec'], slice=m, slack_go=slack))
    return bad


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('lowering')
    p.add_argument('--slices', help='comma list of chain slice indices (default all)')
    p.add_argument('--min-slack', type=int)
    p.add_argument('--fdn', type=int, default=1, help='edges from the compiler slice hr input to the tap hr pin')
    a = p.parse_args(argv)
    try:
        low = lowering_of(json.loads(Path(a.lowering).read_text()))
        sl = None if a.slices is None else [int(x) for x in a.slices.split(',')]
        bad = check(low, sl, a.min_slack, a.fdn)
    except (OSError, KeyError, ValueError, IndexError) as e:
        print(f'X_AFTER_GO ERROR {type(e).__name__}: {e}')
        return 2
    for v in bad:
        print('X_AFTER_GO VIOLATION', json.dumps(v))
    print(f'X_AFTER_GO {"FAIL" if bad else "PASS"} violations={len(bad)} consumers={len(low["consumers"])}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
