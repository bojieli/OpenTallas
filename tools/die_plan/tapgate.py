#!/usr/bin/env python3
"""tapgate.py tapodb.json --expect-taps N : verdict of the chain-db tap check (tapcheck_odb.py).
PASS only if  taps_found == N (N = the tap list of the PLAN/tree, not the taps the check happened to find)  AND  every tap is connected (bterm and instance
terminal on the same net) AND overlaps the terminal geometry  AND  no tap lacks its instance (no_instance == 0) or its terminal (no_such_terminal == 0)
AND no clock/landing/reset/start INPUT terminal of an instance sits on no net.  Missing/unreadable json or a missing --expect-taps = FAIL.
--allow-open-pin MASTER:PIN=N (repeatable) waives an INPUT terminal that sits on no net ONLY as an exact exception: master + pin name + the exact number of
instances (tapodb "open_pins"); any other number, any other pin of that master, or a json without "open_pins" fails.  A run that used an exception ends
`TAPGATE PASS_EXCEPTED` (exit code 3, never 0) and prints TAPGATE_NOT_COUNTABLE: the excepted cells are stand-ins and must be replaced before a countable run."""
import json, sys

RC_EXCEPTED = 3      # PASS_EXCEPTED is not a pass: a script that tests `rc == 0` (or `|| exit`) cannot take it for one


def verdict(d, expect, allow=None):
    allow = dict(allow or {}); bad = []; exc = []; taps = conn = ovl = noi = nost = 0   # exc: exception mismatches, listed FIRST (the printed list is cut at 60)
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
    if allow and "open_pins" not in d:
        exc.append("--allow-open-pin needs the open_pins record of tapcheck_odb (json has none): exceptions cannot be proved")
    opens = d.get("open_pins", {})
    excepted = {m for m, _ in allow}
    for (m, pin), n in sorted(allow.items()):
        got = opens.get(m, {}).get(pin, 0)
        if got != n:
            exc.append(f"exception {m}:{pin}: expected exactly {n} on no net, found {got}")
    for mn, c in d['unconnected'].items():
        if mn in excepted:
            rest = {p: v - allow.get((mn, p), 0) for p, v in opens.get(mn, {}).items()}
            for p, v in sorted(rest.items()):
                if v: bad.append(f"{mn}: pin {p} on no net {v} (not excepted)")
            if sum(v for k, v in c.items() if k.endswith('_on_no_net')) != sum(opens.get(mn, {}).values()):
                bad.append(f"{mn}: open_pins record disagrees with the *_on_no_net counts")
            continue
        for k, v in c.items():
            if k.endswith('_on_no_net') and v:
                bad.append(f'{mn}: {k} {v} of {c.get(k[:-len("_on_no_net")] + "_pins")}')
    for m in sorted(excepted - set(d['unconnected'])):
        exc.append(f"exception master {m} is not in the check at all")
    return exc + bad, taps, conn, ovl


def main(argv):
    expect = None; allow = {}
    if "--expect-taps" in argv:
        i = argv.index("--expect-taps"); expect = int(argv[i + 1]); argv = argv[:i] + argv[i + 2:]
    while "--allow-open-pin" in argv:
        i = argv.index("--allow-open-pin"); spec = argv[i + 1]; argv = argv[:i] + argv[i + 2:]
        try:
            mp, n = spec.rsplit("=", 1); m, pin = mp.split(":", 1); allow[(m, pin)] = int(n)
        except ValueError:
            print('TAPGATE FAIL bad --allow-open-pin', spec, '(want MASTER:PIN=N)'); return 1
    try:
        d = json.load(open(argv[1]))
    except Exception as e:
        print('TAPGATE FAIL unreadable', e); return 1
    bad, taps, conn, ovl = verdict(d, expect, allow)
    print(f'TAPGATE taps {taps} connected {conn} geometry_overlap {ovl} expected {expect}')
    [print('TAPGATE_BAD', b) for b in bad[:60]]
    ok = not bad and taps > 0
    notreal = sorted({m for k in ('taps', 'unconnected', 'open_pins') for m in (d.get(k) or {}) if 'NOTREAL' in m})   # stand-in masters (start_clk_anchor.py), wherever the db lists them: never countable
    if ok and (allow or notreal):
        [print(f'TAPGATE_EXCEPTION {m}:{p}={n}') for (m, p), n in sorted(allow.items())]
        [print(f'TAPGATE_NOTREAL_MASTER {m}') for m in notreal]
        print('TAPGATE_NOT_COUNTABLE excepted cells are stand-ins: replace them before a countable run')
        print('TAPGATE PASS_EXCEPTED'); return RC_EXCEPTED
    print('TAPGATE', 'PASS' if ok else 'FAIL'); return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
