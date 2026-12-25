#!/usr/bin/env python3
"""flop_fingerprint: count sequential cells in a gate-level Verilog netlist (6_final.v): the fingerprint of the RTL a database was built from
(QC-STAGE R29: stale su_lane_w builds have 48,052 flops, the die RTL 36,826 / 36,905).   flop_fingerprint.py netlist.v [--expect N --tol 0.005]"""
import argparse
import re
import sys

SEQ = re.compile(r"^\s*(?:DFF|DLL|DHL|SDF|ICG|DFFASRHQN|DFFHQ|DFFLQ)\w*\s", re.M)


def count(text):
    return len(SEQ.findall(text))


def matches(n, expect, tol=0.005):
    return expect > 0 and abs(n - expect) <= tol * expect


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("netlist")
    ap.add_argument("--expect", type=int)
    ap.add_argument("--tol", type=float, default=0.005)
    a = ap.parse_args(argv)
    n = count(open(a.netlist, errors="replace").read())
    print(n)
    return 0 if a.expect is None or matches(n, a.expect, a.tol) else 1


if __name__ == "__main__":
    sys.exit(main())
