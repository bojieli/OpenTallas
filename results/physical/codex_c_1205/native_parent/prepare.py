"""Build a separate full type preserving all native FT6 cycles at 1666 ps."""
import os
import re
import sys
from pathlib import Path
root = Path(sys.argv[1])
kit = root / "native_parent"
base = root / "hier_parent"
clock = root / "hier_bound"
control = root / "controls"
for name in ["rtl", "macros", "bench"]:
    (kit/name).mkdir(exist_ok=True,parents=True)
def link(source, target):
    if not target.exists():
        os.link(source, target)
for path in (base/"macros").glob("*"):
    link(path,kit/"macros"/path.name)
for name in ["make_tracks.tcl","pdn.tcl","macro_place.tcl","setRC_rcx.tcl","adder_map_dontuse.v","core_taps.txt","clock_taps.tcl","landing_exports.tcl"]:
    link(clock/name,kit/name)
for n in ["oracle.sv","ring1560.sv"]:
    link(base/"bench"/n, kit/"bench"/n)
tb = (base/"bench/tb.sv").read_text()
assert tb.count("{ep6[2],delayed6[2]}") >= 2
(kit/"bench/tb.sv").write_text(tb.replace("{ep6[2],delayed6[2]}","g_ft6_o"))
for src in (base/"rtl").glob("*.sv"):
    target = kit/"rtl"/src.name
    if src.name=="kv3_hgland_w.sv":
        s=src.read_text()
        a=s.index("    wire [1056:0] rank_0;")
        b=s.index("    wire [3:0] raw_reset",a)
        first=next(l for l in s[a:b].splitlines() if " u_ft_ft6_o_0 " in l)
        target.write_text(s[:a]+first.replace("rank_0","b_ft6_o")+"\n\n"+s[b:])
    elif src.name=="kv3_hgi_part.sv":
        s=src.read_text()
        clocks=re.findall(r"^place_pin -pin_name (clk_[ct]\d+) ",(base/"d1_canonical_from_plan.tcl").read_text(),re.M)
        missing=[c for c in clocks if not re.search(r"input\s+wire\s+"+c+r"\b",s)]
        assert len(missing)==82
        s=s.replace("    input  wire clk,", "    input  wire clk,\n" + "".join(f"    input wire {c},\n" for c in missing),1)
        s=s.replace(".a_bt_i(1559'b0)",".a_bt_i(bt[3])").replace(".a_be_i(32'b0)",".a_be_i(be[3])")
        target.write_text(s)
    else:
        link(src,target)
(kit/"io.tcl").write_text((base/"d1_canonical_from_plan.tcl").read_text()+(control/"strap_sites.tcl").read_text())
cfg=(clock/"config.mk").read_text().replace("codex_hier_bound","codex_native1666")
# The 18 fixed macros occupy most of this floorplan. The remaining 60k movable
# cells occupy less than 2% of the die. Avoid filling a sparse routing channel
# with virtual placer filler at 55% throughout convergence.
cfg=cfg.replace("PLACE_DENSITY = 0.55","PLACE_DENSITY = 0.18")
(kit/"config.mk").write_text(cfg)
