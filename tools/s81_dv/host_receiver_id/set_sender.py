#!/usr/bin/env python3
"""Let seqhost of a COPY of the S81 die netlist take its host words from the ring (slice s_0N) instead of slice s_7N.

set_sender.py <die netlist> <new file> <sha256 of the die netlist>

Two lines change: u_seqhost gets .HOSTB_ENABLE(1), .select_hbe(1'b1) and the ports r_host / r_kd; the first station of the return
lane to s_0N takes those ports instead of a copy of the words for s_7N.  The rows of this netlist need the define
OT_S81_INBAND_HOST for seqhost.  Afterwards the direct host port of the block (f_host / f_ks from s_7N) is without function.
The receiver in s_0N is switched on by set_receiver.py.
"""
import hashlib
import re
import sys
from pathlib import Path

SEQHOST = [(".HOSTB_ENABLE(0)", ".HOSTB_ENABLE(1)"), (".select_hbe(1'b0)", ".select_hbe(1'b1)"),
           (".t_kd({w_ht_7N_src[130:77]})",
            ".t_kd({w_ht_7N_src[130:77]}), .r_host({w_hbc_reverse_l0_src[76:0]}), .r_kd({w_hbc_reverse_l0_src[130:77]})")]
RETURN = [("w_ht_7N_src[130:77], w_ht_7N_src[76:0]", "w_hbc_reverse_l0_src[130:77], w_hbc_reverse_l0_src[76:0]")]


def one(lines, pattern, what):
    hit = [i for i, l in enumerate(lines) if re.search(pattern, l)]
    if len(hit) != 1:
        raise ValueError(f"{len(hit)} x {what}, expected 1")
    return hit[0]


def edit(line, pairs, what):
    for old, new in pairs:
        if line.count(old) != 1:
            raise ValueError(f"{what}: expected {old} once, found {line.count(old)}")
        line = line.replace(old, new)
    return line


def switch(text):
    """Return the text with seqhost on the ring; ValueError unless both places look exactly as expected."""
    lines = text.split("\n")
    seq = one(lines, r"^\s*dsdv_hostb_seqhost_mux\s*#\(.*\)\s*u_seqhost\s*\(", "instance u_seqhost")
    ret = one(lines, r"\bst_hbc_reverse_l0_0\s*\(", "first station of the return lane")
    if ".r_host(" in lines[seq]:
        raise ValueError("u_seqhost has r_host already")
    # bits 0..130 of the source net must have no other driver or reader
    used = [i for i, l in enumerate(lines) if "w_hbc_reverse_l0_src" in l and not re.match(r"\s*wire\b", l)]
    if sorted(used) != sorted([seq, ret]):
        raise ValueError(f"w_hbc_reverse_l0_src is used in lines {[i + 1 for i in used]}, expected u_seqhost and the station only")
    if len(re.findall(r"w_hbc_reverse_l0_src", lines[seq])) != 1 or "w_hbc_reverse_l0_src[131:131]" not in lines[seq]:
        raise ValueError("u_seqhost: expected only bit 131 of w_hbc_reverse_l0_src")
    lines[seq] = edit(lines[seq], SEQHOST, "u_seqhost")
    lines[ret] = edit(lines[ret], RETURN, "return station")
    return "\n".join(lines)


def main(src, dst, want):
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
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    try:
        main(*sys.argv[1:])
    except (ValueError, OSError) as e:
        sys.exit(f"STOP: {e}")
