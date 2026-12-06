"""Verify chip-seam timing with exact endpoints and immutable inputs."""
import argparse
from collections import Counter
import csv
from hashlib import file_digest
import json
from pathlib import Path


def digest(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def tsv(path):
    with path.open(newline="") as stream:
        yield from csv.DictReader(stream, delimiter="\t")


def measure(root, predecessor, corner, check, floor):
    directory = root / corner
    bits = directory / "bits.tsv"
    if digest(bits) != predecessor["corners"][corner]["sha256"]:
        raise ValueError(f"{corner} bit readout differs from the pinned candidate")
    rows = [row for row in tsv(bits) if row["check"] == check]
    if len(rows) != predecessor["bits"]:
        raise ValueError(f"{corner} bit coverage mismatch: {len(rows)}")
    endpoints = {(row["group"], row["dst_pin"], row["src_pin"]) for row in rows}
    if len(endpoints) != len(rows):
        raise ValueError(f"Duplicate {corner} bit")
    selected = min(rows, key=lambda row: float(row["slack_ps"]))
    misses = sum(float(row["slack_ps"]) < floor for row in rows)
    groups = Counter(row["group"] for row in rows)
    if len(groups) != predecessor["groups"] or misses:
        raise ValueError(f"{corner}: groups={len(groups)}, missing timing gate={misses}")
    result = dict(groups=len(groups), bits=len(rows), misses=misses, sha256=digest(bits),
                  worst=selected)
    return result, groups


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--witnesses", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    inherited = root / "inherited"
    predecessor = json.loads((inherited / "integrate/reset125/proof.json").read_text())
    evidence = dict(period_ps=833.0, setup_uncertainty_ps=0.0, hold_uncertainty_ps=25.0,
                    scope="ESTIMATE — propagated static ILM parent with modeled die wires and unrouted ECO cells",
                    tree_netlist_sha256=digest(inherited / "clock/fullrefine/ctree.v"),
                    tree_spef_sha256=digest(inherited / "clock/fullrefine/ctree.spef"),
                    integrated_top_sha256=digest(root / "model/die_top_ctree.v"),
                    stitched_spef_sha256=digest(root / "model/stitch/stitch.spef"),
                    corners={})
    for corner, check, floor in (("TT", "max", -42), ("FF", "min", 0)):
        result, groups = measure(root, predecessor, corner, check, floor)
        if args.witnesses:
            path = root / corner / "cppr.tsv"
            witnesses = list(tsv(path))
            if len(witnesses) != len(groups) or {r["group"] for r in witnesses} != set(groups):
                raise ValueError(f"{corner} witness coverage mismatch: {len(witnesses)}")
            states = Counter(r["status"] for r in witnesses)
            result["witnesses"] = dict(count=len(witnesses), status=states, sha256=digest(path),
                                       max_cppr_ps=max(float(r["cppr_ps"]) for r in witnesses),
                                       max_slack_difference_ps=max(abs(float(r["port_slack_ps"]) -
                                                                      float(r["path_slack_ps"])) for r in witnesses))
        evidence["corners"][corner] = result
    print(json.dumps(evidence, indent=2))


if __name__ == "__main__":
    main()
