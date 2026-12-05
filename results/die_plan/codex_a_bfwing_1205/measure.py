"""Collect stdout records from the wing experiments. Fail if any timing series is incomplete."""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def timing(path):
    matches = re.findall(r"^SO STD_(WNS_MAX|WNS_MIN|NVIOL_MIN|TNS_MIN) ([-.\d]+)$", path.read_text(), re.M)
    values = dict(matches)
    assert len(matches) == len(values) == 4, path
    return {"setup_ps": float(values["WNS_MAX"]), "hold_ps": float(values["WNS_MIN"]),
            "hold_violating_endpoints": int(values["NVIOL_MIN"]), "hold_tns_ps": float(values["TNS_MIN"])}

def series(lane, prefix, values):
    return {str(n): {corner: timing(lane / corner / f"{prefix}-{n}.log") for corner in ("tt","ff")} for n in values}

def main():
    args = argparse.ArgumentParser()
    args.add_argument("lane", type=Path)
    args.add_argument("kit", type=Path)
    a = args.parse_args()
    base, = a.kit.glob("run/results/asap7/*/base")
    route_json, = a.kit.glob("run/logs/asap7/*/base/5_2_route.json")
    merged = json.loads((a.lane / "merged/run/verdict.json").read_text())
    assert merged["parent_def_sha256"] == sha(base / "6_final.def") and merged["verdict"] in {"PASS", "FAIL"}
    files = [base / n for n in ("6_final.odb", "6_final.spef", "6_final.def", "6_final.v")]
    files += [a.kit / "config.mk", route_json, a.kit / "rtl/ot_s81_bfwing__t1.sv",
              *sorted((a.kit / "macros").glob("*.odb")), *sorted((a.kit / "macros").glob("*.gds"))]
    with (a.kit / "signoff/ff/ep_ff.tsv").open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(rows) == len({r["endpoint"] for r in rows}) == 777
    native = (a.lane / "drc/check.rpt").read_text()
    counts = Counter(re.findall(r"^violation type: (.*)$", native, re.M))
    assert "CHECK_DONE" in (a.lane / "drc.job").read_text()
    result = {"kit": str(a.kit), "sha256": {str(f.relative_to(a.kit)): sha(f) for f in files},
              "router_5_2_route_json": json.loads(route_json.read_text())["detailedroute__route__drc_errors"],
              "native_6_final_odb": {"total":sum(counts.values()), "by_rule":counts},
              "merged_control":merged, "startpoint_classes":Counter(r["start_kind"] for r in rows),
              "extracted_clock_advance_ps":series(a.lane, "advance", (0,150,290,310,330,350)),
              "extracted_ideal_input_delay_increment_ps":series(a.lane/"data", "data", (0,320,416.5)),
              "placement_rc_inserted_hb4_per_bit":series(a.lane/"cell", "cells", (0,9,12,15))}
    result["placement_rc_inserted_bufx2_per_bit"] = series(a.lane/"buf", "cells", (16,20,24,28))
    result["placement_rc_inserted_bufx2_per_bit"].update(series(a.lane/"buf_long", "cells", (32,34,36)))
    result["placement_rc_inserted_rvt_bufx2_per_bit"] = series(a.lane/"buf_rvt", "cells", (26,30,34))
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
