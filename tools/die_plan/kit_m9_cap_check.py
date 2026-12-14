#!/usr/bin/env python3
"""kit_m9_cap_check: G0 check for S81 / KV kits (OWNER rule: signals M2-M9): config.mk MAX_ROUTING_LAYER and OT_CONS_SIGNAL_MAX (when present)
must be M9 or higher.  Fresh kits are generated with MAX_ROUTING_LAYER = partition_signal_max (default M7, M8 with face_layers); OT_CONS_MAX_LAYER=M9
in the wave env is ignored.  Fix: plan layer_budget.stack_layers = 13 (or OT_GEN_STACK13=1 at generation), or for a finished kit
lanes/evidence/S81-DSDV/tools/m9apply.py KIT.  NOTE: M9 is a VERTICAL layer, so raising the cap does not fix horizontal (H) overflow.
    python3 -I kit_m9_cap_check.py KIT [KIT ...]     exit 1 on any finding"""
import re, sys
from pathlib import Path
HINT = ("raise the cap: plan layer_budget.stack_layers = 13 / OT_GEN_STACK13=1 at generation, or lanes/evidence/S81-DSDV/tools/m9apply.py KIT "
        "(M9 is vertical: this adds vertical capacity only, not horizontal)")
def _n(layer):
    m = re.fullmatch(r"M(\d+)", layer.strip())
    return int(m[1]) if m else None
def kit_findings(kit, need=9):
    p = Path(kit) / "config.mk"
    try:
        cfg = p.read_text(errors="replace")
    except OSError:
        return [f"m9_cap: {p} unreadable"]
    out = []
    for key, required in (("MAX_ROUTING_LAYER", True), ("OT_CONS_SIGNAL_MAX", False)):
        v = re.findall(r"(?m)^(?:override\s+)?export\s+%s\s*=\s*(\S+)" % key, cfg)
        if not v:
            if required:
                out.append(f"m9_cap: {p} has no {key}")
            continue
        n = _n(v[-1])
        if n is None or n < need:
            out.append(f"m9_cap: {key} = {v[-1]} in {p} is below M{need} (signals must be M2-M9); {HINT}")
    return out
if __name__ == "__main__":
    bad = [f for k in sys.argv[1:] for f in kit_findings(k)]
    print("\n".join(bad) or "m9_cap: ok")
    sys.exit(1 if bad else 0)
