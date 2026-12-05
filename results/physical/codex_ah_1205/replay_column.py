"""Rebuild the recorded column pair in a new directory from the G2h plan tree and representative make_tracks.tcl.

The output directory is a tree overlay. Use its files at the same relative paths in a lane-owned kit tree.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools/die_plan"))
import abstract_detail
import column_seam_placement
import macro_grid_snap
import rows_s81_col_romin_flop


def verify(path, expected):
    with path.open("rb") as stream:
        actual = hashlib.file_digest(stream, "sha256").hexdigest()
    if actual != expected:
        raise ValueError(f"{path}: expected {expected}, got {actual}")


def replay(tree, tracks_file, out):
    evidence = json.loads((HERE / "column_inputs.json").read_text())
    receipt_path = HERE / "col3_view_receipt.json"
    receipt = json.loads(receipt_path.read_text())
    base = Path("physical/die_plan/s81")
    parent = tree / base / "plan_s81_formG2h_1203.json"
    verify(parent, evidence["parent_plan_sha256"])
    with parent.open() as stream:
        plan = json.load(stream)
    name = evidence["type"]
    part = plan["partition_types"][name]
    rows = rows_s81_col_romin_flop.apply(plan, "^" + re.escape(name) + "$")
    if rows["rows"] != 52 or not part["core_pg_connect"] or plan["die"]["period_ps"] != 833:
        raise ValueError("unexpected column rows, PG setting or clock period")

    centres = [c for c in part["hard_cores"] if c["module"] == receipt["master"]]
    old_paths = {tree / c["lef"] for c in centres}
    if len(centres) != 2 or len(old_paths) != 1:
        raise ValueError("unexpected col3_c inventory")
    old = old_paths.pop()
    verify(old, receipt["base_view_sha256"])
    gds = old.with_suffix(".gds")
    verify(gds, receipt["files"][gds.name])
    parent_receipt = old.parent / "receipt.json"
    verify(parent_receipt, receipt["parent_receipt_sha256"])
    lines, report = abstract_detail.demote_pin_slivers(old.read_text().splitlines(keepends=True))
    if report["demoted_rects"] != 1:
        raise ValueError(report)

    out.mkdir()
    views = out / base / "codex_ah_views"
    views.mkdir(parents=True)
    corrected = views / old.name
    corrected.write_text("".join(lines))
    verify(corrected, receipt["files"][old.name])
    os.link(gds, views / gds.name)
    (views / "parent_receipt.json").write_bytes(parent_receipt.read_bytes())
    (views / "receipt.json").write_bytes(receipt_path.read_bytes())
    for c in centres:
        c["lef"] = str(corrected.relative_to(out))

    def write(form, filename):
        target = out / base / filename
        with target.open("x") as stream:
            json.dump(plan, stream, separators=(",", ":"))
        verify(target, evidence["forms"][form]["plan_sha256"])
        print(form, evidence["forms"][form]["plan_sha256"], flush=True)

    write("abut", "codex_ah_abut.json")
    # The unchanged half LEFs are in the base tree. Resolve all LEFs for phase lookup, then restore plan paths.
    core_paths = [(core, core["lef"]) for core in part["hard_cores"]]
    for core, rel in core_paths:
        core["lef"] = str((out if (out / rel).is_file() else tree) / rel)
    column_seam_placement.apply(part, 39852, tree, macro_grid_snap.tracks_for(tracks_file.read_text()))
    for core, rel in core_paths:
        core["lef"] = rel
    write("gap", "codex_ah_gap_phased.json")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tree", type=Path, help="G2h source tree")
    parser.add_argument("tracks", type=Path, help="representative kit make_tracks.tcl")
    parser.add_argument("out", type=Path, help="new directory on the same filesystem as the GDS")
    args = parser.parse_args()
    replay(args.tree.resolve(), args.tracks, args.out.resolve())
