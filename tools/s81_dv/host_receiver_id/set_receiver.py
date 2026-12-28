#!/usr/bin/env python3
"""Switch the host receiver of slice s_0N (lepw_mu t1) on in a COPY of the S81 die netlist.

set_receiver.py <die_j6_h8_gp1076.v> <new file>

The as-built netlist stays as it is (since 26 December with the service reset repaired, svc_rs/apply_service_reset.py): only an input with the known checksum is taken, the output must be a new file.
One instance changes: .HBC_ENABLE(0) -> .HBC_ENABLE(1), .HBC_ID_RECORD(1) on u_s_0N.  u_seqhost (HOSTB_ENABLE) is not touched.
"""
import hashlib
import re
import sys
from pathlib import Path

INPUT_SHA = "b58a7d8471c5ad3d66c19449fc6bfdf2145582fb806913b5ad6ed2057f46ae79"
MODULE = "ot_s81sl_slice_lepw_mab_hbc_prod_mu_72"
OLD, NEW = ".HBC_ENABLE(0)", ".HBC_ENABLE(1), .HBC_ID_RECORD(1)"


def switch(text):
    """Return the text with the receiver of u_s_0N on; ValueError unless exactly one such instance is there."""
    lines = text.split("\n")
    hit = [i for i, l in enumerate(lines) if re.match(rf"\s*{MODULE}\s*#\(", l) and re.search(r"\)\s*u_s_0N\s*\(", l)]
    if len(hit) != 1:
        raise ValueError(f"{len(hit)} instances u_s_0N of {MODULE}, expected 1")
    line = lines[hit[0]]
    if line.count(OLD) != 1 or "HBC_ID_RECORD" in line:
        raise ValueError(f"line {hit[0] + 1}: expected {OLD} once and no HBC_ID_RECORD")
    lines[hit[0]] = line.replace(OLD, NEW)
    return "\n".join(lines)


def main(src, dst, want=INPUT_SHA):
    raw = Path(src).read_bytes()
    got = hashlib.sha256(raw).hexdigest()
    if got != want:
        raise ValueError(f"{src}: sha256 {got}, expected {want}")
    out = switch(raw.decode()).encode()
    with open(dst, "xb") as f:  # refuses an existing file
        f.write(out)
    sha = hashlib.sha256(out).hexdigest()
    print(f"{sha}  {dst}")
    return sha


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    try:
        main(sys.argv[1], sys.argv[2])
    except (ValueError, OSError) as e:
        sys.exit(f"STOP: {e}")
