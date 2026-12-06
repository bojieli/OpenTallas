"""Summarize persistent, newly congested, and cleared GCell edges over successive reports."""
import json
import re
import sys
from collections import Counter
from pathlib import Path


def read_edges(report):
    edges = {}
    for line in report.open():
        if line.startswith("violation type:"):
            axis = line.split()[2]
        elif "comment: capacity:" in line:
            capacity, usage, overflow = map(int, re.findall(r":(\d+)", line))
            assert usage - capacity == overflow
        elif "bbox = " in line:
            x1, y1, x2, y2 = map(float, re.findall(r"[-\d.]+", line.split(" on Layer")[0].replace(" - ", " ")))
            key = (axis, round((x1 + x2) * 500), round((y1 + y2) * 500))
            assert key not in edges
            edges[key] = (capacity, overflow)
    return edges


def label(key):
    axis, x, y = key
    if 350000 <= x < 500000 and 650000 <= y < 700000:
        return "central"
    return "other"


def compare(prev, curr):
    result = {}
    for loc in ("all", "central", "other"):
        tally = Counter()
        for k in prev.keys() | curr.keys():
            if loc != "all" and label(k) != loc:
                continue
            from_weight = prev.get(k, (None, 0))[1]
            to_weight = curr.get(k, (None, 0))[1]
            if from_weight and to_weight:
                assert prev[k][0] == curr[k][0]
                tally["persistent_edge_count"] += 1
                tally["previous_weight_on_persistent_edges"] += from_weight
                tally["current_weight_on_persistent_edges"] += to_weight
                if curr[k][0] == 0:
                    tally["current_zero_capacity_weight_on_persistent_edges"] += to_weight
            elif from_weight:
                tally["cleared_edge_count"] += 1
                tally["cleared_weight"] += from_weight
            else:
                tally["new_edge_count"] += 1
                tally["new_weight"] += to_weight
            tally["previous_total_overflow"] += from_weight
            tally["current_total_overflow"] += to_weight
        result[loc] = dict(tally)
    return result


reports = [Path(s) for s in sys.argv[1:]]
prev = read_edges(reports[0])
out = []
for old, new in zip(reports, reports[1:]):
    curr = read_edges(new)
    out.append(dict(previous=old.name, current=new.name, regions=compare(prev, curr)))
    prev = curr
print(json.dumps(out, indent=2))
