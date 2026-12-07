"""Remove inherited source latency from physical receiver clock inputs."""

import argparse
from pathlib import Path
import re


cli = argparse.ArgumentParser()
cli.add_argument("source", type=Path)
cli.add_argument("target", type=Path)
args = cli.parse_args()
kept, omitted = [], []
for line in args.source.read_text().splitlines(keepends=True):
    if re.match(r"\s*set_clock_latency(?:\s|$)", line) and re.search(r"(?:^|\s)-source(?:\s|$)", line):
        # Preserve only the vclk assignment. The extracted measurement rebinds it.
        if not re.search(r"\[get_clocks\s+\{?vclk\}?\s*\]\s*$", line):
            if line.rstrip().endswith("\\"):
                raise SystemExit("Cannot safely remove a continued clock-latency command")
            omitted.append(line)
            continue
    kept.append(line)
args.target.write_text("".join(kept))
args.target.with_suffix(".omitted.sdc").write_text("".join(omitted))
print("QC_OMITTED_PHYSICAL_SOURCE_LATENCIES", len(omitted))
