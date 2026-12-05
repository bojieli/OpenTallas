"""Join the existing station export, timing, router and merged records to our fresh DRC."""
import hashlib
import json
from pathlib import Path
import re
import sys

def load(path):
    return json.loads(path.read_text())

def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

archive, merged, fresh = map(Path, sys.argv[1:])
gates = load(archive/"gates.json")
sigfile = archive/"kit"/Path(gates["signoff_record"]).parent.name/"signoff.json"
sig = load(sigfile)
dbsha = (fresh/"odb.sha256").read_text().split()[0]
m = load(merged/"record.json")
assert dbsha == m["odb_sha256"] and digest(sigfile).startswith("ff5acd0258")
router = load(archive/"logs/5_2_route.json")["detailedroute__route__drc_errors"]
assert router == sig["route"]["drc"]
fresh_log = (fresh/"fresh.log").read_text()
assert "CHECK_COMPLETE" in fresh_log
fresh_count = (fresh/"drc.rpt").read_text().count("violation type: ")
assert fresh_count == int((fresh/"count.audit.txt").read_text())
counts = {k:m["mgd"][k] for k in ("new_parent","new_hardcore","new_unchecked")}
sel = load(merged/"mgd_cmd.json")
report = {
    "type": gates["type"], "odb_sha256": dbsha, "signoff_sha256": digest(sigfile),
    "tt_setup_ps": sig["checks"]["setup_tt"]["wns_ps"],
    "ff_hold_ps": sig["checks"]["hold_ff"]["wns_ps"],
    "ff_sdc_hold_ps": sig["checks"]["hold_ff"]["sdc_wns_ps"],
    "ff_violators": sig["checks"]["hold_ff"]["violators"],
    "ff_overlay": sig["checks"]["hold_ff"]["overlay"],
    "parent_qualification": sig["parent_qualification"]["status"],
    "router_drc": router, "fresh_final_odb_drc": fresh_count,
    "fresh_report_sha256": digest(fresh/"drc.rpt"),
    "merged_verdict": m["verdict"], "merged_counts": counts,
    "merged_allow_empty":sel[sel.index("--allow-empty")+1],
    "core_view_match":m["exact"], "view_complete":gates["view_complete"],
    "routed_lec":gates["routed_lec"], "source_archive": str(archive),
    "merged_record": str(merged/"record.json")
}
assert report["tt_setup_ps"] == -4.83 and report["ff_hold_ps"] == 10.07
assert router == 0 and sum(counts.values()) == 0 and report["view_complete"]
print(json.dumps(report, indent=2))
