"""Preserve the falling-edge reader START flops at synthesis like their positive-edge counterparts."""
import re
import sys
from pathlib import Path
kit=Path(sys.argv[1])
rtl=kit/"rtl/negative_relays.sv"
s,n=re.subn(r"(?m)^module ot_dp_landing_relay(_rep)?_neg",r"(* keep_hierarchy *)\nmodule ot_dp_landing_relay\1_neg",rtl.read_text())
assert n==2
s,n=re.subn(r"output reg q\);",r"(* keep *) output reg q);",s)
assert n==1
rtl.write_text(s)
config=kit/"config.mk"
s=config.read_text()
assert "GLOBAL_PLACEMENT_ARGS" not in s
config.write_text(s+"\nexport GLOBAL_PLACEMENT_ARGS = -bin_grid_count 256 -initial_place_max_iter 4\n")
