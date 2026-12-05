"""Check replay against recorded WNS and summarize ranked paths across clock groups."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import sys

kit, out, dest = (Path(a) for a in sys.argv[1:4])
record = json.loads((kit/"signoff/signoff.json").read_text())
def kind(master):
    if master == "port":
        return "port"
    if master.startswith(("DFF", "SDFF", "ASYNC", "LATCH")):
        return "register"
    if master.startswith("ot_sram"):
        return "SRAM"
    return master
def analyze(corner):
    src = out/f"census_{corner}"
    with (src/"top100.tsv").open() as f:
        paths = list(csv.DictReader(f,delimiter="\t"))
    with (src/"paths.tsv").open() as f:
        all_paths = list(csv.DictReader(f,delimiter="\t"))
    fields = list(paths[0])
    assert len(paths) == 100
    assert all(float(a["slack_ps"]) <= float(b["slack_ps"]) for a,b in zip(paths,paths[1:]))
    expected = record["checks"]["setup_tt" if corner=="tt" else "hold_ff"]["wns_ps"]
    assert abs(float(paths[0]["slack_ps"])-expected) < 0.02
    assert abs(min(float(r["slack_ps"]) for r in all_paths)-expected) < 0.02
    counts = Counter((kind(r["start_master"]),kind(r["end_master"])) for r in paths)
    with (dest/f"routed_{corner}_top100.tsv").open("w") as f:
        writer = csv.DictWriter(f,fieldnames=fields,delimiter="\t",lineterminator="\n")
        writer.writeheader()
        writer.writerows(paths)
    return {"ranked_paths":len(paths),"first_ps":float(paths[0]["slack_ps"]),"hundredth_ps":float(paths[-1]["slack_ps"]),
            "all_endpoint_rows":len(all_paths),"distinct_endpoints":len({r["endpoint"] for r in all_paths}),
            "below_gate_rows":sum(float(r["slack_ps"]) < (-42 if corner=="tt" else 0) for r in all_paths),
            "top100_start_to_end":{" to ".join(k):v for k,v in counts.items()},
            "all_rows_sha256":hashlib.file_digest((src/"paths.tsv").open("rb"),"sha256").hexdigest()}
print(json.dumps({c:analyze(c) for c in ("tt","ff")},indent=2))
