"""Extract the signal phase of a completed, two-phase clock-first global route."""
import argparse
import json
import re
from pathlib import Path

TOTAL = re.compile(r"^Total\s+(\d+)\s+(\d+)\s+[\d.]+%\s+(\d+)\s*/\s*(\d+)\s*/\s*(\d+)\s*$")
PHASE = re.compile(r"^OT_GRT_CLOCK_FIRST phase 1: (\d+) clock nets routed.*phase 2: (\d+) other nets, (\d+) clock runs reserved")


def full_signal(lines):
    before, after = [], []
    split = None
    for line in lines:
        phase = PHASE.match(line)
        if phase:
            if split is not None:
                raise ValueError("Multiple clock-first routes in one stage log")
            split = tuple(map(int, phase.groups()))
        match = TOTAL.match(line)
        if match:
            (before if split is None else after).append(tuple(map(int,match.groups())))
        if line.startswith("OT_GRT_CLOCK_FIRST done") and "clock + signal routes merged" in line:
            if not split or min(split) <= 0 or len(before) != 1 or len(after) != 1:
                raise ValueError("Missing or ambiguous clock or signal congestion table")
            clock, signal = before[0], after[0]
            if not (clock[0] and clock[1] and signal[0] and signal[1]):
                raise ValueError("Empty router resource or demand")
            return {"clock_nets":split[0], "signal_nets":split[1], "reserved_clock_runs":split[2],
                    "clock_demand":clock[1], "clock_overflow":clock[4],
                    "signal_demand":signal[1], "signal_overflow":signal[4],
                    "signal_max_h":signal[2], "signal_max_v":signal[3]}
    raise ValueError("The log has no completed clock-plus-signal route")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log",type=Path)
    args = parser.parse_args()
    with args.log.open(errors="replace") as handle:
        measurement = full_signal(handle)
    print(json.dumps(measurement,indent=2))
    raise SystemExit(int(bool(measurement["signal_overflow"] or measurement["clock_overflow"])))
