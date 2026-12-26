#!/usr/bin/env python3
"""Hard gate of a die clock build: the measured tap window of every block type against the window its kit was built with.

    tapwin_check.py --plan PLAN.json --measured WIN.json [--measured ...] [--kit-sdc TYPE=constraint.sdc ...] [--out REPORT.json]

measured   die_sta_related.py --kit-window-out: {per_port_ps: {type: {port: ps}}}; several files merge to the worst value
built with the kit's own constraint.sdc when given (set_clock_latency -source -early on the tap ports), else the plan the
           kit was made from: clock.tap_window per_port_ps, then per_type_ps, then window_ps
Red (exit 1): a port measured above its built window, or a multi-tap type / port without a measurement.  Exit 2: unusable input.
A single-tap type has no pair and needs no window; early core taps (clk_c<k>) are judged like the other ports from the plan and
left to the kit's own core-tap check with --kit-sdc (their latency line also carries the core insertion)."""
import argparse
import json
import math
import re
import sys
from pathlib import Path

EARLY = re.compile(r'^\s*set_clock_latency\s+-source\s+-early\s+-clock\s+\S+\s+(-?[\d.]+)\s+\[get_ports\s+\{?([^}\]]+)\}?\]', re.M)


def sdc_windows(text):
    out = {}
    for v, ports in EARLY.findall(text):
        for p in ports.split():
            if not p.startswith('clk_c'):
                out[p] = -float(v)                      # the last line of a port is the one the tool keeps
    if not out:
        raise ValueError('no per-port set_clock_latency -source -early line')
    return out


def built_window(tw, tn, port):
    for v in ((tw.get('per_port_ps') or {}).get(tn, {}).get(port), (tw.get('per_type_ps') or {}).get(tn), tw.get('window_ps')):
        if v is not None:
            return float(v)
    return None


def check(plan, measured, sdc=None, tol=1e-6):
    """-> [(type, port, measured or None, built or None, reason)], number of types compared"""
    tw, sdc = (plan.get('clock') or {}).get('tap_window') or {}, sdc or {}
    red, types = [], sorted({p['type'] for p in plan['partitions']})
    for tn in types:
        m, b = measured.get(tn), sdc.get(tn)
        if m is None:
            red.append((tn, '*', None, None, 'type not measured'))
            continue
        if b is not None:
            m = {p: v for p, v in m.items() if not p.startswith('clk_c')}
            red += [(tn, p, None, b[p], 'port not measured') for p in sorted(set(b) - set(m))]
        elif (tw.get('per_port_ps') or {}).get(tn):
            red += [(tn, p, None, float(v), 'port not measured') for p, v in sorted(tw['per_port_ps'][tn].items()) if p not in m]
        for p, v in sorted(m.items()):
            w = b.get(p) if b is not None else built_window(tw, tn, p)
            if len(m) > 1 and w is None:
                red.append((tn, p, v, None, 'kit has no window for this port'))
            elif len(m) > 1 and v > w + tol:
                red.append((tn, p, v, w, 'measured above the built window'))
    return red, len(types)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--plan', required=True)
    ap.add_argument('--measured', action='append', required=True)
    ap.add_argument('--kit-sdc', action='append', default=[])
    ap.add_argument('--out')
    a = ap.parse_args(argv)
    try:
        plan, meas = json.loads(Path(a.plan).read_text()), {}
        for f in a.measured:
            for tn, ports in json.loads(Path(f).read_text())['per_port_ps'].items():
                for p, v in ports.items():
                    if not math.isfinite(float(v)):
                        raise ValueError(f'{f}: {tn} {p} is {v}')
                    meas.setdefault(tn, {})[p] = max(meas.get(tn, {}).get(p, float('-inf')), float(v))
        sdc = {}
        for x in a.kit_sdc:
            tn, _, f = x.partition('=')
            sdc[tn] = sdc_windows(Path(f).read_text())
        red, n = check(plan, meas, sdc)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'TAPWIN unusable input: {exc!r}', file=sys.stderr)
        return 2
    for tn, p, v, w, why in red:
        print(f'TAPWIN RED {tn} {p}: {why} (measured {v}, built {w})')
    print(f"TAPWIN {'RED' if red else 'PASS'}: {n} types, {len({r[0] for r in red})} red, {len(red)} findings")
    if a.out:
        keys = ('type', 'port', 'measured_ps', 'built_ps', 'reason')
        Path(a.out).write_text(json.dumps(dict(passed=not red, types=n, findings=[dict(zip(keys, r)) for r in red]), indent=1) + '\n')
    return 1 if red else 0


if __name__ == '__main__':
    sys.exit(main())
