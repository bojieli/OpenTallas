"""Recover source-ODB sidecars for the checked CL574/CL911 OBS-only views.

Input is a candidate macros directory with the signed CFG7 cut overlay.
By default only sixteen OBS-only overlays qualify. The optional BFP and
CFIFO proof inputs are documented in column_cut_proof.py. Output is
a fresh, separate evidence directory. No kit or signoff record is edited.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import column_cut_proof as proof

HERE = Path(__file__).resolve().parent
UNRESOLVED = "ot_s81_cfg7_seq_bfp"
# PR 581 deliberately changes a signal pin. It needs separate entry-point evidence.
CFIFO_EDGE = "ac00801b92c07a1ed4dafd09f0c99d2900a95175b43c7c933e2ad52479011b69"
MANIFEST = HERE / "column_cut_sources.json"
# The columns were built from views of their day. A view that new kits no longer take (not in map.json) keeps its producer record in the second file.
REGISTRIES = ("EXTERNAL-VIEWS.tsv", "EXTERNAL-VIEWS-RETIRED.tsv")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, why):
    if not ok:
        raise ValueError(why)


def verify_sources():
    """Cross-check every source against its producer receipt or the external view registry."""
    entries = json.loads(MANIFEST.read_text())
    registry = []
    for name in REGISTRIES:
        with (HERE / "lef_overrides" / name).open() as f:
            registry += csv.DictReader(f, delimiter="\t")
    require(len(entries) == 16 and UNRESOLVED not in entries, "unexpected master inventory")
    for master, row in entries.items():
        require(re.fullmatch(r"\w+", master), "invalid master")
        for field in ("odb", "base", "lef", "tt", "ff"):
            require(re.fullmatch(r"[a-f0-9]{64}", row[field]), master + " invalid " + field)
        if row["receipt"] == "external":
            match = [r for r in registry if r["type"] == master and r["view_sha256"] == row["base"]]
            require(len(match) == 1 and match[0]["source_db_sha256"] == row["odb"], master + " external build mismatch")
            continue
        record = json.loads((HERE.parents[1] / row["receipt"]).read_text())
        source = record.get("source_db", {})
        files = record.get("files", {})
        require(record["schema"] == "opentallas.view_receipt.v1" and record["master"] == master,
                master + " wrong receipt")
        require(source.get("sha256", record.get("source_odb_sha256")) == row["odb"], master + " wrong ODB")
        require(files.get(master + ".lef", record.get("lef_sha256")) == row["base"], master + " wrong base LEF")
        require(files.get(master + ".gds", record.get("gds_sha256")) == row["gds"], master + " wrong GDS")
    return entries


def restore_base(data):
    """Remove only leading edge covers and trailing cut rectangles from a single OBS."""
    before, obs = data.split(b"\n  OBS\n")
    body, tail = obs.split(b"\n  END\n", 1)
    original, cuts = body.rsplit(b"    LAYER V4 ;\n", 1)
    require(original.endswith(b"\n"), "invalid cut prefix")
    rect = rb"     RECT  (?:[0-9]+\.[0-9]{3} ){4};"
    require(cuts and all(line == b"    LAYER V5 ;" or re.fullmatch(rect, line)
                for line in cuts.splitlines()), "unexpected cut section")
    # The two edge-cover variants prepend a six-space LAYER stanza.
    if original.startswith(b"      LAYER "):
        header, *lines = original.splitlines(keepends=True)
        require(header in (b"      LAYER M4 ;\n", b"      LAYER V4 ;\n"), "unexpected edge layer")
        count = 0
        for line in lines:
            if not line.startswith(b"        RECT "):
                break
            count += 1
        require(count > 0, "empty edge cover")
        original = b"".join(lines[count:])
    return before + b"\n  OBS\n" + original + b"  END\n" + tail


def _checked_row(directory, master, row, *, cfifo_evidence=None):
    """Reject mixed overlays, Liberty files, GDS files and conflicting sidecars."""
    def read(suffix, key):
        path = directory / (master + suffix)
        data = path.read_bytes()
        got = digest(data)
        if key == "lef" and got == CFIFO_EDGE and cfifo_evidence is None:
            raise ValueError("CFIFO edge-port alternate is not an OBS-only overlay")
        require(got == row[key], f"{path} SHA-256 mismatch")
        return data

    if cfifo_evidence is not None:
        require(master == "dsfd_cfifo_crs4", "wrong CFIFO master")
        row = proof.verify_cfifo(cfifo_evidence, row, restore_base)
        read(".lef", "lef")
    else:
        data = read(".lef", "lef")
        require(digest(restore_base(data)) == row["base"], master + " producer LEF mismatch")
    for corner in ("tt", "ff"):
        read("_" + corner + ".lib", corner)
    if "gds" in row:
        read(".gds", "gds")
    else:
        require(not (directory / (master + ".gds")).exists(), master + " unverified GDS")
    side = directory / (master + ".odb.sha")
    if side.exists() or side.is_symlink():
        fields = side.read_text().split()
        require(len(fields) == 2 and fields[0] == row["odb"] and fields[1] in (row["base"], row["lef"]),
                master + " conflicting source statement")
    return row


def _statement(row):
    return row["odb"] + " " + row["lef"] + "\n"


def check_master(directory, master, row):
    return _statement(_checked_row(directory, master, row))


def stage(directory, dest, *, bfp_evidence=None, cfifo_evidence=None):
    entries = verify_sources()
    if bfp_evidence is not None:
        entries[UNRESOLVED] = proof.verify_bfp(bfp_evidence, directory / (UNRESOLVED + ".lef"), restore_base)
    pending = {}
    for master, row in entries.items():
        alt = cfifo_evidence if master == "dsfd_cfifo_crs4" else None
        verified = _checked_row(directory, master, row, cfifo_evidence=alt)
        entries[master] = verified
        pending[master] = _statement(verified)
    dest.mkdir(exist_ok=False)
    for name, text in pending.items():
        with (dest / (name + ".odb.sha")).open("x") as f:
            f.write(text)
    excluded = [UNRESOLVED] if bfp_evidence is None else []
    result = dict(status="partial" if excluded else "sources_verified", excluded=excluded, verified=entries)
    with (dest / "column_cut_sources.json").open("x") as f:
        json.dump(result, f, indent=2, sort_keys=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("macros", type=Path)
    parser.add_argument("dest", type=Path)
    parser.add_argument("--bfp-evidence", type=Path, help="6_final.odb, b0.lef and cuts.json")
    parser.add_argument("--cfifo-evidence", type=Path, help="original CFIFO LEF and macros_only_42.gds")
    args = parser.parse_args()
    receipt = stage(args.macros, args.dest, bfp_evidence=args.bfp_evidence, cfifo_evidence=args.cfifo_evidence)
    print(f'Source inventory {receipt["status"]}. Verified {len(receipt["verified"])} masters.')
    for name in receipt["excluded"]:
        print(f"Unresolved {name}")
