"""Check the original and edited forwarded-start control paths endpoint by endpoint."""
from pathlib import Path
import sys

def read(path):
    values = {}
    for row in Path(path).read_text().splitlines():
        lane, endpoint, slack = row.split("\t")
        assert (lane, endpoint) not in values
        values[lane, endpoint] = float(slack)
    return values

seed, edited = [read(arg) for arg in sys.argv[1:]]
assert seed.keys() == edited.keys()
assert len(seed) == 152
print(f"PASS {len(seed)} endpoint names, worst TT {min(seed.values()):.4f} -> {min(edited.values()):.4f} ps")
