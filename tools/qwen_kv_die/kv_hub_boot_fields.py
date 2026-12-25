#!/usr/bin/env python3
"""KV-HG 2026-12-25: the lane values of hub_C in the unused bits of boot image 10 (rtl/qwen_sys/kv_hubboot_20261225/).

One table for the RTL limits, the boot image and the bench.  Field i sits in image word i // 2, data[51:40] (even i) or
data[63:52] (odd i): value 10 bit (two's complement where signed), bit 10 = present, bit 11 = odd parity over bits 10..0.
The 95 data words of image 10 have 190 fields; fields above len(FIELDS) are the reserve and must be 0.

    kv_hub_boot_fields.py --list              the table
    kv_hub_boot_fields.py --svh OUT           the parameters FMIN / FMAX / FSGN / NF for qkd_kv_hub_boot_ext
    kv_hub_boot_fields.py --values V.json     check a value file {name: integer} (every field, nothing else) and print the words
"""
import argparse
import json
import sys

STACKS = ('WS', 'WN', 'ES', 'EN')          # port i = 4 * stack + k, as qkd_kv_die_cfg_a
WORDS = 95                                  # image-10 words before the seal


def _table():
    t = []
    for name, lo, hi in (('FIRST_INPUT_AGE', 1, 511), ('TRUNK_D', 1, 511), ('FLAG_D', 1, 511), ('JOIN_GO', 2, 7)):
        t += [(f'{name}.pair{p}', lo, hi) for p in (0, 1)]
    t += [(f'AP_OFS.{s}', -128, 127) for s in STACKS] + [('FR_OFS', -128, 127)]      # qkd_ahub strap_ofs_ap byte s, strap_ofs_fr
    t += [(f'RH_PAD.pair{p}.{n}', 0, 63) for p in (0, 1) for n in ('a0', 'a1', 'b0', 'b1')]
    t += [(f'E_LEAD.{s}_{k}', 0, 127) for s in STACKS for k in range(4)]
    t += [(f'RET_PAD.{s}_{k}', 0, 63) for s in STACKS for k in range(4)]
    return tuple(t)


FIELDS = _table()


def encode(v):
    a = (v & 0x3FF) | 0x400
    return a | ((bin(a).count('1') + 1) % 2) << 11


def pack(values):
    """{name: value} -> the 95 upper parts (24 bit); fail closed on a missing, unknown or out-of-range field"""
    names = [f[0] for f in FIELDS]
    if set(values) != set(names):
        raise ValueError(f'hub_C boot fields: missing {sorted(set(names) - set(values))}, unknown {sorted(set(values) - set(names))}')
    up = [0] * WORDS
    for i, (n, lo, hi) in enumerate(FIELDS):
        v = values[n]
        if type(v) is not int or not lo <= v <= hi:
            raise ValueError(f'hub_C boot field {n} = {v!r} not in {lo}..{hi}')
        up[i // 2] |= encode(v) << (12 * (i % 2))
    return up


def merge(words, values):
    """image 10 (95 words + seal, upper bits free) with the hub_C fields"""
    if len(words) != WORDS + 1 or any(w >> 40 for w in words[:-1]):
        raise ValueError('hub_C boot fields: image 10 must have 95 words with data[63:40] = 0 and the seal')
    return [w | u << 40 for w, u in zip(words, pack(values))] + [words[-1]]


def svh():
    n = len(FIELDS)
    lo = sum((f[1] & 0x3FF) << (10 * i) for i, f in enumerate(FIELDS))
    hi = sum((f[2] & 0x3FF) << (10 * i) for i, f in enumerate(FIELDS))
    sg = sum((f[1] < 0) << i for i, f in enumerate(FIELDS))
    out = ['// written by tools/qwen_kv_die/kv_hub_boot_fields.py --svh: do not edit', f'localparam integer KVHB_NF = {n};',
           f"localparam [{10 * n - 1}:0] KVHB_MIN = {10 * n}'h{lo:x};", f"localparam [{10 * n - 1}:0] KVHB_MAX = {10 * n}'h{hi:x};",
           f"localparam [{n - 1}:0] KVHB_SGN = {n}'h{sg:x};"]
    out += [f'localparam integer KVHB_{f[0].replace(".", "_")} = {i};' for i, f in enumerate(FIELDS)]
    return '\n'.join(out) + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--svh')
    ap.add_argument('--values')
    a = ap.parse_args()
    if a.list:
        for i, (n, lo, hi) in enumerate(FIELDS):
            print(f'{i:3d}  word {i // 2:2d} bits {"63:52" if i % 2 else "51:40"}  {n:24s} {lo}..{hi}')
        print(f'{len(FIELDS)} fields used, {2 * WORDS - len(FIELDS)} free')
    if a.svh:
        open(a.svh, 'w').write(svh())
    if a.values:
        for i, u in enumerate(pack(json.load(open(a.values)))):
            print(f'{i:2d} {u:06x}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
