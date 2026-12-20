#!/usr/bin/env python3
"""Plan or audit the GCELLGRID of a diagnostic OpenROAD DEF clip.

    python3 drc_clip_grid.py original.def --bounds 286140 198930 306660 215460
    python3 drc_clip_grid.py original.def --pair before.def after.def \
        --targets targets.rpt --before-report before.rpt

Use unshifted coordinates in nm. targets.rpt contains just the selected raw
EOL records from the original run. An aligned clip still needs to reproduce
those records. This utility checks prerequisites only. It never certifies
a repair or substitutes for paired full-database signoff. Targets beyond
the last or before the first grid line are unsupported even inside DIEAREA.
Keep the original grid intact and use full checks for those edge cases.

With OpenROAD 26Q3-1510-g6cb3f2b704 the S81 M2, M4 and M6 reproducers
lost the target when the first GCell line moved by 1..6 lines and recovered
it at 7. This is an empirical period, not a design or spacing rule.
"""
import argparse
import re
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

from native_pin_landing import raw_report


@dataclass(frozen=True)
class Axis:
    start: int
    count: int
    step: int

    @property
    def last(self):
        return self.start + (self.count - 1) * self.step

    def crop(self, lo, hi):
        period = 7 * self.step
        start = self.start + max(0, -((self.start - lo) // period)) * period
        count = 1 + (min(hi - 1, self.last) - start) // self.step
        if count < 2:
            raise ValueError("insufficient aligned grid coverage, enlarge the clip")
        return Axis(start, count, self.step)


@dataclass(frozen=True)
class Grid:
    bounds: tuple
    axes: tuple

    def crop(self, bounds):
        if any(not a <= b < c <= d for a, b, c, d in
               zip(self.bounds[:2], bounds[:2], bounds[2:], self.bounds[2:])):
            raise ValueError("invalid clip bounds or clip outside original die")
        return Grid(tuple(bounds), tuple(axis.crop(lo, hi) for axis, lo, hi in
                                         zip(self.axes, bounds[:2], bounds[2:])))

    def statements(self):
        for name, a in zip("XY", self.axes):
            yield f"GCELLGRID {name} {a.start} DO {a.count} STEP {a.step} ;"


def read_grid(lines):
    """Accept OpenROAD single-line statements and one uniform grid per axis."""
    units = bounds = None
    axes = {}
    keywords = re.compile(r"(?<!\S)(?:UNITS|DIEAREA|GCELLGRID)\b", re.IGNORECASE)
    for raw in lines:
        line = raw.strip()
        if line.startswith("#"):
            continue
        # Reject buried statements even without whitespace after a semicolon.
        # The narrow reader accepts only complete OpenROAD metadata lines.
        if any(m.start() != 0 or m.group() != m.group().upper()
               for m in keywords.finditer(line.replace(";", " "))):
            raise ValueError("unexpected or noncanonical DEF grid statement")
        line = line.partition("#")[0].strip()
        if re.match(r"UNITS\b", line):
            if units or not re.fullmatch(r"UNITS\s+DISTANCE\s+MICRONS\s+1000\s*;", line):
                raise ValueError("expected one UNITS statement at 1000 DBU/um")
            units = True
        elif line.startswith("DIEAREA"):
            match = re.fullmatch(r"DIEAREA\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)\s*"
                                 r"\(\s*(-?\d+)\s+(-?\d+)\s*\)\s*;", line)
            if bounds or not match:
                raise ValueError("expected one rectangular DIEAREA")
            bounds = tuple(map(int, match.groups()))
        elif line.startswith("GCELLGRID"):
            m = re.fullmatch(r"GCELLGRID\s+([XY])\s+(-?\d+)\s+DO\s+(\d+)\s+STEP\s+(\d+)\s*;", line)
            if not m or m[1] in axes:
                raise ValueError("expected one uniform GCELLGRID per axis")
            axes[m[1]] = Axis(*map(int, m.groups()[1:]))
    if not units or not bounds or len(axes) != 2:
        raise ValueError("incomplete grid metadata")
    for i, name in enumerate("XY"):
        a = axes[name]
        if a.step <= 0 or a.count < 2 or not bounds[i] <= a.start < a.last <= bounds[i + 2]:
            raise ValueError(f"invalid {name} grid")
    return Grid(bounds, (axes["X"], axes["Y"]))


def markers(text):
    rows = raw_report(text)
    # drc_truth rounds to integer nm. Avoid conflating distinct source locations.
    lines = text.splitlines()
    for i, row in enumerate(rows):
        literal = lines[3 * i + 1].strip().removeprefix("srcs:").split()
        if not literal or literal != row["srcs"]:
            raise ValueError("empty or mismatched marker sources")
        line = lines[3 * i + 2]
        coords = re.findall(r"-?\d+(?:\.\d+)?", re.split(r"\s+on Layer ", line)[0])
        if [Fraction(v) * 1000 for v in coords] != row["box"]:
            raise ValueError("marker coordinates must be exact nm")
    return Counter((r["rule"], r["layer"], tuple(r["box"]), tuple(sorted(r["srcs"]))) for r in rows)


def audit(source, before, after, targets, baseline):
    if before != after:
        raise ValueError("clip bounds or grid changed during repair")
    for axis, original in zip(before.axes, source.axes):
        if (axis.step != original.step or axis.start < original.start or axis.last > original.last
                or (axis.start - original.start) % (7 * original.step)):
            raise ValueError("clip GCELLGRID does not preserve original phase and pitch")
    source.crop(before.bounds)
    wanted = markers(targets)
    if not wanted or any(key[0] != "Lef58EolKeepOut" for key in wanted):
        raise ValueError("supply the original target EOL markers")
    for _, _, box, _ in wanted:
        for i, axis in enumerate(before.axes):
            if not axis.start <= box[i] <= box[i + 2] <= axis.last:
                raise ValueError("target outside clip grid")
    observed = markers(baseline)
    if any(observed[k] != n for k, n in wanted.items()):
        raise ValueError("unmodified clip did not reproduce the target multiplicities")
    return sum(wanted.values())


def load(path):
    with path.open() as f:
        return read_grid(f)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("reference", type=Path)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--bounds", nargs=4, type=int)
    mode.add_argument("--pair", nargs=2, type=Path)
    ap.add_argument("--targets", type=Path)
    ap.add_argument("--before-report", type=Path)
    args = ap.parse_args()
    if bool(args.targets) != bool(args.pair) or bool(args.before_report) != bool(args.pair):
        ap.error("--pair requires both --targets and --before-report, --bounds accepts neither")
    try:
        source = load(args.reference)
        if args.bounds:
            print(*source.crop(args.bounds).statements(), sep="\n")
        else:
            n = audit(source, load(args.pair[0]), load(args.pair[1]),
                      args.targets.read_text(), args.before_report.read_text())
            print(f"Grid aligned. Unmodified clip reproduced {n} target records. Repair unchecked.")
    except (OSError, ValueError) as exc:
        ap.error(str(exc))


if __name__ == "__main__":
    main()
