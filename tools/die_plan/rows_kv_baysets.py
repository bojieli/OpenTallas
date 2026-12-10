#!/usr/bin/env python3
"""rows_kv_baysets.py PLAN_IN PLAN_OUT REPORT [--types REGEX] [--halo-um U]   (KV-AREA-HUB 12-09; script row for row_gate)

Sets the plan key clock.die_bays_macro_halo_um (default 4.0 um, COORD 12-09) on the REBUILT KV types, so their kits keep the die clock bays 4.0 um off
every fixed macro face (gen_phys -> DIE_BAYS_MACRO_HALO_UM -> die_bays.tcl).  Nothing else changes.  Default types: the 5 hub types, every pv
type and the 8 hgi row types (v1 x2, v3..v8); the types that keep their kit plan (pc, hg tap-free, hroot, io_cor, phy, sys_SD, hgi, hgi_v2) are
left alone.  Idempotent.  FAILING self-check: every selected type carries the key after the row, and nothing but that key differs."""
import copy
import json
import re
import sys
from pathlib import Path

TYPES = r"^kv3_(hub_(Wi|Ei|Wo|Eo|C)$|pv|hgi_v1__cl|hgi_v[345678]$)"
HALO_UM = 4.0
KEY = "die_bays_macro_halo_um"


def main(argv):
    rest, rx_s, halo = list(argv), TYPES, HALO_UM
    for flag in ("--types", "--halo-um"):
        while flag in rest:
            i = rest.index(flag)
            if i + 1 >= len(rest):
                raise SystemExit("KV_BAYSETS: %s needs a value" % flag)
            val = rest[i + 1]
            del rest[i:i + 2]
            if flag == "--types":
                rx_s = val
            else:
                halo = float(val)
    if len(rest) != 3 or not halo > 0:
        raise SystemExit("KV_BAYSETS: want PLAN_IN PLAN_OUT REPORT [--types RE] [--halo-um U>0]")
    pin, pout, report = rest
    plan = json.loads(Path(pin).read_text())
    rx = re.compile(rx_s)
    before = copy.deepcopy(plan["partition_types"])
    sel = sorted(t for t, v in plan["partition_types"].items() if rx.search(t) and v.get("clock") is not None)
    if not sel:
        raise SystemExit("KV_BAYSETS: no type matches %s" % rx_s)
    changed = []
    for tn in sel:
        ck = plan["partition_types"][tn]["clock"]
        if ck.get(KEY) != halo:
            ck[KEY] = halo
            changed.append(tn)
    bad = []
    for tn in plan["partition_types"]:
        x, y = copy.deepcopy(before[tn]), copy.deepcopy(plan["partition_types"][tn])
        (x.get("clock") or {}).pop(KEY, None)
        (y.get("clock") or {}).pop(KEY, None)
        if x != y or (tn in sel and plan["partition_types"][tn]["clock"].get(KEY) != halo) or (tn not in sel and before[tn] != plan["partition_types"][tn]):
            bad.append(tn)
    Path(pout).write_text(json.dumps(plan, separators=(",", ":")) + "\n")
    Path(report).write_text(json.dumps(dict(row="KV-BAYSETS", halo_um=halo, selected=sel, changed=changed, self_check=bad), indent=1) + "\n")
    print("KV_BAYSETS halo %.2f um on %d type(s), %d changed" % (halo, len(sel), len(changed)), flush=True)
    if bad:
        raise SystemExit("KV_BAYSETS self-check failed: %s" % bad[:6])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
