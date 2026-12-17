#!/usr/bin/env python3
"""Opt-in active-low service reset repair for the Dec 3 S81 J6/H8 die input.

Run on a private copy before fresh elaboration and binding. The input is
physical/die_plan/s81/bind/inputs/die_j6_h8_gp1076.v in the nonsvc_1203 bundle.
Choose a new output path. Do not reuse previously bound RTL or physical kits.

The exported die gives each service wrapper an inverter on the active-low
reset station. Its R=1 ot_hdc_v41x_kreg flops and dsfd_svc_pc interfaces both
expect active-low reset. A direct wire would drop named cells used by the
partition map. BUFx8 has identical A/Y ports and a non-inverting library model.
This tool is intentionally specific to this netlist and its service masters.
"""
import argparse
import hashlib
from pathlib import Path

SOURCE_SHA256 = "26efcbda541d50d1fe530cf70158fb64f23279d1367f0348807eb2e4093bfebb"
RESULT_SHA256 = "b58a7d8471c5ad3d66c19449fc6bfdf2145582fb806913b5ad6ed2057f46ae79"


def repair(source: Path, output: Path) -> None:
    data = source.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != SOURCE_SHA256:
        raise ValueError(f"unexpected input SHA256 {digest}, expected {SOURCE_SHA256}")

    for sid in range(16):
        name = f"rinv_rsv_{sid:02d}".encode()
        old = b"INVx2_ASAP7_75t_R " + name + b" ("
        new = b"BUFx8_ASAP7_75t_R " + name + b" ("
        if data.count(old) != 1:
            raise ValueError(f"expected one inverter for {name.decode()}")
        data = data.replace(old, new)
    if hashlib.sha256(data).hexdigest() != RESULT_SHA256:
        raise ValueError("unexpected output digest")
    with output.open("xb") as stream:
        stream.write(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        repair(args.source, args.output)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"{RESULT_SHA256}  {args.output}")
