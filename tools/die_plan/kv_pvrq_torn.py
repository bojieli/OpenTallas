# kv_pvrq_torn.py BINDDIR PLAN [--emit TABLE.json] : the boot compiler's pvrq guard (kv_boot_v36.path_members law: landed_stages + sink input pipe of
# pr_t and pr_valid of one vport must be ONE value) checked on a bind; exit 3 on any torn face.  --emit writes the pad table
# (shorter member padded up to the longer) the row rows_kv_pvrq_pad.py applies.
import json, re, sys
B, PLAN = sys.argv[1], sys.argv[2]
emit = sys.argv[sys.argv.index("--emit") + 1] if "--emit" in sys.argv else None
d = json.load(open(B + "/bus_groups.json"))
import os
plan = json.load(open(PLAN))
pf = B + "/bind_core_input_pipe.json"
pipes = json.load(open(pf)) if (os.path.isfile(pf) and "--from-plan" not in sys.argv) else None      # the pre-pass bind has no pipe file: use the plan's sink relay_depth rows (D = pipe cycles)
parts = {p["name"]: p["type"] for p in plan["partitions"]}
faces = {}
for g in d["landing"]:
    m = re.fullmatch(r"vport_(\w\w)_(\d)", g["sink"])
    if not m:
        continue
    for mem in g["members"]:
        if mem["sink_port"] in ("pr_t", "pr_valid") and re.fullmatch(r"pvw_\d__u_ctl\.req_\w+", mem["source"]):
            if pipes is not None:
                pp = {pipes.get("%s.%s[%d]" % (g["sink"], mem["sink_port"], i), 0) for lo, hi in mem["sink_bits"] for i in range(lo, hi + 1)}
            else:
                rd = plan["partition_types"][parts[g["sink_part"]]].get("relay_depth") or []
                pp = {sum(int(r["D"]) for r in rd if r.get("side") == "sink" and r.get("inst") == "vport_" + m[1][0] and r.get("port") == mem["sink_port"])}
            faces.setdefault((m[1], m[2]), []).append(dict(port=mem["sink_port"], landed=mem["landed_stages"], pipe=max(pp), pipes=sorted(pp), lane=mem["lane"], bits=mem["sink_bits"][0], part=g["sink_part"], type=parts[g["sink_part"]], stack=m[1]))
torn, table = 0, []
for k, ms in sorted(faces.items()):
    arr = {x["port"]: x["landed"] + x["pipe"] for x in ms}
    ok = len(set(arr.values())) == 1
    print("FACE", k, "OK" if ok else "TORN", arr, "" if ok else [(x["port"], x["type"], x["lane"]) for x in ms])
    if not ok:
        torn += 1
        lo = min(ms, key=lambda x: x["landed"] + x["pipe"])
        table.append(dict(face="pvrq_%s_%s" % k, type=lo["type"], inst="vport_" + lo["stack"][0], port=lo["port"], bits=lo["bits"], lane=lo["lane"],
                          add=max(arr.values()) - arr[lo["port"]], was_pipe=lo["pipe"], ingress_bus="i_pvw__u_ctl_" + ("req_t" if lo["port"] == "pr_t" else "req_valid")))
print("TORN faces", torn, "of", len(faces))
if emit:
    json.dump(table, open(emit, "w"), indent=1)
sys.exit(3 if torn else 0)
