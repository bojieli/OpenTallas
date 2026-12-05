"""Recover the active edge of clock-only wing entries from their actual routed child masters."""
import hashlib,json,re
from pathlib import Path

root=Path.cwd()
kit,=root.glob("matched/col*")
wing=Path(Path("paths").read_text().splitlines()[1])
receipts={}
for c in ("tt","ff"):
    lib=wing/"macros"/f"ot_v41_bf16_half_{c}.lib"
    kinds=re.findall(r'related_pin\s*:\s*"clk";\s*timing_type\s*:\s*(\w+)',lib.read_text())
    assert set(kinds)=={"hold_rising","setup_rising","rising_edge"} and len(kinds)==587
    receipts[c]={"sha256":hashlib.sha256(lib.read_bytes()).hexdigest(),"arcs":len(kinds)}
taps=(wing/"core_taps.txt").read_text().splitlines()
for tap,inst in [("clk_c0","u_ha"),("clk_c1","u_hb")]:
    assert any(line.split()[:3]==[tap,"u_bound."+inst,"*"] for line in taps),(tap,taps)
for c in ("tt","ff"):
    log=(root/"edge_witness"/(c+".log")).read_text()
    assert "CONFIRMED u_ha clk_c0 rise" in log and "CONFIRMED u_hb clk_c1 rise" in log
p=kit/"clock_family.tcl"
s=p.read_text()
anchor="  if {[llength $edges] != 1} {error"
assert s.count(anchor)==1
fix='''  # Internal-only wing clocks have no timing check or clk-to-Q at the wing boundary.
  # The bound u_ha and u_hb Liberty inputs each have 587 rising-edge arcs at TT and FF.
  if {![llength $edges] && [get_property $cell ref_name] eq "ot_s81_bfwing__t1"
      && [regexp {/(clk_c0|clk_c1)$} [get_full_name $p]]} {
    set edges [list ^]
  }
'''
if fix not in s:
    tmp=p.with_suffix(".new")
    tmp.write_text(s.replace(anchor,fix+anchor));tmp.replace(p)
p=kit/"cts_post.tcl";s=p.read_text();needle='uplevel #0 [list source [file join $cp_dir tap_balance.tcl]]'
if "codex_before_tap.odb" not in s:
    tmp=p.with_suffix(".new");tmp.write_text(s.replace(needle,'write_db /work/codex_before_tap.odb\n'+needle));tmp.replace(p)
bd,=kit.glob("run/results/asap7/*/base/3_place.odb")
rec={"start":"cts","reused_steps":["synth","floorplan","place"],"source":{"host":"epyc8","kit":str(kit)},"placed_odb_sha256":hashlib.file_digest(bd.open("rb"),"sha256").hexdigest(),"half_edge_receipt":receipts}
(kit/"resume.json").write_text(json.dumps(rec,indent=2)+"\n")
print(rec)
