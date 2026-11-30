"""C-RELAYDEPTH-MODNAME: bound module file of a plan type in a bind out/rtl.  A module of its own, outside bind_tool_stamp.GENERATORS:
wire_pipe.py (never pinned) called relay_depth.bound_file (a pinned generator), so every bind stamped before that function existed had its
pin set refused (KW_BIND_PIN_SKEW) and its kits fell back to the whole bind rt (KV core8n 11-29: gen died on FREG-DECL, kit tool fixes
never reached a kit)."""
from pathlib import Path


def bound_file(bound_dir, tn, t):
    """bind emits one file per MODULE (the plan type's `module`, e.g. kv3_pc_v3 -> kv3_pc_v3_part.sv), so try <type>_bound.sv, <type>.sv,
    <module>.sv and <type>_part.sv in that order; no hit returns <type>.sv (the caller reports it as missing)."""
    d = Path(bound_dir)
    names = [f"{tn}_bound.sv", f"{tn}.sv"]
    mod = (t or {}).get("module")
    if mod:
        names += [f"{mod}_bound.sv", f"{mod}.sv"]
    names.append(f"{tn}_part.sv")
    return next((d / n for n in names if (d / n).is_file()), d / f"{tn}.sv")
