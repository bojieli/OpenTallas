"""Add hold guard to setup-safe D pins using the extracted seed and arm2 prediction."""
import csv
import gzip
import math
from pathlib import Path
import sys

s = Path(sys.argv[1])
out = Path(sys.argv[2])
hb = "HB4xp67_ASAP7_75t_R"
buf = "BUFx4_ASAP7_75t_R"

def endpoints(path):
    opener = gzip.open if path.suffix == ".gz" else open
    values = {}
    with opener(path, "rt") as source:
        for row in csv.DictReader(source, delimiter="\t"):
            pin = row["endpoint"]
            slack = float(row["slack_ps"])
            values[pin] = min(values.get(pin, slack), slack)
    return values

tt = endpoints(s / "routed_tt_endpoints.tsv.gz")
ff = endpoints(s / "routed_ff_endpoints.tsv.gz")
preview_tt = endpoints(s / "arm2_predicted_tt_top100.tsv")
preview_ff = endpoints(s / "arm2_predicted_ff_top100.tsv")
with (s / "arm1/plan.tsv").open() as source:
    plan = {(kind, inst, pin): cells.split(",") for kind, inst, pin, cells in csv.reader(source, delimiter="\t")}
for pin, slack in ff.items():
    if slack >= 12 or not pin.endswith("/D"):
        continue
    inst = pin.rsplit("/", 1)[0]
    key = ("D", inst, "D")
    current = len(plan.get(key, []))
    # Allow the original chain's full nominal setup cost and one extra pad.
    if tt.get(pin, -999) < 130 + 70 * current:
        continue
    count = max(current, math.ceil((28 - slack) / 29.8))
    plan[key] = [hb] * count
for pin, slack in preview_ff.items():
    if slack < 0 and tt[pin] > 150:
        inst, term = pin.rsplit("/", 1)
        assert term == "D"
        plan.setdefault(("D", inst, term), [hb])
for pin, slack in preview_tt.items():
    if slack < -31:
        assert ff[pin] > 150
        inst, term = pin.rsplit("/", 1)
        assert term == "D"
        plan.setdefault(("CK", inst, "CLK"), []).append(buf)
with (out / "plan.tsv").open("w") as sink:
    writer = csv.writer(sink, delimiter="\t", lineterminator="\n")
    for key, cells in plan.items():
        writer.writerow([*key, ",".join(cells)])
print("Guarded targets", len(plan), "cells", sum(map(len, plan.values())))
