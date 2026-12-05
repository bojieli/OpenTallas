"""Exercise the Tcl lookup used before reconnecting a resumed tap chain."""

from pathlib import Path
import subprocess


def test_chain_tag_avoids_every_occupied_object(tmp_path):
    source = Path(__file__).with_name("tap_balance.tcl").read_text()
    body = source.split("proc tb_chain_tag ", 1)[1].split("\n}", 1)[0]
    script = tmp_path / "replay.tcl"
    script.write_text("proc tb_chain_tag " + body + "\n}\n" + """
proc block {lookup name} {
  if {[list $lookup $name] in {{findNet tap_tree} {findInst tap_r1_d1} {findNet tap_r2_n0}}} {
    return existing
  }
  return NULL
}
if {[tb_chain_tag block tap 2] ne "tap_r3"} {error "occupied chain reused"}
if {[tb_chain_tag block tap 1] ne "tap_r1"} {error "unused stage counted"}
if {[tb_chain_tag block new 2] ne "new"} {error "first pass renamed"}
""")
    subprocess.run(["tclsh", script], check=True)
