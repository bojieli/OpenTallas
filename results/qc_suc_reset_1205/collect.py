"""Collect the measured placement ECO and check it against the pinned control."""
import hashlib
import json
import re
import sys
from pathlib import Path

directory = Path(sys.argv[1])
pattern = re.compile(
    r"Startpoint: ([^\n]+).*?Endpoint: ([^\n]+).*?Path Group: ([^\n]+)"
    r".*?([-\d.]+)\s+slack \((?:MET|VIOLATED)\)", re.S
)
records = {}
hashes = {}
for state in ("base", "eco"):
    records[state] = {}
    for scope in ("capture", "launch", "overall"):
        path = directory / f"{state}_{scope}.txt"
        hashes[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
        paths = []
        for start, end, group, slack in pattern.findall(path.read_text()):
            paths.append(dict(start=start, end=end, group=group, setup_ps=float(slack)))
        worst = min(paths, key=lambda item: item["setup_ps"])
        records[state][scope] = worst
        if scope == "overall":
            # Keep boundary paths visible even when an internal path sets WNS.
            boundary = [p for p in paths if " port clocked by " in p["start"] + p["end"]]
            records[state]["worst_reported_port_path"] = min(boundary, key=lambda p: p["setup_ps"])

for scope in ("capture", "launch"):
    for field in ("start", "end"):
        assert records["base"][scope][field] == records["eco"][scope][field]
assert "u_rrl_32" in records["base"]["capture"]["start"]
assert "u_rsl1." in records["base"]["capture"]["end"]
assert "u_rsl2." in records["base"]["launch"]["end"]
assert records["eco"]["capture"]["setup_ps"] >= -42
assert records["eco"]["launch"]["setup_ps"] < -42
assert abs(records["base"]["overall"]["setup_ps"] + 512.45) < 0.1
log = (directory / "probe.log").read_text()
assert len(re.search(r"^BYPASS (.+)$", log, re.M)[1].split()) == 13
assert "LEGALIZED sink=" in log
print(json.dumps({"stage": "3_place", "frame": "TT, ideal clocks, placement parasitics",
                  "reports_sha256": hashes, "measurements": records}, indent=2))
