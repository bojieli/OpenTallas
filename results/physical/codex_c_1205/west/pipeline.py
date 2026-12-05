"""Insert three full-width stages downstream of the existing ft6 station.

Run on a private D1 west kit before synthesis. Fixed register coordinates interpolate
the real landing Q rectangles and column-side output sites. All dimensions are um.
"""
import json
import re
import sys
from pathlib import Path

kit = Path(sys.argv[1])
rtl = kit / "rtl/kv3_hgland_w.sv"
source = rtl.read_text()
old = ".q(b_ft6_o[1055:0]), .eq(b_ft6_o[1056]));"
assert source.count(old) == 1
declarations = "\n".join(f"    wire [1056:0] rank_{i};" for i in range(3))
source = source.replace("    ot_dp_st #(.W(1056)) u_ft_ft6_o_0", declarations +
                        "\n    ot_dp_st #(.W(1056)) u_ft_ft6_o_0")
source = source.replace(old, ".q(rank_0[1055:0]), .eq(rank_0[1056]));")
stages = []
for i in range(1, 4):
    before = f"rank_{i-1}"
    after = "b_ft6_o" if i == 3 else f"rank_{i}"
    stages.append(f"    ot_dp_st #(.W(1056)) u_ft6_rank_{i} (.clk(clk), .rst_n(rst_n),\n"
                  f"        .d({before}[1055:0]), .ea({before}[1056]), .q({after}[1055:0]), .eq({after}[1056]));")
rtl.write_text(source.replace("endmodule", "\n".join(stages) + "\nendmodule"))

lef = next((kit/"macros").glob("*.lef")).read_text()
qy = {}
for bit, ymin, ymax in re.findall(r"  PIN q\[(\d+)\]\n.*?LAYER M4 ;\s+RECT\s+\S+ (\S+) \S+ (\S+) ;", lef, flags=re.S):
    qy[int(bit)] = 108.012 + 0.5 * (float(ymin) + float(ymax))
by = {p["bit"]: p["y"] for p in json.loads((kit/"pins.json").read_text()) if p["bus"] == "b_ft6_o"}
assert set(qy) == set(by) == set(range(1057))
# Keep all fixed DFFs at least two x-pitches apart across neighboring y rows.
lines = []
for rank in range(4):
    inst = "u_ft_ft6_o_0" if rank == 0 else f"u_ft6_rank_{rank}"
    fraction = (rank+1) / 4.05
    for bit in range(1057):
        x = 60 + (bit % 8) * 4.32 + 1.08 * rank
        y = qy[bit] + fraction * (by[bit]-qy[bit])
        reg = "eq" if bit==1056 else f"q\\[{bit}\\]"
        lines.append(f"{{{inst}/{reg}}} {x:.4f} {y:.4f}")
(kit/"rank_sites.tsv").write_text("\n".join(lines)+"\n")
(kit/"rank_place.tcl").write_text("""set block [ord::get_db_block]
set dbu [$block getDbUnitsPerMicron]
set rows [$block getRows]
set site [[lindex $rows 0] getSite]
set sx [$site getWidth]
set sy [$site getHeight]
set orient {}
foreach row $rows {dict set orient [lindex [$row getOrigin] 1] [$row getOrient]}
set x0 [[$block getCoreArea] xMin]
set y0 [[$block getCoreArea] yMin]
set sites [open /work/rank_sites.tsv]
set hit 0
while {[gets $sites line] >= 0} {
    lassign $line reg x y
    set suffix [expr {[string match */eq $reg] ? {$_DFF_PN0_} : {$_DFF_P_}}]
    set cell [$block findInst "${reg}${suffix}"]
    if {$cell eq "NULL"} {error "missing physical rank cell $reg"}
    set ix [expr {$x0 + round(($dbu*$x-$x0)/$sx)*$sx}]
    set iy [expr {$y0 + round(($dbu*$y-$y0)/$sy)*$sy}]
    $cell setOrient [dict get $orient $iy]
    $cell setLocation $ix $iy
    $cell setPlacementStatus FIRM
    incr hit
}
close $sites
if {$hit != 4228} {error "placed $hit rank cells"}
puts "FT6 physical pipeline $hit bit sites installed"
""")
with (kit/"config.mk").open("a") as f:
    f.write("\nexport PRE_GLOBAL_PLACE_TCL = /work/rank_place.tcl\n")
sdc = kit/"constraint.sdc"
s = sdc.read_text()
s = s.replace("0.0000 -setup", "60.0000 -setup").replace("-setup 0.0000", "-setup 30.0000")
sdc.write_text(s)
lint = kit/"sdc_lint.json"
d = json.loads(lint.read_text())
d["unc_setup_ps"] = 60.
lint.write_text(json.dumps(d,indent=2)+"\n")
