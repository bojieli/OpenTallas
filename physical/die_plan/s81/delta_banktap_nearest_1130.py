#!/usr/bin/env python3
"""S81-OWN-ENG 11-30, class C-BANKTAP-INDEX (eng__t1 half): reset.bank_taps nearest-tap delta.

The C-ISTATION-ORDER rows reversed the core-launched chains xtier_o0 / xtier_o1, renumbering u_ist_<bus>_<k>; reset.bank_taps
still named the old taps (legs to 739 um) and swapping the indices still leaves 2 legs over 405 um.  Every internal-station
sink of a listed bus moves to the nearest tap that ALREADY has a bank_taps row (so the bound reset tree is unchanged in depth:
0 cycles, 0 flops), at most LEAF_MAX bank sinks per tap.  Only partition_types[T].reset.bank_taps changes.

usage: delta_banktap_nearest_1130.py PLAN OPS_OUT [NEWPLAN_OUT]     then apply_ops.py PLAN OPS_OUT NEWPLAN
Run only on a plan whose rows are already launch-first (FormG2 HP or later)."""
import copy
import hashlib
import json
import re
import sys

BUSES = {'eng__t1': ('xtier_o0', 'xtier_o1')}
REACH, LEAF_MAX = 405.0, 32


def main():
    raw = open(sys.argv[1], 'rb').read()
    d = json.loads(raw)
    ops = []
    for tn, buses in BUSES.items():
        pt = d['partition_types'][tn]
        st = {f"u_ist_{e['conn'][4:]}_{k}": r for e in pt['internal_stations']
              if str(e.get('conn', '')).startswith('bus:') for k, r in enumerate(e['regs_um'])}
        taps, rows = pt['clock']['taps'], pt['reset']['bank_taps']
        new = copy.deepcopy(rows)
        used = sorted({r['tap'] for r in rows})

        def leg(t, s):
            return abs(taps[t]['xy'][0] - st[s][0]) + abs(taps[t]['xy'][1] - st[s][1])

        moved = [s for r in rows for s in r['sinks'] if re.sub(r'^u_ist_|_\d+$', '', s) in buses]
        assert moved, tn + ': no sink on the listed buses'
        for r in new:
            r['sinks'] = [s for s in r['sinks'] if s not in moved]
        for s in sorted(moved):
            for t in sorted(used, key=lambda t: (leg(t, s), t)):
                r = next(r for r in new if r['tap'] == t)
                if len(r['sinks']) < LEAF_MAX:
                    r['sinks'] = sorted(r['sinks'] + [s])
                    print(tn, s, 'tap', t, 'leg %.1f um' % leg(t, s))
                    break
        new = [r for r in new if r['sinks']]
        assert sorted(s for r in rows for s in r['sinks']) == sorted(s for r in new for s in r['sinks'])
        for name, rr in (('before', rows), ('after', new)):
            legs = [leg(r['tap'], s) for r in rr for s in r['sinks'] if s in st]
            print(tn, name, 'station legs', len(legs), 'max %.1f' % max(legs), '>405', sum(x > REACH for x in legs))
        assert all(leg(r['tap'], s) <= REACH for r in new for s in r['sinks'] if s in st)
        ops.append({"op": "replace", "path": f"/partition_types/{tn}/reset/bank_taps", "old": rows, "value": new})
        pt['reset']['bank_taps'] = new
    json.dump({"row": "S81-OWN-ENG-banktap-nearest", "class": "C-BANKTAP-INDEX", "base_plan_sha256": hashlib.sha256(raw).hexdigest(),
               "cycles": 0, "ops": ops}, open(sys.argv[2], 'w'), indent=1)
    if len(sys.argv) > 3:
        json.dump(d, open(sys.argv[3], 'w'))


if __name__ == '__main__':
    main()
