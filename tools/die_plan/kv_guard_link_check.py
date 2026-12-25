"""kv_guard_link_check: hub_Wi's guard may hold link faults only if a host reset raises none.

The hub_Wi parent with the generator step `guard_faults` (kv_hubwi_parent_stations.py) sends every link fault into the service
guard, which keeps it until a chip reset.  A KV link built with EPOCH_LRST = 0, the default in ot_qwen_d2d_sfm.sv, raises a link
fault after every host reset (tb_pair_epoch.sv), so the die would block at the first soft reset.  bind.py calls errors(B) in
every bind, after the leaf parameters of the plan and the die hook are applied.  It acts only on a plan with the hub_Wi part
and a tree whose parent carries the step.
"""
import re
from pathlib import Path

PARENT = "physical/die_plan/qwen_kvsys/bind/kv_host_wi/parent.sv"
STEP = re.compile(r"^\s*assign kvgf_raw\b", re.M)
LINK = re.compile(r"qkd_d2d_static(_ovl|_core)?_sfm\w*")
PART = "kv3_hub_Wi"


def value(raw):
    """a parameter as the elaborated netlist gives it: int, bit string or quoted text; None if it can't be read"""
    s = str(raw).strip().strip('"')
    if re.fullmatch(r"[01]{32}", s):
        return int(s, 2)
    return int(s) if re.fullmatch(r"-?\d+", s) else None


def errors(b):
    if not any(t.startswith(PART) for t in (b.plan.get("partition_types") or {})):
        return []
    p = Path(b.base) / PARENT
    if not p.is_file() or not STEP.search(p.read_text()):
        return []
    links = [c for c in b.F.cells if LINK.fullmatch(c.module)]
    if not links:
        return ["KV_GUARD_LINK the hub_Wi parent keeps link faults (guard_faults), but the KV link isn't in the bound netlist: "
                "EPOCH_LRST can't be read"]
    return [f"KV_GUARD_LINK {c.path} ({c.module}): EPOCH_LRST is {c.params.get('EPOCH_LRST', 'not set (default 0)')}, must be 1: "
            "a host reset would raise a link fault and hub_Wi's guard would block the die until a chip reset"
            for c in links if value(c.params.get("EPOCH_LRST", 0)) != 1]
