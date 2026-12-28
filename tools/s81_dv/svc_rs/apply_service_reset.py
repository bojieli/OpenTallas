#!/usr/bin/env python3
"""Active-low service reset repair for the known S81 J6/H8 die inputs (PINS).

Run on a private copy before fresh elaboration and binding. The inputs are the
as-built netlist before 26 December (its repaired form is what
physical/die_plan/s81/bind/asbuilt/die_j6_h8_gp1076.v holds now) and the form
with the host receiver of s_0N on that plan t291b was elaborated from.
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

# sha256 of an input -> sha256 of its repaired form
PINS = {
    # die_j6_h8_gp1076.v as built, up to 26 December
    "26efcbda541d50d1fe530cf70158fb64f23279d1367f0348807eb2e4093bfebb": "b58a7d8471c5ad3d66c19449fc6bfdf2145582fb806913b5ad6ed2057f46ae79",
    # die_j6_h8_gp1076_hbcid_sw5S3_4N3.v, the source of plan t291b (ff0b5160406a)
    "cfdf73e6d28f8de365f8d779a31b2e38ab2217965ab12d3bd3a81553a59e21ec": "3799670028f89a3072ba495273dc32eb9e7027a811988e71ac3a6621ad2101a3",
}


def repair(source: Path, output: Path) -> str:
    data = source.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest in PINS.values():
        raise ValueError(f"input {digest} is repaired already")
    if digest not in PINS:
        raise ValueError(f"unexpected input SHA256 {digest}, expected one of {', '.join(PINS)}")

    for sid in range(16):
        name = f"rinv_rsv_{sid:02d}".encode()
        old = b"INVx2_ASAP7_75t_R " + name + b" ("
        new = b"BUFx8_ASAP7_75t_R " + name + b" ("
        if data.count(old) != 1:
            raise ValueError(f"expected one inverter for {name.decode()}")
        data = data.replace(old, new)
    if hashlib.sha256(data).hexdigest() != PINS[digest]:
        raise ValueError("unexpected output digest")
    with output.open("xb") as stream:
        stream.write(data)
    return PINS[digest]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        result = repair(args.source, args.output)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"{result}  {args.output}")
