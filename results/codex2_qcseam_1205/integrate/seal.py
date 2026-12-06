"""Seal an integrated target measurement against the historical QC port inventory."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import socket

from check_trial import evaluate
from verify_bits import audit, digest

parser = argparse.ArgumentParser(description=__doc__)
for name in ("trial", "reference", "labels", "report"):
    parser.add_argument(name, type=Path)
a = parser.parse_args()
run = a.trial/"measure"
j = json.loads((run/"die_sta.json").read_text())
labels = json.loads(a.labels.read_text())
if len(labels) != 123:
    raise ValueError("expected 123 historical groups")
checked = evaluate(j, labels)
bits = audit(run, a.reference)
if (bits["groups"], bits["bits"]) != (123, 50489):
    raise ValueError("wrong historical bit coverage")
tree = Path(j["spine_tree"]["dir"])
hashes = {str(p): digest(p) for p in (tree/"ctree.v",tree/"ctree.spef",a.trial/"spec.json",
                                      run/"die_top_ctree.v",run/"die_sta.json",run/"seam_cells.v",run/"stitch/stitch.spef")}
if (hashes[str(tree/"ctree.v")] != "11668344bd91cd0a567fe1286c346b0d2f80bb857a11a3e98fbe1ce07f98d73a" or
    hashes[str(tree/"ctree.spef")] != "23628e473a677ec8d8a07fcd3e34c7ca8c312b0b9faf3ef71938918b9d9f9658"):
    raise ValueError("unexpected integrated tree")
stats={}
for name in sorted(set(labels.values())):
    rows = [r for g,r in checked.items() if labels[g]==name]
    stats[name] = dict(groups=len(rows), bits=sum(r["TT"]["bits"] for r in rows),
                       passing=sum(r["timing"]=="PASS" for r in rows),
                       tt_ps=min(r["TT"]["worst_ps"] for r in rows), ff_ps=min(r["FF"]["worst_ps"] for r in rows))
logs={}
for c in ("FF","TT"):
    lines=(run/f"sta_ilm_{c}.log").read_text().splitlines()
    warnings=Counter(m[1] for line in lines if (m:=re.match(r"Warning (\d+):",line)))
    logs[c]=dict(warnings=warnings, errors=[line for line in lines if re.match(r"Error(?: \d+)?:",line)])
count = sum(line.lstrip().startswith("HB4xp67_ASAP7_75t_R qcseco_") for line in (run/"seam_cells.v").open())
evidence=dict(host=socket.gethostname(), run=str(run.resolve()), scope="Historical QC parent seam targets; partial parent", 
    pass_all=bits["all_pass"] and all(row["timing"]=="PASS" for row in checked.values()),
    period_ps=j["period_ps"], setup_uncertainty_ps=j["unc_setup_ps"], hold_uncertainty_ps=j["unc_hold_ps"],
    instances=len(j["instances"]), module_types=len(j["abstracts"]), hb4_count=count, classes=stats, bits=bits,
    sha256=hashes, logs=logs, native_verdict=j["verdict"], router_drc=None, fresh_drt=None,
    all_layer_short_scan=None, routed_export=None, count_alignment="PENDING", equivalence="PENDING")
with a.report.open("x") as out:
    json.dump(evidence,out,indent=2)
    out.write("\n")
print(json.dumps({k:evidence[k] for k in ("scope","pass_all","classes")}))
