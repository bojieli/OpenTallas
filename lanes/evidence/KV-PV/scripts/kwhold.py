#!/usr/bin/env python3
"""COORD 12-08: hold every kv3_hub_* wave type (no new old-form M8 / no-bay hub builds). Under kit_wave.lock, atomic, backup."""
import fcntl, json, os, shutil, time
A = os.path.expanduser("~/coord/autopilot"); P = A + "/kit_wave.json"
with open(A + "/kit_wave.lock", "a") as lk:
    fcntl.flock(lk, fcntl.LOCK_EX)
    shutil.copy2(P, P + ".bak-kvpv-hubhold-1208")
    d = json.load(open(P)); h = d["dies"]["qwen_kvsys"].setdefault("hold_items", {})
    why = ("KV-PV 12-08 %s (COORD order): no new wave build of hub types (old form: M8, no die bays); KV dispatch builds hubs "
           "privately; release only for a bayed stack13 form from the C5/C6 plan") % time.strftime("%H:%M")
    for t in ("kv3_hub_C", "kv3_hub_Ei", "kv3_hub_Eo", "kv3_hub_Wi", "kv3_hub_Wo"):
        h[t] = why
    tmp = P + ".tmp-kvpv"; json.dump(d, open(tmp, "w"), indent=1); json.load(open(tmp)); os.replace(tmp, P)
    print("held", sorted(k for k in h if k.startswith("kv3_hub")))
