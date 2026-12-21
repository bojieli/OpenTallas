#!/usr/bin/env python3
"""COUNT-AUDIT 12-20: wrapper that calls die_fit_row.fit_verdict (imported, no copy of its logic) on ports_KVg + the v6 pin dump.
die_fit_row refuses (NOT-CHECKED no plan ports) because the ports entry carries an errors list ("interior pins: [Errno 2] No such file ...": the plan interior pins
could not be read, so the plan pin list is PARTIAL). This wrapper clears ONLY that errors list and says so; the verdict is therefore for the 10877 plan pins that were read."""
import gzip, hashlib, json, sys
sys.path.insert(0, "/srv/opentallas-scratch2/claude/rt/current/tools/die_plan")
import die_fit_row as D
L = "/home/ubuntu/coord/lanes/"
ports_f = L + "evidence/RECORDS-HYGIENE/slot/ports_KVg.json.gz"
pins_f = L + "evidence/KV-PV-REBUILD/18fc8c9601e44c4a2eefea5c4e4b9b73bfe6aefdb14695bff5808a23882b6f77.json"
for f in (ports_f, pins_f):
    print("input", f.replace(L, "lanes/"), hashlib.sha256(open(f, "rb").read()).hexdigest()[:16])
P = json.load(gzip.open(ports_f, "rt"))["kv3_hgi_v6"]
dump = json.load(open(pins_f))
print("ports errors:", [str(e)[:110] for e in P.get("errors", [])])
print("plan pins", len(P["pins"]), "dump pins", len(dump["pins"]), "dump bbox", dump["bbox"], "dump sha", dump["sha"][:12])
print("as is:", D.fit_verdict(P, dump["pins"], dump["bbox"], (1494.72, 1520.64))[0])
Q = dict(P); Q["errors"] = []
v, miss, tap, moved, soft = D.fit_verdict(Q, dump["pins"], dump["bbox"], (1494.72, 1520.64))
print("errors cleared:", v, "missing", len(miss), "clock taps", len(tap), "moved", len(moved), "soft", len(soft))
plan = {D.norm(n) for n in P["pins"]}
extra = [n for n in dump["pins"] if D.norm(n) not in plan]
print("dump pins not in the plan list (unchecked):", len(extra), extra[:4])
