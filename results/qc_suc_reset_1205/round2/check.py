"""Verify the three legalized placement results directly from OpenSTA reports."""
from pathlib import Path
import re

root = Path(__file__).resolve().parent


def slacks(trial, filename):
    report = (root / trial / filename).read_text()
    return [float(s) for s in re.findall(r"^\s*([-+0-9.]+)\s+slack \(", report, re.M)]


for trial, capture, launch, overall in (
    ("r2", 224.920, -80.930, -485.560),
    ("corridor", 70.100, 314.774, -495.741),
    ("paired", 69.386, 314.700, -425.925),
):
    assert slacks(trial, "repeat_capture.txt") == [capture]
    assert slacks(trial, "repeat_launch.txt") == [launch]
    assert min(slacks(trial, "repeat_overall.txt")) == overall
    report = (root / trial / "repeat_overall.txt").read_text()
    port = report.split("Startpoint: x_su_l1_p1_i[63] ", 1)[1].split("Startpoint:", 1)[0]
    assert "-180.910   slack" in port and "166.600" in port
assert slacks("paired", "sc_capture.txt") == [69.393]
assert slacks("paired", "sc_launch.txt") == [46.855]
print("PASS: reset legs, row worst setup, and constrained port path for three trials")
assert min(slacks("half_rate", "TT_checks.txt")) == 8.990
assert min(slacks("half_rate", "FF_checks.txt")) == -397.890
print("PASS: lower-rate TT/FF placement sensitivity")
