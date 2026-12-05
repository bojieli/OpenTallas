"""Validate and summarize two routed timing sessions against matching export geometry."""
from pathlib import Path
import json
import re
import sys
import hashlib
from collections import Counter

root, kit, archive, merged = map(Path, sys.argv[1:])
def load(path):
    return json.loads(path.read_text())
def read_corner(corner):
    log = (root/corner/"sta.log").read_text()
    assert "CONTRACT_COMPLETE" in log and "SO OVERLAY applied" in log
    number = lambda key: float(re.search(r"^SO "+key+r" ([+-]?[\d.]+)$", log, re.M).group(1))
    count = int(re.search(r"CONTRACT inputs=(\d+)", log).group(1))
    latency = re.search(r"^SO FF_VCLK applied .* latency_ps ([\d.]+)",log,re.M).group(1)
    return {"ports":count, "vclk_ps":float(latency), "base_setup_ps":number("STD_WNS_MAX"),
            "base_hold_ps":number("STD_WNS_MIN"), "setup_ps":number("PARENT_WNS_MAX"),
            "hold_ps":number("PARENT_WNS_MIN"), "hold_violators":int(number("PARENT_NVIOL_MIN"))}
def router(path):
    return load(path)["detailedroute__route__drc_errors"]
sig=load(kit/"signoff/signoff.json")
gates=load(archive/"gates.json")
hashes=[row.split()[0] for row in (root/"hashes.txt").read_text().splitlines()]
assert len(hashes)==6 and hashes[:3]==hashes[3:]
rec=load(merged/"record.json")
assert rec["odb_sha256"]==hashes[0] and rec["mgd"]["parent_def_sha256"]==hashes[2]
kit_drc=router(next(kit.glob("run/logs/asap7/*/base/5_2_route.json")))
assert kit_drc==sig["route"]["drc"]
assert "CHECK_COMPLETE" in (root/"drc/drc.log").read_text()
report=(root/"drc/drc.rpt").read_bytes()
drc=Counter(re.findall(r"^violation type: (.+)$",report.decode(),re.M))
tt, ff = (read_corner(c) for c in ("tt","ff"))
assert tt["base_setup_ps"] == -4.67 and ff["base_hold_ps"] == -119.88
assert tt["ports"]==ff["ports"] and tt["ports"] >= 1036
assert tt["setup_ps"] == tt["base_setup_ps"]
cmd=load(merged/"mgd_cmd.json")
print(json.dumps({"type":gates["type"],"period_ps":833,"parent_earliest_ps":40,
    "parent_proof":"pending","tt":tt,"ff":ff,"hashes":dict(zip(["odb","spef","def"],hashes)),
    "router_drc":kit_drc,"archive_pre_eco_log_drc":router(archive/"logs/5_2_route.json"),
    "fresh_drc":sum(drc.values()),"fresh_by_rule":dict(drc),"fresh_report_sha256":hashlib.sha256(report).hexdigest(),
    "merged":rec["verdict"],"merged_counts":{k:rec["mgd"][k] for k in ("new_hardcore","new_parent","new_unchecked")},
    "empty_masters_regex":cmd[cmd.index("--allow-empty")+1],"exact_core_geometry":rec["exact"],
    "view_complete":gates["view_complete"],"routed_lec":gates["routed_lec"]},indent=2))
