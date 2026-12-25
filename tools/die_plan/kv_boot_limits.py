# kv_boot_limits.py BINDDIR [--qk N] [--compiler ROOT] : the pair-image compile's own boot-age limits on a bind, calling the token tools (no private copy):
# D_RL <= 255 (image_ages error), pair FIRST_INPUT_AGE <= 255, every vport RT <= 95, D_QK >= 0 (main variant: bound QK_ISSUE_AGE).  exit 3 on any violation, 2 on a tool error.
import gzip, json, os, sys, subprocess
a = sys.argv
B = os.path.realpath(a[1])
ROOT = a[a.index("--compiler") + 1] if "--compiler" in a else os.environ.get("OT_KV_BOOT_ROOT") or os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
QK = int(a[a.index("--qk") + 1]) if "--qk" in a else 37
BV = ROOT + "/physical/die_plan/qwen_kvsys/boot_v36"
for p in (BV + "/kv_boot_v36.py", ROOT + "/tools/qwen_kv_die/kv_bootage.py", B + "/bus_groups.json", B + "/bind_core_input_pipe.json"):
    if not os.path.isfile(p):
        print("BOOTLIMITS ERROR missing", p); sys.exit(2)
sys.path[:0] = [ROOT + "/tools/qwen_kv_die", BV]
import kv_boot_v36 as KB, kv_static_params as KP, kv_bootage as BA
cs = os.environ.get("OT_KV_CORE_SPLITS") or ROOT + "/physical/die_plan/qwen_kvsys/plan_of_record/asbuilt_a5t9_g6_static_io_pc_pv_1126_ace5b3.json"
G = KB.Groups(B + "/bus_groups.json", KB.load_splits(cs if os.path.isfile(cs) else None))
sm = json.load(gzip.open(BV + "/asbuilt_rtl6/static_model.json.gz"))
paths, torn = {}, []
for k, v in sm["static_schedule"]["paths"].items():
    try:
        paths[k] = KB.bound_value(v, KB.path_members(G, k), k)[0]
    except ValueError as e:
        torn.append(str(e)[:160]); paths[k] = None
sched = KP.schedule(paths, face_land_fin=1)
img = BA.image_ages(sched, dict(ECTL_QK_ISSUE_AGE=QK))
bad = []
if torn: bad.append("torn / unresolved paths: %s" % torn[:3])
if img.get("error"): bad.append(img["error"])
rt = {k: v["RT"] for k, v in sched["vport"].items() if v["RT"] is not None}
over = {k: v for k, v in rt.items() if v > BA.BOUNDS["VPORT_RT"]}
if over: bad.append("vport RT > %d on %d of %d ports (max %d)" % (BA.BOUNDS["VPORT_RT"], len(over), len(rt), max(rt.values())))
fia = sched["pv"]["FIRST_INPUT_AGE"]
if fia is None or fia > BA.BOUNDS["PV_FIRST_INPUT_AGE"]: bad.append("FIRST_INPUT_AGE %s > %d (RL %s, need RL <= 254)" % (fia, BA.BOUNDS["PV_FIRST_INPUT_AGE"], sched["pv"]["RL"]))
dqk = (img.get("ages") or {}).get("attn", {}).get("D_QK")
if dqk is not None and dqk < 0: bad.append("D_QK %s < 0" % dqk)
print("BOOTLIMITS RL %s FIRST_INPUT_AGE %s RT max %s min %s D_QK %s W %s" % (sched["pv"]["RL"], fia, max(rt.values()) if rt else None, min(rt.values()) if rt else None, dqk, sched["pv"]["W"][:1] + sched["pv"]["W"][-1:]))
for b in bad: print("BOOTLIMITS FAIL", b)
print("BOOTLIMITS", "FAIL %d" % len(bad) if bad else "PASS")
sys.exit(3 if bad else 0)
