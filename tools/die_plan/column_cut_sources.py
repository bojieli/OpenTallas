"""Recover source-ODB sidecars for the checked CL574/CL911 OBS-only views.

Input is a candidate macros directory with the signed CFG7 cut overlay.
Only the sixteen masters in column_cut_sources.json are in scope. The
unresolved ot_s81_cfg7_seq_bfp view never receives a sidecar. Output is
a fresh, separate evidence directory. No kit or signoff record is edited.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
UNRESOLVED = "ot_s81_cfg7_seq_bfp"
# PR 581 deliberately changes a signal pin. It needs separate entry-point evidence.
CFIFO_EDGE = "ac00801b92c07a1ed4dafd09f0c99d2900a95175b43c7c933e2ad52479011b69"
MANIFEST = HERE / "column_cut_sources.json"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, why):
    if not ok:
        raise ValueError(why)


def verify_sources():
    """Cross-check every source against its producer receipt or the external view registry."""
    entries = json.loads(MANIFEST.read_text())
    with (HERE / "lef_overrides/EXTERNAL-VIEWS.tsv").open() as f:
        registry = list(csv.DictReader(f, delimiter="\t"))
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


def check_master(directory, master, row):
    """Reject mixed overlays, Liberty files, GDS files and conflicting sidecars."""
    def read(suffix, key):
        path = directory / (master + suffix)
        data = path.read_bytes()
        got = digest(data)
        if key == "lef" and got == CFIFO_EDGE:
            raise ValueError("CFIFO edge-port alternate is not an OBS-only overlay")
        require(got == row[key], f"{path} SHA-256 mismatch")
        return data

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
    return row["odb"] + " " + row["lef"] + "\n"


def stage(directory, dest):
    entries = verify_sources()
    pending = {m: check_master(directory, m, row) for m, row in entries.items()}
    dest.mkdir(exist_ok=False)
    for name, text in pending.items():
        with (dest / (name + ".odb.sha")).open("x") as f:
            f.write(text)
    result = dict(status="partial", excluded=[UNRESOLVED], verified=entries)
    with (dest / "column_cut_sources.json").open("x") as f:
        json.dump(result, f, indent=2, sort_keys=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("macros", type=Path)
    parser.add_argument("dest", type=Path)
    args = parser.parse_args()
    receipt = stage(args.macros, args.dest)
    print(f'Partial source inventory. Verified {len(receipt["verified"])} masters. Unresolved {UNRESOLVED}.')
