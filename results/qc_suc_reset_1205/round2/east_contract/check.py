"""Verify the portable station evidence without fleet access."""
import gzip
import hashlib
import json
from pathlib import Path
import re

base=Path(__file__).parent
rec=json.loads((base/"receipt.json").read_text())
for corner in ("tt","ff"):
    log=gzip.decompress((base/f"{corner}_sta.log.gz").read_bytes()).decode()
    report=rec[corner]
    for kind,label in (("MIN","hold_ps"),("MAX","setup_ps")):
        result=re.search(rf"^SO PARENT_WNS_{kind} (.+)$",log,re.M)
        assert float(result[1])==report[label]
    assert "CONTRACT inputs=1036" in log and "CONTRACT_COMPLETE" in log
assert rec["tt"]["setup_ps"] >= -42 and rec["ff"]["hold_ps"] >= 0
assert rec["tt"]["base_setup_ps"]==-4.67 and rec["ff"]["base_hold_ps"]==-119.88
assert rec["ff"]["hold_violators"]==0 and rec["parent_earliest_ps"]==40
assert rec["view_complete"] and rec["parent_proof"]=="pending"
assert rec["router_drc"]==0 and rec["archive_pre_eco_log_drc"]==6
assert rec["merged"]=="PASS" and sum(rec["merged_counts"].values())==0
drc=gzip.decompress((base/"fresh_drc.rpt.gz").read_bytes())
assert drc.count(b"violation type: ")==rec["fresh_drc"]
assert hashlib.sha256(drc).hexdigest()==rec["fresh_report_sha256"]
assert len((base/"cores.txt").read_text().splitlines())==7
hashes=[line.split()[0] for line in (base/"hashes.txt").read_text().splitlines()]
assert hashes[:3]==hashes[3:]==[rec["hashes"][key] for key in ("odb","spef","def")]
print(f"Station child contract: TT {rec['tt']['setup_ps']} FF {rec['ff']['hold_ps']}; router {rec['router_drc']}, standalone {rec['fresh_drc']}, merged 0.")
