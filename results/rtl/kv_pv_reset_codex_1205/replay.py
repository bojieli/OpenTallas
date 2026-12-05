"""Reproduce the v8e reset repair on the exact Gate 9 normalized plan.

Run with the source plan path and a new output path. No fleet package is required.
"""
import argparse
import hashlib
import json
from pathlib import Path

SOURCE = "3391758b3bc9eb1f393f3d42e40cfd14f2094caece2c4e2c3cc82318eabcab53"
CANDIDATE = "3c310c7abd9c59b10bee05da4747d97fe794fa250f449f413d6aef596f3648f4"


def rebuild(source, evidence):
    if hashlib.sha256(source).hexdigest() != SOURCE:
        raise ValueError("Input differs from the measured normalized plan")
    raw = json.loads(source)
    branches = raw["partition_types"]["kv3_pv_v8e"]["clock"]["landing_raw_branches"]
    by_name = {b["name"]: b for b in branches}
    old_rows = {r["branch"]: r["planned"] for r in evidence["base_relay_kinds"]}
    nodes = {r["q"]: r for r in evidence["normalized_relay_kinds"] if "q" in r}
    ring, *rows = evidence["ring_endpoint_walk"]
    for row in rows:
        branch = by_name[row["branch"]]
        stages = branch["stages"]
        refs = [(branch, "base")] + [(s, "original") for s in stages[:-1]]
        chain = [nodes[q] for q in row["walk"]]
        original = old_rows[branch["name"]]
        assert [(r["kind"], r["depth"]) for r in chain] == [(r["kind"], r["depth"]) for r in original]
        assert all(child["d"] == parent["q"] for parent, child in zip(chain, chain[1:]))
        assert nodes[ring["tap"]]["d"] == chain[-1]["q"]
        assert stages[-1]["original"] == "cland_reset_ft0_i"
        assert max(row["hops_um"]) <= 405
        assert [obj[key] for obj, key in refs] == row["old"]
        for (obj, key), relay in zip(refs, chain, strict=True):
            obj[key] = relay["q"]
    result = json.dumps(raw, indent=1).encode()
    if hashlib.sha256(result).hexdigest() != CANDIDATE:
        raise ValueError("Replay differs from measured candidate")
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", type=Path)
    ap.add_argument("output", type=Path)
    args = ap.parse_args()
    evidence = json.loads(Path(__file__).with_name("reset_edges.json").read_text())
    result = rebuild(args.source.read_bytes(), evidence)
    with args.output.open("xb") as out:
        out.write(result)
