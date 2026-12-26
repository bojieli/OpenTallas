#!/usr/bin/env python3
"""KV-HG 2026-12-25: JOIN_GO of both pair control tiles in a bound KV die netlist (.v or .v.gz).

    kv_join_go_check.py NETLIST [--values HUB_VALUES.json] [--depth N]

The go of the joins has to come JOIN_GO >= 1 + depth cycles after the JOIN state, depth = registers of the slowest bank sum
(command lane + sum lane ts0..ts3) more than the go lane has.  With a smaller value the join adds the previous sum and no fault
rises.  Routed pv types have depth 2 (v2n, v5ne, v6ne and the types with bind delays), so --depth is 2 unless a deeper one is
given; there is no way to ask for less.  Exit 1 = refused.
  control tile tbf / tbfw / tbf_p   the parameter JOIN_GO has to be written at the instance (its default is 2)
  control tile tbfl                 cfg_join has to be the boot field JOIN_GO of its own pair, and --values has to hold the value
"""
import argparse
import gzip
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_hub_boot_fields as F  # noqa: E402

DEPTH = 2


def check(text, values=None, depth=DEPTH):
    err, seen = [], {}
    need = 1 + max(depth, DEPTH)
    index = {n: i for i, (n, _, _) in enumerate(F.FIELDS)}
    for p in (0, 1):
        name = f'pvw_{p}__u_ctl'
        m = re.findall(r'^\s*(ot_qwen_tp8_pv_wide_ctl_\w+)\s*(#\s*\((?:[^()]|\([^()]*\))*\))?\s*' + name + r'\s*\((.*?)\)\s*;', text, re.M | re.S)
        if len(m) != 1:
            err.append(f'{name}: {len(m)} instances found, 1 expected')
            continue
        cell, par, pins = m[0]
        if cell.endswith('tbfl'):
            i = index[f'JOIN_GO.pair{p}']
            net = re.search(r'\.cfg_join\(([^()]*)\)', pins)
            want = f'n_kvhb_f[{10 * i + 3}:{10 * i}]'
            if not net or net[1].replace(' ', '') != want:
                err.append(f'{name}: cfg_join is {net[1] if net else "open"}, expected the boot field {want}')
                continue
            if values is None:
                err.append(f'{name}: JOIN_GO is a boot value, no value file given')
                continue
            v, src = values.get(f'JOIN_GO.pair{p}'), 'boot value'
        else:
            q = re.search(r'\.JOIN_GO\((\d+)\)', par or '')
            v, src = (int(q[1]), 'parameter') if q else (None, 'parameter')
            if q is None:
                err.append(f'{name} ({cell}): JOIN_GO is not set, the default 2 applies, at least {need} needed')
                continue
        seen[p] = (v, src)
        if type(v) is not int or v < need:
            err.append(f'{name} ({cell}): JOIN_GO {v} ({src}) with bank sums of depth {need - 1}, at least {need} needed')
    return err, seen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('netlist')
    ap.add_argument('--values')
    ap.add_argument('--depth', type=int, default=DEPTH)
    a = ap.parse_args()
    raw = Path(a.netlist).read_bytes()
    text = (gzip.decompress(raw) if raw[:2] == b'\x1f\x8b' else raw).decode()
    v = None
    if a.values:
        v = json.loads(Path(a.values).read_text())
        v = v.get('values', v)
    err, seen = check(text, v, a.depth)
    for p, (x, src) in sorted(seen.items()):
        print(f'JOIN_GO pair {p}: {x} ({src})')
    for e in err:
        print('REFUSED', e)
    print('JOIN_GO', 'FAIL' if err else 'PASS')
    return 1 if err else 0


if __name__ == '__main__':
    sys.exit(main())
