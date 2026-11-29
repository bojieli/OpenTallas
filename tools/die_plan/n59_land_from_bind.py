#!/usr/bin/env python3
"""P-N59-LAND-CONST-DRIFT: the native59 LAND_EDGES the die must bind, derived from a strict bind (QC-R3-N59 11-29).

LAND_EDGES = E5 rp_in + last ctl->VM relay D + FIXED_TAIL, with rp_in / relay D read bit-exactly from the bind by
qc_bind_consumer_ages.py --native-dr (trace_native59).  FIXED_TAIL = 6 is the QC-GLUE-IMAGES C1J-DERIVE constant (N59_LAND 532
= E5_RP_IN 501 + VM_RELAY_D 25 + 6): rp ctl/SRAM implementation edges after the RP input.  r002g3 bind: 501 + 25 + 6 = 532.
usage: n59_land_from_bind.py AGES.json [--expect N]   (AGES.json = qc_bind_consumer_ages.py BIND --native-dr --out ...)"""
import json
import sys

FIXED_TAIL = 6


def land_edges(ages):
    n = ages["native59"]
    return n["dr_from_native_core"]["E5"]["rp_in"] + n["last_ctl_to_vm_relay_d"] + FIXED_TAIL


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    d = json.load(open(a[0]))
    n = land_edges(d)
    print(n)
    if "--expect" in a and int(a[a.index("--expect") + 1]) != n:
        print(f"MISMATCH: bind derives {n}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
