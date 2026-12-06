"""Audit the complete native parent DEF after applying the known RXSB trims."""
from itertools import zip_longest
from pathlib import Path
import sys

if len(sys.argv) != 3:
    raise SystemExit("Usage: verify_def.py parent.def trimmed.def")

rules = {
    (b"RECT ( 23 -12 37 12 )", b"RECT ( 23 -12 36 12 )"): 2,
    (b"RECT ( -46 -12 -20 12 )", b"RECT ( -45 -12 -20 12 )"): 1,
}
def no_blockages(source):
    # ORFS final export omits these non-mask shapes. The native dump includes them.
    for line in source:
        if line.startswith(b"BLOCKAGES "):
            for line in source:
                if line.startswith(b"END BLOCKAGES"):
                    break
            continue
        yield line


counts = dict.fromkeys(rules, 0)
unexpected = 0
with Path(sys.argv[1]).open("rb") as old, Path(sys.argv[2]).open("rb") as new:
    for num, (a, b) in enumerate(zip_longest(no_blockages(old), no_blockages(new)), 1):
        if a == b:
            continue
        for before, after in rules:
            if a is not None and before in a and a.replace(before, after, 1) == b:
                counts[before, after] += 1
                break
        else:
            unexpected += 1
            if unexpected <= 4:
                print(f"Unexpected DEF change at line {num}: {a[:180]!r} vs {b[:180]!r}")
print(f"DEF_LINES {num} MATCHED_TRIMS {sum(counts.values())} UNEXPECTED {unexpected}")
if counts != rules or unexpected:
    raise SystemExit(1)
