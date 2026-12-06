#!/usr/bin/env python3
"""Prepare an independent east SU_C replay from its source-pinned inputs."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(4 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_kit", type=Path)
    parser.add_argument("new_kit", type=Path)
    args = parser.parse_args()
    package = Path(__file__).resolve().parent
    entries = []
    for line in (package / "inputs.sha256").read_text().splitlines():
        expected, name = line.split("  ", 1)
        source = args.input_kit / name
        if sha256(source) != expected:
            raise ValueError(f"Input hash mismatch for {source}")
        entries.append((source, args.new_kit / name))
    args.new_kit.mkdir(parents=True, exist_ok=False)
    for source, dest in entries:
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            os.link(source, dest)
        except OSError:
            shutil.copyfile(source, dest)
    # The original probe used the kit's exact library loader, propagated
    # clocks, SDC and calibrated wire RC through this source boundary.
    helper = (args.new_kit / "tt_setup_repair.tcl").read_text()
    prefix, marker, _ = helper.partition("# report_checks emits")
    if not marker:
        raise ValueError("Timing-session boundary missing")
    (args.new_kit / "promote.tcl").write_text(prefix + (package / "select_layers.tcl").read_text())
    for name in ("stages.sh", "route_upper.sh"):
        shutil.copyfile(package / name, args.new_kit / name)


if __name__ == "__main__":
    main()
