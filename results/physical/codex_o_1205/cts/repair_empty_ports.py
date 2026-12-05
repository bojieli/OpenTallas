"""Skip only two proven load-free child ports in the physical clock sink walk."""
from pathlib import Path
kit, = Path("matched").glob("col*")
receipt = Path("cts_fail2/trace.job").read_text()
assert "WING_PORT clk 0 " in receipt and "WING_PORT clk_t1 0 " in receipt
for name, inst in (("clk_c0", "u_ha"), ("clk_c1", "u_hb"), ("clk_c2", "u_c")):
    assert f"WING_PORT {name} 1 u_bound.{inst}/clk" in receipt
p = kit / "tap_balance.tcl"
s = p.read_text()
anchor = "      if {[tb_is_buf $i]} {"
assert s.count(anchor) == 1
s = s.replace(anchor, """      # Routed armC ODB: clk and clk_t1 connect to zero child instance terminals.
      if {[[$i getMaster] getName] eq "ot_s81_bfwing__t1" && [[$it getMTerm] getName] in {clk clk_t1}} {
        continue
      }
""" + anchor)
tmp = p.with_suffix(".new")
tmp.write_text(s)
tmp.replace(p)
p = kit / "cts_post.tcl"
s = p.read_text().replace("write_db /work/codex_before_tap.odb", "write_db /work/codex_before_tap.odb\nwrite_sdc /work/codex_before_tap.sdc")
s = s.replace("uplevel #0 [list source [file join $cp_dir tap_balance.tcl]]", "uplevel #0 [list source [file join $cp_dir tap_balance.tcl]]\nwrite_db /work/codex_after_tap.odb\nwrite_sdc /work/codex_after_tap.sdc")
tmp = p.with_suffix(".new")
tmp.write_text(s)
tmp.replace(p)
