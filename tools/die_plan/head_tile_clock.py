"""Reject the legacy HEAD tile clock interface against native element views."""
import re
from pathlib import Path

A = "ot_s81hd_elemA_cv"
B = "ot_s81hd_elemB_cv"
CORES = {**{f"u_core.u_b.g_cv.u_eA{i}": A for i in range(4)}, "u_core.u_b.g_cvb.u_eB": B}
PIN = "ft_mstrap_i"


def install(t, kit):
    """Check the staged interface, then require physical clock sinks after the tap split."""
    cores = [c for c in t.get("hard_cores", ()) if c["module"] in (A, B)]
    if not cores:
        return
    # Inspect the selected kit copy, not the uncorrected plan path.
    native = set()
    for name, lef_file, lib_file in {(c["module"], c["lef"], c["lib"]) for c in cores}:
        lef = kit / "macros" / Path(lef_file).name
        if not re.search(r"(?m)^\s*PIN\s+ft_mstrap_i\s*$", lef.read_text()):
            continue
        native.add(name)
        for corner in ("tt", "ff"):
            filename = re.sub(r"_(tt|typ|ff|ss)\.lib$", f"_{corner}.lib", Path(lib_file).name)
            lib = kit / "macros" / filename
            pin = re.search(r'\bpin\s*\(\s*"?ft_mstrap_i"?\s*\)\s*\{([^{}]*)', lib.read_text())
            if not pin or not re.search(r"\bclock\s*:\s*true\s*;", pin[1]):
                raise ValueError(f"HEAD tile {filename} lacks the native ft_mstrap_i clock")
    if not native and not t.get("ft_spare_outputs"):
        return
    if len(cores) != 5 or {c["inst"]: c["module"] for c in cores} != CORES or native != {A, B}:
        raise ValueError("HEAD tile requires four native A cores and one native B core")
    leaves = [c for c in t["contents"] if c["inst"] == "u_core"]
    if len(leaves) != 1 or leaves[0]["module"] != "ot_s81hd_tile_native":
        raise ValueError("HEAD tile .clk cannot drive ft_mstrap_i. Apply head_landed_ft_adapter.py "
                         "--keep-views to the landed tile plan before generation")
    if leaves[0].get("bind", {}).get("ck") != "clk":
        raise ValueError("HEAD tile requires u_core.ck on clk")
    # These are the two generated CV instantiation templates (A is expanded four times).
    rtl = kit / "rtl"

    def source(name):
        return re.sub(r"//[^\n]*|/\*.*?\*/", "", (rtl / name).read_text(), flags=re.S)

    bb = source("ot_s81hd_elem_cv_bb_native.v")
    for name in (A, B):
        decl = re.search(rf"\bmodule\s+{name}\s*\(([^;]*)\)\s*;", bb)
        if not decl or not re.search(r"\binput\s+(?:wire\s+)?ft_mstrap_i\b", decl[1]):
            raise ValueError(f"HEAD tile {name} black box missing ft_mstrap_i input")
    bundle = source("ot_s81hd_bundle_native.sv")
    for name, inst in ((A, "u_eA``Q"), (B, "u_eB")):
        match = re.search(rf"\b{name}\b[^;]*?\b{inst}\s*\(([^;]*)\)\s*;", bundle)
        if not match or not re.search(r"\.ft_mstrap_i\s*\(\s*clk\s*\)", match[1]):
            raise ValueError(f"HEAD tile {name} missing native .ft_mstrap_i(clk) connection")
    clock = t["clock"]
    taps = [r["name"] for r in clock.get("taps", ()) if r.get("kind") == "core"]
    if len(taps) != len(CORES) or set(taps) != {i + "." + PIN for i in CORES}:
        raise ValueError("HEAD tile needs one ft_mstrap_i clock tap per element")
    early = clock.get("core_taps") == "early"
    sinks = [(n.rsplit(".", 1)[0], f"clk_c{k}" if early else "grid") for k, n in enumerate(taps)]
    # Check the linked OpenDB graph too. A matching ETM and latency file alone do
    # not imply electrical connectivity after synthesis and clock reassignment.
    hook = kit / "pre_cts.tcl"
    line = "source /work/clock_taps.tcl\n"
    body = hook.read_text()
    if body.count(line) != 1:
        raise ValueError("HEAD tile missing unique clock_taps.tcl hook")
    check = (r"""
foreach {ot_elem ot_port} {@SINKS@} {
  set ot_block [ord::get_db_block]
  set ot_inst [$ot_block findInst $ot_elem]
  if {$ot_inst in {NULL {}}} {error "HEAD tile missing $ot_elem"}
  set ot_pin [$ot_inst findITerm ft_mstrap_i]
  if {$ot_pin in {NULL {}} || ![$ot_pin isInputSignal]} {error "HEAD tile missing input $ot_elem/ft_mstrap_i"}
  set ot_net [$ot_pin getNet]
  if {$ot_net in {NULL {}} || [$ot_net getSigType] ne "CLOCK"} {error "HEAD tile unclocked $ot_elem/ft_mstrap_i"}
  set ot_roots {}
  foreach ot_bt [$ot_net getBTerms] {lappend ot_roots [$ot_bt getName]}
  if {[llength $ot_roots] != 1 || ($ot_port eq "grid" ? ![regexp {^clk(_t[0-9]+)?$} $ot_roots] : $ot_roots ne $ot_port)} {
    error "HEAD tile $ot_elem/ft_mstrap_i expected $ot_port, found $ot_roots"
  }
  puts "OT_HEAD_CLOCK $ot_elem/ft_mstrap_i <- $ot_roots"
}
""").replace("@SINKS@", " ".join(f"{i} {p}" for i, p in sinks))
    hook.write_text(body.replace(line, line + check))
