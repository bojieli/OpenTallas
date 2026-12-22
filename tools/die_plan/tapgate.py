#!/usr/bin/env python3
"""tapgate.py tapodb.json --expect-taps N : verdict of the chain-db tap check (tapcheck_odb.py).
PASS only if  taps_found == N (N = the tap list of the PLAN/tree, not the taps the check happened to find)  AND  every tap is connected (bterm and instance
terminal on the same net) AND overlaps the terminal geometry  AND  no tap lacks its instance (no_instance == 0) or its terminal (no_such_terminal == 0)
AND no clock/landing/reset/start INPUT terminal of an instance sits on no net.  Missing/unreadable json or a missing --expect-taps = FAIL."""
import json, sys


def verdict(d, expect):
    bad = []; taps = conn = ovl = noi = nost = 0
    for mn, c in d['taps'].items():
        taps += c.get('taps', 0); conn += c.get('connected_same_net', 0); ovl += c.get('geom_overlap', 0)
        noi += c.get('no_instance', 0); nost += c.get('no_such_terminal', 0)
        if c.get('taps', 0) != c.get('connected_same_net', 0) or c.get('taps', 0) != c.get('geom_overlap', 0):
            bad.append(f"{mn}: taps {c.get('taps',0)} connected {c.get('connected_same_net',0)} overlap {c.get('geom_overlap',0)}")
    if noi or nost:
        bad.append(f"taps without instance {noi}, without such terminal {nost}")
    if expect is None:
        bad.append("no --expect-taps: the denominator must be the plan's tap list")
    elif taps + noi + nost != expect or taps != expect:
        bad.append(f"tap count: plan {expect}, found with instance and terminal {taps} (+{noi} no instance, +{nost} no terminal)")
    for mn, c in d['unconnected'].items():
        for k, v in c.items():
            if k.endswith('_on_no_net') and v:
                bad.append(f'{mn}: {k} {v} of {c.get(k[:-len("_on_no_net")] + "_pins")}')
    return bad, taps, conn, ovl


def main(argv):
    expect = None
    if "--expect-taps" in argv:
        i = argv.index("--expect-taps"); expect = int(argv[i + 1]); argv = argv[:i] + argv[i + 2:]
    try:
        d = json.load(open(argv[1]))
    except Exception as e:
        print('TAPGATE FAIL unreadable', e); return 1
    bad, taps, conn, ovl = verdict(d, expect)
    print(f'TAPGATE taps {taps} connected {conn} geometry_overlap {ovl} expected {expect}')
    [print('TAPGATE_BAD', b) for b in bad[:60]]
    ok = not bad and taps > 0
    print('TAPGATE', 'PASS' if ok else 'FAIL'); return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
