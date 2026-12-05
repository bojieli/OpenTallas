"""Verify the six independent placement-RC runs and summarize their worst paths."""
import hashlib
import json
import re
import sys
from pathlib import Path

assay = Path(sys.argv[1])
source = (assay / "p833/trial.sdc").read_bytes()
assert hashlib.sha256(source).hexdigest() == "4b0597ffcf3430293f5e72ddac8882cdc64b487d4eaab5cfea4f94a3ead58f19"
records = []
for period in (833, 1666, 2000):
    run = assay / f"p{period}"
    derived, count = re.subn(rb"(?m)^(create_clock [^\n]*?-period )833\.0000", lambda m: m[1] + f"{period}.0000".encode(), source)
    assert count == 32 and (run / "trial.sdc").read_bytes() == derived
    for corner, mode, threshold in (("TT", "max", -42), ("FF", "min", 0)):
        log = (run / f"{corner}.log").read_text()
        receipt = json.loads((run / f"libs_{corner}.json").read_text())
        assert receipt["status"] == "LOADED" and receipt["corner"] == corner and len(receipt["libraries"]) == 8
        assert receipt == json.loads((assay / "p833" / f"libs_{corner}.json").read_text())
        worst = float(re.search(rf"worst slack {mode}\s+([-\d.]+)", log)[1])
        rows = [s.split("\t") for s in (run / f"negative_{corner}.tsv").read_text().splitlines()]
        assert len(rows) == int(re.search(r"NEGATIVE_PATHS (\d+)", log)[1])
        if rows:
            assert abs(min(float(s) for a, b, s in rows) - worst) < 0.001
        failing = [(a, b) for a, b, s in rows if float(s) < threshold]
        record = dict(period_ps=period, corner=corner, worst_slack_ps=worst,
                      below_gate_endpoints=len({b for a, b in failing}), negative_paths=len(rows))
        if rows:
            record.update(worst_start=rows[0][0], worst_end=rows[0][1])
        records.append(record)
print(json.dumps(records, indent=2))
