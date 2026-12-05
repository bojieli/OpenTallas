"""Read the routed endpoint reports and the separate global-route control."""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

def kind(pin):
    if "/" not in pin:
        return "port"
    if "$" in pin:
        return "register"
    for token, name in [(".u_dmem/", "SRAM"), (".u_chn/", "CHN macro")]:
        if token in pin:
            return name
    raise ValueError(pin)

def control(corner):
    with Path(__file__).with_name(f"control_grt_{corner}.tsv").open() as f:
        rows = list(csv.reader(f, delimiter="\t"))
    assert len(rows) == 100
    return dict(Counter(f"{kind(s)} to {kind(e)}" for s,e,_ in rows))

kit = Path(sys.argv[1])
def rows(c):
    with (kit / f"signoff/{c}/ep_{c}.tsv").open() as f:
        return list(csv.DictReader(f, delimiter="\t"))

tt_rows = rows("tt")
tt = {}
for record in tt_rows:
    pin = record["endpoint"]
    slack = float(record["tt_setup_slack_ps"])
    tt[pin] = min(tt.get(pin, slack), slack)
ff = sorted(rows("ff"), key=lambda r:float(r["ff_hold_slack_ps"]))
bad = {k:v for k,v in tt.items() if v < -42}
route, = (kit / "run/logs").glob("asap7/*/base/5_2_route.json")
def classes(paths):
    return dict(Counter(r["start_kind"]+" to "+r["end_kind"] for r in paths))
print(json.dumps({
    "routed_seed": "intel2:REDESIGN-SERDES/t1_breg_b/gen/serdes__t1__clb45db5be",
    "tt_rows_through_600ps":len(tt_rows), "tt_distinct_endpoints":len(tt), "tt_gate_failures_ps":bad,
    "ff_failing_endpoints":len(ff), "ff_worst_ps":float(ff[0]["ff_hold_slack_ps"]),
    "ff_rank100_ps":float(ff[99]["ff_hold_slack_ps"]), "ff_all_classes":classes(ff),
    "ff_top100_classes":classes(ff[:100]),
    "ff_with_reported_tt":sum(r["endpoint"] in tt for r in ff),
    "shared_failing_endpoints":sorted(bad.keys() & {r["endpoint"] for r in ff}),
    "router_drc":json.loads(route.read_text())["detailedroute__route__drc_errors"],
    "control":"epyc8:SERDES-CENSUS/census/serdes__t1__clfe1f0815_grt_sf at 5_1_grt.odb",
    "control_TT_top100":control("TT_max"), "control_FF_top100":control("FF_min"),
},indent=2))
