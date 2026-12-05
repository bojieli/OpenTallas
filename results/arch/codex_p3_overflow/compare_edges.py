"""Compare capacity and usage on round-5 edges reported by both GRT runs."""
import json
import re
import sys
from pathlib import Path


def edge_map(report):
    edges = {}
    for line in Path(report).open():
        if line.startswith("violation type:"):
            direction = line.split(":")[1].strip()
        elif "comment: capacity:" in line:
            capacity, usage, overflow = map(int, re.findall(r"\d+", line))
            assert usage - capacity == overflow > 0
        elif "bbox =" in line:
            x, y = map(float, re.search(r"\(([\d.]+), ([\d.]+)", line).groups())
            key = direction, x, y
            assert key not in edges
            edges[key] = (capacity, usage, overflow)
    return edges


def totals(src, keys):
    return dict(zip(("capacity", "usage", "overflow"), map(sum, zip(*(src[k] for k in keys)))))


if __name__ == "__main__":
    control, failed = map(edge_map, sys.argv[1:])
    common = control.keys() & failed.keys()
    result = {}
    for name, keys in [
        ("north", [k for k in common if k[2] >= 1200]),
        ("hot_bin", [k for k in common if 650 <= k[1] < 700 and k[2] >= 1250]),
    ]:
        result[name] = dict(matched_edges=len(keys), same_capacity=sum(
            control[k][0] == failed[k][0] for k in keys), control=totals(control, keys),
            failed=totals(failed, keys))
    print(json.dumps(dict(input_paths=sys.argv[1:], round=5, comparison=result), indent=2))
