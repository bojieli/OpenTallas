#!/usr/bin/env python3
"""Emitted QC part RTL: no package signal may end in the constant bump model, and the die rank must come from die inputs.

check_rank_bumps.py FILE.sv [...]      exit 0 = PASS, 1 = FAIL
Run it on the RTL of every fresh coll_core bind.  qfd_sigbump drives a constant 0; behind bump_pkg_s0, bump_pkg_s1 and
bump_die_ps that makes every die rank 0.  delta_rank_pads_1226.py prevents it (row and as-built rule).  A coll_core that fails
here may be built as a trial, but it must not count.
"""
import re
import sys
from pathlib import Path

RANK = ("bump_pkg_s0", "bump_pkg_s1", "bump_die_ps")
INST = re.compile(r"^\s*(qfd_sigbump(?:_input)?)\b\s*(?:#\s*\(.*?\)\s*)?(\w+)\s*\((.*?)\)\s*;", re.S | re.M)


def check(text, rank=RANK):
    """list of findings for one emitted RTL text"""
    text = re.sub(r"//[^\n]*", "", text)
    inst = {n: (m, p) for m, n, p in INST.findall(text)}
    bad = [f"{n}: constant model qfd_sigbump on a package signal" for n, (m, _) in inst.items() if m == "qfd_sigbump"]
    for r in rank:
        got = inst.get("u_" + r)
        if got is None:
            bad.append(f"u_{r}: no bump cell found")
            continue
        if got[0] == "qfd_sigbump":
            continue
        pad = re.search(r"\.pad_i\s*\(\s*(\w+)\s*\)", got[1])
        if pad is None or not re.search(rf"\binput\s+(?:wire\s+)?(?:\[\s*0\s*:\s*0\s*\]\s*)?{re.escape(pad.group(1))}\b", text):
            bad.append(f"u_{r}: pad_i is not connected to an input of the module")
    return bad


def main(argv):
    if not argv:
        sys.exit(__doc__)
    bad = check("\n".join(Path(f).read_text(errors="replace") for f in argv))
    for b in bad:
        print("RANK-BUMP", b)
    print("RANK-BUMP", "FAIL: die rank not driven by the package, coll_core DO_NOT_COUNT" if bad else "PASS")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
