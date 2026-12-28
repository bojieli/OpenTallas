#!/usr/bin/env python3
"""hold_eco_internal_run.py -- the post-route INTERNAL-endpoint hold ECO as one command (HOLD-FLOW-R 11-16, QC-TYPES-R3 11-17).

A routed block that fails only FF hold on a few internal endpoints (the extraction after the pre-route repair moves short paths
by 1-17 ps while they keep hundreds of ps of TT setup) goes through: first sign-off -> endpoint dump (FF hold < 0 and TT setup of
every endpoint) -> hold_eco_internal.py plan (HB4 count per capture pin) -> insert (hold_eco_internal_insert.tcl) -> incremental
route of only the touched nets (hold_eco_internal_route.tcl) -> final sign-off.  Nothing is copied by hand: the liberty lists come
from the sign-off's own tt/libraries.json, the Tcl is read from this checkout read-only (docker -v ...:ro), the insert driver is
generated here, and every container runs as the calling user (no root-owned files).  The routed DB and the kit are never changed.

  hold_eco_internal_run.py --base RESULTS_BASE --kit KITDIR --name NAME --out OUTDIR [--first-signoff DIR] [--threads 8]
                           [--image openroad/orfs:asap7lock] [--sign-image openroad/orfs:latest] [--dry-run]

  RESULTS_BASE   <run>/results/<platform>/<design>/base holding 6_final.odb, else 5_route.odb (a GOAL=route kit)
  KITDIR         the kit (constraint.sdc, config.mk, macros) mounted as /work
  --first-signoff  an existing signoff.py output dir of this DB (with tt/ and ff/ session dumps); absent = run it here
Run it on a build host through ot-run (it starts docker); exit 0 = final sign-off SIGNED, 1 = not signed, 2 = nothing to do (no
endpoint below the plan's selection threshold), 3 = a step failed, 4 = REFUSED by a limit (nothing was signed).
Result: OUTDIR/RESULT.json.
TWO JOBS (SPLIT 12-25): --stop-after-route ends after the filler refill with exit 5 (routed, sign-off NOT run); a second job with the same --base --kit --name --out and
--signoff-only runs the sign-off.  It refuses when the database, its DRC report or the base changed.  --serial-corners times TT and FF one after the other.
To resume an interrupted incremental route, pass --resume-route-from OLD_OUT with a fresh --out.
The legal insert and, when present, its saved global-route database are reused.

LIMITS (FABLE-CLOSURE-STRATEGY 11-17 lever 8: the ECO is for a few small near-misses, never a way to buy a bigger hold hole; it is the
automatic fallback after a routed FF-hold FAIL only inside these):
  worst internal FF hold >= -15 ps            (--max-worst-ps 15; port-start / port-end endpoints are the parent's and never count)
  padded ends <= 100                          (--max-ends 100)
  setup room on every padded end              (TT setup - n x HB4_TT_MAX_PS >= --min-setup-room-ps, default 0; no partial / skipped pad)
  no clock or port nets                       (every capture pin sits on an ordinary data net with no port: checked on the DB before the insert)
  no PG obstructions left in the DB           (the block's obstruction count after the route must equal the input DB's: the route step's
                                               temporary PG-track obstructions must all be gone)
SUPPLIED PAD TABLE (opt-in, default off): --plan-file FILE (rows capture_pin TAB n_hb4) replaces the planner, e.g. a per-pin seam table from
a die census whose ends are port paths (the planner never pads those).  Every other limit still applies, a row whose pin has no TT setup in
the dump is refused, and an insert that skips a dont_touch row is refused.  --allow-port-nets (needs --plan-file) lets a capture pin sit on
a net that also has a block port: the buffer goes in front of the capture pin only, the port net itself is not renamed or moved.
A violation prints OT_LIMIT <name> ..., is written to RESULT.json and the exit code is 4.
CUSTOM INSERT (AUTO-CLOSE 12-06, opt-in, default off): --insert-tcl FILE --plan-file PLAN runs FILE in place of the HB4 insert (e.g.
post_route_drv/clk_trim_insert.tcl, the measured clock-latency chains; PLAN is that script's own format and is passed through).  FILE must
write hold_eco_internal_cells.tsv; the incremental route, filler refill, obstruction check and final sign-off are the same.  The pad
limits and the data-net check do not apply (the script fails closed by itself); --insert-corner ff reads the FF libraries for it.
"""
import math
import hashlib
import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MARK = "# ---- KW-FIX-24 11-06: STD hold violators by startpoint kind"
# FLEET-R3 12-03: a hard-core input pin is a "macro" capture (the plan refuses an unknown pin labelled "reg": SIGNOFF-INTEG 6de57923,
# u_lane6/c_i[0] -> "no endpoint selected").  OLD_EK = the label line of sessions written before this, upgraded when re-dumped
OLD_EK = 'set ek [expr {[llength [get_ports -quiet $en]] ? "port" : "reg"}]'
NEW_EK = ('set ek [expr {[llength [get_ports -quiet $en]] ? "port" : "reg"}]; '
          'if {$ek eq "reg" && ![catch {[[[sta::sta_to_db_pin [get_pins -quiet $en]] getInst] getMaster] isBlock} so_blk] && $so_blk} {set ek macro}')


FF_BLOCK = r'''proc so_ep_ps {t} { if {$t eq "" || [regexp -nocase {inf|nan} $t]} { return "nan" }; return [format %.2f $t] }
set fh [open /out/ep_ff.tsv w]
puts $fh "endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps"
foreach pe [find_timing_paths -path_delay min -slack_max 0 -group_path_count 1000000 -unique_paths_to_endpoint -sort_by_slack] {
  set e [get_property $pe endpoint]; set s [get_property $pe startpoint]
  set en [get_full_name $e]
  set sk [expr {[llength [get_ports -quiet [get_full_name $s]]] ? "port" : "reg"}]
  set ek [expr {[llength [get_ports -quiet $en]] ? "port" : "reg"}]; if {$ek eq "reg" && ![catch {[[[sta::sta_to_db_pin [get_pins -quiet $en]] getInst] getMaster] isBlock} so_blk] && $so_blk} {set ek macro}
  puts $fh "$en\t[get_full_name $s]\t$sk\t$ek\t[so_ep_ps [get_property $pe slack]]"
}
close $fh
'''
TT_BLOCK = r'''proc so_ep_ps {t} { if {$t eq "" || [regexp -nocase {inf|nan} $t]} { return "nan" }; return [format %.2f $t] }
set fh [open /out/ep_tt.tsv w]
puts $fh "endpoint\ttt_setup_slack_ps"
foreach pe [find_timing_paths -path_delay max -group_path_count 1000000 -unique_paths_to_endpoint -sort_by_slack] {
  puts $fh "[get_full_name [get_property $pe endpoint]]\t[so_ep_ps [get_property $pe slack]]"
}
close $fh
'''
DRV = '''foreach f [split [read [open /out/libs_std.txt r]] "\\n"] { if {$f ne ""} { read_liberty $f } }
read_db /in/6_final.odb
set ::env(OT_PRD_HOLD_PLAN) /out/plan.tsv
set ::env(RESULTS_DIR) /out
set blk [ord::get_db_block]
puts "DRV insts_before [llength [$blk getInsts]]"
source /out/netcheck.tcl
source /ro/hold_eco_internal_insert.tcl
puts "DRV insts_after [llength [$blk getInsts]]"
if {[catch {check_placement -verbose} m]} { puts "DRV check_placement FAIL: $m" } else { puts "DRV check_placement OK" }
write_db /out/ins.odb
puts "DRV done"
exit
'''


SETUP_INSERT = "setup_repair_insert.tcl"


def native_setup_vclk(path):
    """The measured TT IO reference that produced the setup endpoint table."""
    try:
        corner = json.loads(path.read_text())
    except (OSError, ValueError):
        return None
    if (not isinstance(corner, dict) or corner.get("corner") != "tt" or corner.get("done") is not True
            or corner.get("errors") or corner.get("rc", 0) != 0):
        return None
    reference = corner.get("ff_vclk_reference")
    if not isinstance(reference, str):
        return None
    ref = re.fullmatch(
        r"applied mode pin_flop_mean clock ([\w.-]+) latency_ps (-?\d+(?:\.\d+)?)"
        r" samples ([1-9]\d*) missing 0 clocks 1(?: forwarded_excluded \d+)?",
        reference,
    )
    if not ref or not math.isfinite(float(ref[2])):
        return None
    return ref[1], ref[2]


def custom_drv_tcl(name, setup_frame=None):
    """the insert driver of a --insert-tcl run: the same session, /ins_tcl/NAME in place of the HB4 insert, no data-net check"""
    a, b = "source /out/netcheck.tcl\n", "source /ro/hold_eco_internal_insert.tcl\n"
    assert DRV.count(a) == 1 and DRV.count(b) == 1
    text = DRV.replace(a, "")
    setup = "set ::env(S2_SDC) /out/in.sdc\n"
    if setup_frame is not None:
        clock, latency = setup_frame
        # The ranked setup endpoints include paths through timed hard macros.
        text = text.replace("/out/libs_std.txt", "/out/libs.txt")
        setup += f"set ::env(S2S_NATIVE_TT_VCLK) [list {{{clock}}} {latency}]\n"
    return text.replace(b, setup + f"source /ins_tcl/{name}\n")


def retry_boxes(scan):
    """Placement-only exclusion hints for a retry on the same block and coordinate frame."""
    if (not isinstance(scan, dict) or scan.get("schema") != "opentallas.odb_short_scan.v1"
            or scan.get("truncated") is not False or not isinstance(scan.get("sites"), list)
            or type(scan.get("shorts")) is not int or scan["shorts"] != len(scan["sites"])
            or not scan["sites"]):
        raise ValueError("need a complete, nonempty short scan")
    boxes = []
    for site in scan["sites"]:
        box = site.get("bbox_um") if isinstance(site, dict) else None
        if (not isinstance(box, list) or len(box) != 4
                or not all(type(x) in (int, float) and math.isfinite(x) for x in box)
                or box[0] > box[2] or box[1] > box[3]):
            raise ValueError("invalid short bbox_um")
        boxes.append(box)
    return boxes


def retry_driver(driver, boxes):
    # Only JSON numbers reach Tcl. Do not propagate short coordinates into routing obstructions.
    mark = "source /ro/hold_eco_internal_insert.tcl\n"
    if driver.count(mark) != 1:
        raise ValueError("missing HB4 insert")
    rows = " ".join("{" + " ".join(map(str, b)) + "}" for b in boxes)
    return driver.replace(mark, "set ::ot_hei_retry_boxes {" + rows + "}\n" + mark)


def drv_tcl(slot_radius_um=None, avoid_frozen_m2=False, macro_entry_search=False, wire_window=False):
    """the insert driver; slot_radius_um (opt-in) widens the free-site search around a capture pin (insert default 7.2 um): a hard-core
    edge with hundreds of padded pins has no site that close (PARENT2 12-05: slw_su_l0 u_lane0/c_i[105]).  Recorded in RESULT.json."""
    settings = "set ::ot_hei_avoid_frozen_m2 1\n" if avoid_frozen_m2 else ""
    if wire_window:
        settings += "set ::ot_hei_wire_window 1\n"
    if macro_entry_search:
        settings += "set ::ot_hei_macro_entry_search 1\n"
    if slot_radius_um is not None:
        settings += "set ::env(OT_HOLD_SLOT_RADIUS_UM) %g\n" % slot_radius_um
    mark = "source /ro/hold_eco_internal_insert.tcl\n"
    assert DRV.count(mark) == 1
    return DRV.replace(mark, settings + mark)


DIE_SPOT_LAYERS = "M1 M2 M3 M4 M5 M6 M7 M8 M9"      # die_bays.py: for a "die_clock" spot anything drawn counts (cell, signal wire on any layer)


OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
OBS = "read_db $::env(OBS_ODB)\nputs \"LIM obstructions [llength [[ord::get_db_block] getObstructions]]\"\nexit\n"
NETCHECK = r"""foreach row [split [read [open /out/plan.tsv r]] "\n"] {
  if {$row eq "" || [string index $row 0] eq "#"} continue
  lassign [split $row "\t"] pin n
  if {[string match out:* $pin]} { continue }          ;# OUT-PAD rows are checked by the insert itself (fail closed)
  set p [get_pins -quiet $pin]
  if {[llength $p] != 1} { puts "OT_LIMIT unresolved capture pin $pin"; continue }
  set it [sta::sta_to_db_pin $p]; set net [$it getNet]
  if {$net eq "NULL" || [$net getSigType] ne "SIGNAL"} { puts "OT_LIMIT non-data net on $pin"; continue }
  if {[llength [$net getBTerms]]} { puts "OT_LIMIT port net on $pin"; continue }
  if {[[$it getMTerm] getName] in {CLK CLKN CK CKN}} { puts "OT_LIMIT clock pin $pin" }
}
"""


def check_limits(endpoints_tsv, plan_tsv, max_worst_ps=15.0, max_ends=100, min_room_ps=0.0, hb4_tt_ps=None):
    """pure: the violations (strings; empty = inside the limits) of a planned ECO.  endpoints_tsv is hold_endpoints.tsv (header line;
    ff_hold_slack_ps and tt_setup_slack_ps in ps), plan_tsv the hold_eco_internal.py plan (capture_pin TAB n_hb4 + a summary trailer)."""
    if hb4_tt_ps is None:
        sys.path.insert(0, str(HERE))
        import hold_eco_internal as HEI
        hb4_tt_ps = HEI.HB4_TT_MAX_PS
    viol, setup, worst = [], {}, None
    for i, line in enumerate(Path(endpoints_tsv).read_text().splitlines()):
        p = line.split("\t")
        if not i or len(p) < 6:
            continue
        ff, tt = float(p[4]), float(p[5])
        setup[p[0]] = tt
        if p[2] != "port" and p[3] != "port":
            worst = ff if worst is None else min(worst, ff)
    if worst is not None and worst < -abs(max_worst_ps):
        viol.append("worst_internal_ff_hold %.2f ps < -%g" % (worst, abs(max_worst_ps)))
    rows, summary, skipped_internal = [], {}, []
    for line in Path(plan_tsv).read_text().splitlines():
        if line.startswith("# summary"):
            summary = json.loads(line[len("# summary"):])
        elif line.startswith("# skipped "):
            # "# skipped <endpoint>: <reason>".  A port path (start or end at a port) is the parent's: advisory under R-MINIMAL, never padded and
            # never a limit (S81 col_pg3 had 110 of them and exited 4); only an INTERNAL end the plan could not pad counts.
            end, _, why = line[len("# skipped "):].partition(": ")
            if not why.startswith("port path"):
                skipped_internal.append((end, why))
        elif line and not line.startswith("#"):
            rows.append(line.split("\t"))
    if len(rows) > max_ends:
        viol.append("padded_ends %d > %d" % (len(rows), max_ends))
    for pin, n, *_ in rows:            # macro-pin plan rows carry a third column ("macro")
        room = setup.get(pin, 1e6) - int(n) * hb4_tt_ps
        if room < min_room_ps:
            viol.append("setup_room %s %.1f ps < %g (TT setup %.1f, %s x %.1f)" % (pin, room, min_room_ps, setup.get(pin, 1e6), n, hb4_tt_ps))
    for end, why in skipped_internal:
        viol.append("internal end not padded: %s (%s)" % (end, why))
    if summary.get("partial") or summary.get("nets_left_unpadded"):
        viol.append("plan could not pad every internal end (partial %s unpadded %s)" % (summary.get("partial"), summary.get("nets_left_unpadded")))
    return viol


PORT_NET_LINE = '  if {[llength [$net getBTerms]]} { puts "OT_LIMIT port net on $pin"; continue }\n'


def welded_cmd(common, name, pid, out, rt_die_plan, image):
    """the read-only welded-pin check container (welded_pins_odb.py on the input database, plan.tsv of the run, report in ins/welded.json)"""
    return (common + ["--name", eco_container(name, pid) + "-weld", "-v", "%s:/in:ro" % (out / "in"), "-v", "%s:/p:ro" % out, "-v", "%s:/o" % (out / "ins"),
                      "-v", "%s:/t:ro" % rt_die_plan, "-e", "ODB=/in/6_final.odb", "-e", "PLAN=/p/plan.tsv", "-e", "REPORT=/o/welded.json",
                      "-e", "TOOLDIR=/t", image, OPENROAD, "-python", "-no_init", "-exit", "/t/welded_pins_odb.py"])


def welded_check(report_path, run_rc):
    """(exit code, summary, report) of the welded-pin check.  A check that did not run is a refusal, never a pass (fail closed)."""
    import welded_pins as W
    try:
        rep = json.loads(Path(report_path).read_text())
        rep["welded_pins"], rep["welded"]
    except (OSError, ValueError, KeyError, TypeError):
        return 3, "welded-pin check wrote no report (ins/welded.log, rc %s)" % run_rc, None
    if run_rc:
        return 3, "welded-pin check failed (ins/welded.log, rc %s)" % run_rc, rep
    code, why = W.verdict(rep)
    return code, why, rep


def netcheck_tcl(allow_port_nets=False):
    """the pre-insert net check; allow_port_nets drops ONLY the port-net refusal (the data-net and clock-pin refusals stay)"""
    if not allow_port_nets:
        return NETCHECK
    if NETCHECK.count(PORT_NET_LINE) != 1:
        raise SystemExit("NETCHECK has no unique port-net line")
    return NETCHECK.replace(PORT_NET_LINE, "")


def read_pad_table(path):
    """rows [(capture_pin, n_hb4)] of a supplied table; fails closed on a malformed row, a duplicate pin or an empty table"""
    rows, seen = [], set()
    for line in Path(path).read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        p = line.split("\t")
        if len(p) != 2 or not p[0] or not p[1].isdigit() or int(p[1]) < 1:
            raise SystemExit("bad pad table row: %r" % line)
        if p[0] in seen:
            raise SystemExit("duplicate pin in pad table: %s" % p[0])
        seen.add(p[0])
        rows.append((p[0], int(p[1])))
    if not rows:
        raise SystemExit("empty pad table %s" % path)
    return rows


def unknown_setup(tt_endpoints_tsv, rows):
    """pins of a supplied table that the TT setup dump does not list (their setup room cannot be judged)"""
    have = {p[0] for p, _v in _ep_rows(Path(tt_endpoints_tsv), 2)}
    return [pin for pin, _n in rows if pin not in have]


def lowest_setup(rows):
    """{endpoint: lowest TT setup slack}.  ep_tt.tsv has one row per endpoint AND path group (12-25, sle_hc2 pv0d63d22b: 262.91 and 693.55 for one pin);
    a plain dict kept the last row, the best one, and a pad could take room that the endpoint does not have"""
    out = {}
    for pin, v in rows:
        out[pin] = min(v, out.get(pin, v))
    return out


def supplied_room(tt_endpoints_tsv, rows, min_room_ps, hb4_tt_ps):
    """setup-room violations of a supplied table, judged on the TT dump of EVERY endpoint (port-start ends have no FF-negative row)"""
    tt = [(p, v) for p, v in _ep_rows(Path(tt_endpoints_tsv), 2) if len(p) == 2]
    k = ep_scale([v for _p, v in tt])
    setup = lowest_setup((p[0], v * k) for p, v in tt)
    out = []
    for pin, n in rows:
        if pin.startswith("out:"):
            continue                                  # output-port pad: no endpoint row; TT setup from the census / final sign-off
        if pin not in setup:
            out.append("setup_room %s unknown (pin not in the TT endpoint dump)" % pin)
        elif setup[pin] - n * hb4_tt_ps < min_room_ps:
            out.append("setup_room %s %.1f ps < %g (TT setup %.1f, %d x %.1f)" % (pin, setup[pin] - n * hb4_tt_ps, min_room_ps, setup[pin], n, hb4_tt_ps))
    return out


EMPTY_TCL = r"""set blk [ord::get_db_block]
set rows [dict create]; set tot 0
foreach r [$blk getRows] { set bb [$r getBBox]; set sw [[$r getSite] getWidth]
  dict lappend rows [$bb yMin] [list [$bb xMin] [$bb xMax] $sw]
  set tot [expr {$tot + ([$bb xMax]-[$bb xMin])/$sw}] }
set occ 0
foreach i [$blk getInsts] { set m [$i getMaster]; if {[$m isBlock]} continue
  set bb [$i getBBox]; set y [$bb yMin]; if {![dict exists $rows $y]} continue
  set sw [lindex [lindex [dict get $rows $y] 0] 2]
  set occ [expr {$occ + ([$bb xMax]-[$bb xMin])/$sw}] }
"""
FILL_FLAVOURS = ("R", "L", "SL")      # ASAP7 RVT / LVT / SLVT: filler_placement needs a filler of the implant of every row it fills
FILL_BASES = ("FILLERxp5", "FILLER", "DECAPx1", "DECAPx2", "DECAPx4", "DECAPx6", "DECAPx10")
FILL_CELLS_R = " ".join("%s_ASAP7_75t_R" % c for c in FILL_BASES)
# HEAD-DRIVER 12-04: the R-only list made the refill of an SLVT/LVT block fail with DPL-0050 "No fillers found for SLVTN" (hd_st_str);
# the default is every flavour (an unused flavour is never placed)
FILL_CELLS = " ".join("%s_ASAP7_75t_%s" % (c, f) for f in FILL_FLAVOURS for c in FILL_BASES)


def netlist_flavours(text):
    """the ASAP7 VT flavours (R / L / SL) of the standard cells a Verilog netlist instantiates"""
    return sorted(set(re.findall(r"_ASAP7_75t_(SL|L|R)\b", text)), key=FILL_FLAVOURS.index)


def fill_cells_for(flavours=FILL_FLAVOURS):
    """the filler / decap master list for the given VT flavours"""
    return " ".join("%s_ASAP7_75t_%s" % (c, f) for f in flavours for c in FILL_BASES)


def copy_writable(src, dst):
    """copy a file and make the copy owner-writable: a routed run's 6_final.v / .odb is read-only, and write_verilog / write_db on a
    read-only copy fail (HEAD-DRIVER 12-04: hd_host_n, hd_st_n4 died after their routes)"""
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    return dst


def link_readonly(src, dst):
    """the input database of the insert session: a hard link when the file system allows it (the session mounts it read-only and writes
    ins.odb elsewhere), else a copy.  AUTO-CLOSE 12-06: a 2 GB copy took over 6 min inside a stage-2 (low CPU priority) unit."""
    try:
        os.link(src, dst)
    except OSError:
        shutil.copyfile(src, dst)
    return dst


def write_verilog_tcl(db="/b/6_final.odb", v="/b/6_final.v"):
    """the ECO netlist: 6_final.v rewritten from the routed ECO database (the copied one is the pre-ECO netlist)"""
    return "read_db %s\nwrite_verilog %s\nputs WV_DONE\nexit\n" % (db, v)


def empty_census_tcl(db):
    """FILL-REFILL: print the empty row sites (site-exact, whole block) of a database; read-only"""
    return "read_db %s\n%sputs \"EMPTY_SITES [expr {$tot-$occ}]\"\nexit\n" % (db, EMPTY_TCL)


# SIGN-KV 12-08: filler_placement leaves the supply pins of the new cells unconnected, and the short scan then reports their M1 rails
# as shorts against an open net (qkd_ectlk_q0: all 53 refilled fillers open, 70 overlaps)
FILL_PG_TCL = """set n 0
foreach i [[ord::get_db_block] getInsts] {
  if {![string match %s* [$i getName]]} continue
  foreach t [$i getITerms] {
    set mt [$t getMTerm]
    if {[$mt getSigType] ni {POWER GROUND} || [$t getNet] ne "NULL"} continue
    set pg [[ord::get_db_block] findNet [$mt getName]]
    if {$pg eq "NULL"} { error "FILL-REFILL missing supply net [$mt getName]" }
    $t connect $pg; incr n
  }
}
puts "FILL_PG_CONNECTED $n"
"""


def refill_tcl(db, cells=FILL_CELLS, prefix="FILLER_ECO_"):
    """FILL-REFILL: refill every empty row site of the routed ECO database with filler / decap cells (ORFS 6_1_fill's filler_placement)"""
    return ("read_db %s\n%sputs \"EMPTY_SITES_BEFORE [expr {$tot-$occ}]\"\nfiller_placement -prefix %s {%s}\n" + (FILL_PG_TCL % prefix).replace("%", "%%") + "%s"
            "puts \"EMPTY_SITES_AFTER [expr {$tot-$occ}]\"\nwrite_db %s\nputs FILL_DONE\nexit\n") % (db, EMPTY_TCL, prefix, cells, EMPTY_TCL, db)


def parse_sites(text, key):
    import re
    m = re.findall(r"^%s (\d+)" % key, text, re.M)
    return int(m[-1]) if m else None


def filler_removed(drv_log):
    """the number of filler cells the insert removed (0 when none: no refill is needed)"""
    import re
    m = re.search(r"removed (\d+) filler cells", drv_log)
    return int(m.group(1)) if m else 0


def refill_verdict(input_empty, after_empty, tol=0):
    """-> [] when the ECO left no more empty sites than its input database had, else the violation text"""
    if input_empty is None or after_empty is None:
        return ["filler refill produced no site census"]
    if after_empty > input_empty + tol:
        return ["empty row sites after the ECO %d > %d in the input database (removed fillers not refilled)" % (after_empty, input_empty)]
    return []


def libs_from_receipt(path):
    """(all liberty paths, the standard-cell ones) of a sign-off corner's libraries.json (the exact lists that corner was timed with)"""
    libs = [x["path"] for x in json.loads(Path(path).read_text())["libraries"]]
    if not libs:
        raise SystemExit("empty library list in %s" % path)
    # NOMCAP-1118 r708: /nomcap/ = the sign-off's nominal-clock-pin-cap copies of the stock INVBUF/SEQ libraries.
    # A kit-local sign-off writes those copies inside the kit (/work/nomcap/, the kit is mounted at /work in every container
    # of this tool): they are the same standard cells (INVBUF holds HB4), so they belong to the std list too (t49 11-21:
    # dropping them left 0 HB4 masters, "HB4 source is not unique").
    return libs, [x for x in libs if x.startswith(("/OpenROAD-flow-scripts/", "/nomcap/", "/work/nomcap/"))]


def nomcap_mount(cmd_sh):
    """the sign-off corner's /nomcap mount (r708 liberty copies), reused by every container that reads its libraries"""
    m = re.search(r"-v (\S+):/nomcap:ro", Path(cmd_sh).read_text()) if Path(cmd_sh).is_file() else None
    return ["-v", "%s:/nomcap:ro" % m.group(1)] if m else []


def patch_session(text, corner):
    """the sign-off session plus the endpoint dump (FF: hold violators with their start kind; TT: setup of every endpoint)"""
    if text.count(MARK) != 1:
        raise SystemExit("sign-off session.tcl has no unique %r marker (signoff.py version mismatch)" % MARK)
    if "/out/ep_%s.tsv" % corner in text:
        if NEW_EK not in text:
            text = text.replace(OLD_EK, NEW_EK)
        return text                      # ROUTE-LOSS 11-18: a current signoff.py writes the table itself (signoff.ep_dump_tcl)
    return text.replace(MARK, (FF_BLOCK if corner == "ff" else TT_BLOCK) + MARK)


def native_tables(so):
    """ROUTE-LOSS 11-18: True when the sign-off dir already holds both endpoint tables of its own sessions (ff/ep_ff.tsv, tt/ep_tt.tsv,
    each newer than its sta.log start = written by that session), so the two dump sessions are not run again"""
    so = Path(so)
    try:
        s = (so / "ff" / "session.tcl").read_text()
        if OLD_EK in s and NEW_EK not in s:
            return False                  # its table calls hard-core input pins "reg": dump again with the upgraded session
    except OSError:
        pass
    for c in ("ff", "tt"):
        f = so / c / ("ep_%s.tsv" % c)
        try:
            if not f.is_file() or len(f.read_text().splitlines()) < 1 or "SO EP_DUMP %s " % c not in (so / c / "sta.log").read_text(errors="replace"):
                return False
        except OSError:
            return False
    return True


def retarget_cmd(cmd, old_dir, new_dir, tag):
    """a sign-off corner's docker command re-pointed at a copy of its dump dir, with a fresh container name"""
    if old_dir + ":/out" not in cmd:
        raise SystemExit("cmd.sh does not mount %s:/out" % old_dir)
    out = cmd.replace(old_dir + ":/out", new_dir + ":/out")
    import re
    return re.sub(r"--name \S+", "--name " + tag, out, count=1)


EP_LEGACY_SCALE_ABOVE = 1e6     # a table holding any |value| above this is a pre-EP-PS-UNIT one (ps x 1e12)


def ep_scale(values):
    """1e-12 for a legacy endpoint table (slack printed through so_ps twice: ps x 1e12), else 1.0 (real ps).  Per file: a
    real ps table never holds 1e6 ps, a legacy one holds |slack| x 1e12 on every row with |slack| >= 1e-6 ps."""
    return 1e-12 if any(math.isfinite(v) and abs(v) > EP_LEGACY_SCALE_ABOVE for v in values) else 1.0


def _ep_rows(path, nfield):
    out = []
    for i, line in enumerate(path.read_text().splitlines()):
        p = line.split("\t")
        if i and len(p) >= nfield:
            try:
                out.append((p, float(p[nfield - 1])))
            except ValueError:
                pass
    return out


def merge_endpoints(dump, out_tsv):
    ttr = [(p, v) for p, v in _ep_rows(dump / "tt" / "ep_tt.tsv", 2) if len(p) == 2]
    k = ep_scale([v for _p, v in ttr])
    tt = lowest_setup((p[0], v * k) for p, v in ttr)
    rows = ["endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\ttt_setup_slack_ps"]
    n = 0
    ffr = _ep_rows(dump / "ff" / "ep_ff.tsv", 5)
    k = ep_scale([v for _p, v in ffr])
    for p, v in ffr:
        rows.append("\t".join(p[:4]) + "\t%.3f\t%.3f" % (v * k, tt.get(p[0], 1e6)))
        n += 1
    out_tsv.write_text("\n".join(rows) + "\n")
    return n


def run(cmd, log=None, dry=False, **kw):
    print("+", " ".join(map(str, cmd)) if isinstance(cmd, list) else cmd, flush=True)
    if dry:
        return 0
    if log:
        with open(log, "w") as fh:
            return _run_heartbeat(cmd, fh, str(log), **kw)
    return subprocess.run(cmd, **kw).returncode


HEARTBEAT_S = int(os.environ.get("OT_HOLD_ECO_HEARTBEAT_S", "600"))


def _last_line(path, n=4096):
    try:
        with open(path, "rb") as fh:
            fh.seek(0, 2)
            fh.seek(max(0, fh.tell() - n))
            lines = [l for l in fh.read().decode("utf-8", "replace").splitlines() if l.strip()]
        return lines[-1][:160] if lines else ""
    except OSError:
        return ""


def _run_heartbeat(cmd, fh, log, **kw):
    """subprocess.run(cmd, stdout=fh) plus a HEARTBEAT line on our own stdout every HEARTBEAT_S seconds with the
    size and last line of the step log.  The long route/sign-off steps write only to their own log, so this wrapper log
    (what NOPROG and the queue read) showed nothing for hours and read as a hang (R54 L8).  A frozen (docker pause)
    child keeps the log size constant: the heartbeat then simply repeats, it is not an error."""
    p = subprocess.Popen(cmd, stdout=fh, stderr=subprocess.STDOUT, **kw)
    t0 = time.time()
    while True:
        try:
            return p.wait(timeout=HEARTBEAT_S)
        except subprocess.TimeoutExpired:
            try:
                size = os.path.getsize(log)
            except OSError:
                size = -1
            print("HEARTBEAT %ds log=%s size=%d last=%s" % (time.time() - t0, log, size, _last_line(log)), flush=True)


def max_routing_layer(config_mk):
    """the kit's signal ceiling: the last MAX_ROUTING_LAYER assignment of config.mk, or None"""
    m = re.findall(r"^\s*(?:override\s+)?export\s+MAX_ROUTING_LAYER\s*[:?]?=\s*(M\d+)\s*$", config_mk, re.M)
    return m[-1] if m else None


def route_options_env(cfg):
    """the whitelisted pin-access options (-via_in_pin_bottom_layer / -via_in_pin_top_layer / -min_access_points) of the kit's own
    DETAILED_ROUTE_ARGS as one string, '' when there are none or no config; a config that exists but cannot be read refuses the run"""
    sys.path.insert(0, str(HERE))
    import route_opts
    try:
        return " ".join(route_opts.options_for_config(cfg))
    except (OSError, ValueError, UnicodeDecodeError) as e:
        raise SystemExit("hold_eco_internal_run: refusing, the route options of %s cannot be read: %s" % (cfg, e))


def broken_nets(log):
    """nets named by TritonRoute's connectivity check when it ends the run with DRT-0206"""
    if "DRT-0206" not in log:
        return []
    return sorted(set(re.findall(r"checkConnectivity break, net (\S+)", log)))


def empty_setup_repair(ins, log):
    """Require both setup manifests and the explicit zero-edit report before refusing a route."""
    if log.splitlines().count("OT_SETUPREP placement and connectivity unchanged") != 1:
        return False
    zeros = "OT_HEI inserted 0 new, 0 resized, 0 moved cells by setup repair (0 of them changed VT),"
    reports = [ln for ln in log.splitlines() if ln.startswith("OT_HEI inserted ")]
    if len(reports) != 1 or not reports[0].startswith(zeros):
        return False
    try:
        return ((ins / "hold_eco_internal_cells.tsv").read_bytes() == b"capture\tstage\tname\tx_um\ty_um\torient\n"
                and (ins / "setup_repair.tsv").read_bytes() == b"inst\tchange\tmaster_before\tmaster_after\tvt_before\tvt_after\n")
    except OSError:
        return False


def eco_container(name, pid):
    """a container name the host's victim ranking reads: ot-oom-age scores prd-* (late ECO on a routed database) 0, i.e. last to be
    killed; the route script's own name is not one it knows, so these routes sat at 799, the FIRST earlyoom victim (R22, 12-08)"""
    return "prd-s2eco-%s-%d" % (re.sub(r"[^A-Za-z0-9_.-]", "_", name)[:80], pid)


def insert_cmd(common, name, pid, out, ro, kit, custom, image, max_per_bin=0):
    """the insert container's docker command.  It carries the late-ECO name (eco_container + "-ins"): without one the host's victim ranking (ot-oom-age) aged it from 799 and earlyoom
    killed 45 insert steps (rc 137) while the named route container sat at 0 (STAGE2-ECO-FIX 12-21)"""
    return (common + ["--name", eco_container(name, pid) + "-ins", "-v", "%s:/in:ro" % (out / "in"), "-v", "%s:/out" % (out / "ins"), "-v", "%s:/ro:ro" % ro, "-v", "%s:/work:ro" % kit]
            + (["-v", "%s:/ins_tcl:ro" % custom.parent] if custom is not None else []) + (["-e", "OT_HEI_MAX_PER_BIN=%d" % max_per_bin] if max_per_bin else [])
            + [image, OPENROAD, "-no_init", "-exit", "/out/drv.tcl"])


def bin_cap_evidence(drv_log, cap):
    """BINCAP 12-25: -> (max bin count or None, refusal line or None) from the insert log of a run with --max-cells-per-bin `cap`"""
    refused = next((ln for ln in drv_log.splitlines() if ln.startswith("OT_HEI bin_cap_refused")), None)
    m = re.search(r"^OT_HEI bin_cap cap (\d+) max_bin_count (\d+)$", drv_log, re.M)
    return (int(m.group(2)) if m and int(m.group(1)) == cap else None), refused


def reserve_supplied(rows, endpoints_tsv, reserve_ps, hb4_ff=None):
    """HOLD-RESERVE 12-25: a supplied pad table raised to target + reserve_ps: each pin with a measured FF hold slack in hold_endpoints.tsv gets
    max(its n, cells for need = target + reserve - slack) (at most MAX_PER_ENDPOINT from the need); pins without a row stay as supplied.  -> (rows, raised, unmatched)"""
    sys.path.insert(0, str(HERE))
    import hold_eco_internal as HEI
    worst = {}
    for r in HEI.read_endpoints(Path(endpoints_tsv).read_text()):
        if r["endpoint"] not in worst or r["ff"] < worst[r["endpoint"]]:
            worst[r["endpoint"]] = r["ff"]
    out, raised, unmatched = [], 0, 0
    for pin, n in rows:
        if pin in worst:
            n2 = max(n, HEI.need_to_cells(HEI.TARGET_PS + reserve_ps - worst[pin]))
            raised += n2 > n
            n = n2
        else:
            unmatched += 1
        out.append((pin, n))
    return out, raised, unmatched


def drt_end_iter_env(n):
    """S81-COL-STAGE2 12-22: the container env that ends the ECO detail route at iteration N (eco_drt_guard.tcl OT_ECO_DRT_MAX_ITER, capped at 22).
    Measured on 66 column routes: 57 end worse than their minimum, minimum at iteration 15-16.  None / 0 = the guard's default (22)."""
    n = int(n or 0)
    return ["-e", "OT_ECO_DRT_MAX_ITER=%d" % n] if n > 0 else []


def freeze_unrelated_on(flag, environ=None, off=False):
    """HEI-FREEZE-DEFAULT 12-24 (COORD): the ECO route freezes every unrelated net BY DEFAULT; --no-freeze-unrelated or OT_HEI_FREEZE_UNRELATED=0 gives today's plain route back
    (STAGE2-FREEZE 12-17 had it opt-in).  A plain route re-routes the whole block (two S81 runs: 33,007 violations in iteration 0, 10 h)."""
    environ = os.environ if environ is None else environ
    if off or environ.get("OT_HEI_FREEZE_UNRELATED") == "0":
        return False
    return True


def freeze_for_run(flag, off, checkpoint, environ=None):
    """the freeze setting of one run: freeze_unrelated_on, except that a resume of an UNFROZEN checkpoint (no fz_state.tsv beside hei_grt.odb) continues unfrozen when the
    freeze is on only by the new default (not asked for by --freeze-unrelated / OT_HEI_FREEZE_UNRELATED=1): the route would otherwise stop on 'the checkpoint has no fz_state.tsv'"""
    environ = os.environ if environ is None else environ
    on = freeze_unrelated_on(flag, environ, off=off)
    asked = bool(flag) or environ.get("OT_HEI_FREEZE_UNRELATED") == "1"
    if on and not asked and checkpoint is not None and not (Path(checkpoint) / "fz_state.tsv").is_file():
        print("OT_HEI_FREEZE default off for this run: the checkpoint %s comes from an unfrozen route (no fz_state.tsv); ask --freeze-unrelated to fail instead" % checkpoint, flush=True)
        return False
    return on


def freeze_why(flag, off, checkpoint, environ=None):
    """the reason of the freeze setting, for RESULT.json (limits.freeze_reason): a consumer sees an unfrozen run without reading the log"""
    environ = os.environ if environ is None else environ
    if freeze_for_run(flag, off, checkpoint, environ):
        return "on"
    if off:
        return "off: --no-freeze-unrelated"
    if environ.get("OT_HEI_FREEZE_UNRELATED") == "0":
        return "off: OT_HEI_FREEZE_UNRELATED=0"
    return "off: resumed checkpoint without fz_state"


def freeze_env_args(rt):
    """the docker env/mount args of a frozen ECO route (OT_HEI_FREEZE_UNRELATED=1 and the clock lock): one place for the normal run and --release-only"""
    return ["-e", "OT_HEI_FREEZE_UNRELATED=1", "-e", "OT_HEI_CLK_FREEZE=/clk_freeze.tcl", "-v", "%s:/clk_freeze.tcl:ro" % (Path(rt) / "tools/die_plan/clk_freeze.tcl")]


def route_freeze_env(rt, flag, off, checkpoint, environ=None):
    """-> (freeze on?, docker env/mount args of the route container for it): the one place --freeze-unrelated / --no-freeze-unrelated / OT_HEI_FREEZE_UNRELATED / the
    checkpoint of a resume are turned into OT_HEI_FREEZE_UNRELATED=1 and the clock lock (none when the plain route is asked for)"""
    on = freeze_for_run(flag, off, checkpoint, environ)
    if not on:
        return False, []
    return True, freeze_env_args(rt)


def docker_common(user, so1, previous, dry):
    """the `docker run` prefix of every ECO container: as the caller, plus the sign-off corner's /nomcap mount (read from so1/tt/cmd.sh) unless a resumed
    insert never used it.  Shared by the normal run and --release-only (RELEASE-ONLY 12-24)."""
    common = ["docker", "run", "--rm"] + user
    if previous is None or any(f.startswith("/nomcap/") for f in (previous / "ins/libs.txt").read_text().splitlines()):
        common += [] if dry else nomcap_mount(so1 / "tt" / "cmd.sh")
    return common


# BLOCK-DIR 12-25 (S81-COL): rects per layer that the ECO route may not use.  The names and the row pattern are the ones hold_eco_internal_route.tcl reads
# (OT_HEI_BLOCK_DIR); the Tcl passes over anything else without a word, so everything else stops here, before a container runs.
BLOCK_FILE = re.compile(r"block_(M[0-9]+)\.tsv")
BLOCK_ROW = re.compile(r"\s*(-?[0-9.]+)\s+(-?[0-9.]+)\s+(-?[0-9.]+)\s+(-?[0-9.]+)(?:\s+[^{}\"\\]*)?")


def read_block_dir(path):
    """--block-dir: -> [{name, layer, rows, sha256, rects}], rects = (line, x0, y0, x1, y1) in um.  SystemExit names the file and the line of what the route could not use"""
    path = Path(path)
    if not path.is_dir():
        raise SystemExit("--block-dir: %s is not a directory" % path)
    got = []
    for f in sorted(path.iterdir()):
        m = BLOCK_FILE.fullmatch(f.name)
        if not m or not f.is_file():
            raise SystemExit("--block-dir: %s is not a block_M<n>.tsv file: the route would pass over it (keep the folder for these files alone)" % f)
        data = f.read_bytes()
        rects = []
        for no, ln in enumerate(data.decode(errors="replace").split("\n"), 1):
            if not ln.strip() or ln.lstrip().startswith("#"):
                continue
            r = BLOCK_ROW.fullmatch(ln.rstrip("\r"))
            try:
                x0, y0, x1, y1 = [float(v) for v in r.groups()]
            except (AttributeError, ValueError):
                raise SystemExit('--block-dir: %s:%d is not an "x0 y0 x1 y1" row in um: %r' % (f, no, ln[:120]))
            rects.append((no, x0, y0, x1, y1))
        got.append({"name": f.name, "layer": m.group(1), "rows": len(rects), "sha256": hashlib.sha256(data).hexdigest(), "rects": rects})
    if not sum(b["rows"] for b in got):
        raise SystemExit("--block-dir: no file in %s has a row" % path)
    return got


def check_blocks(path, blocks, dbu, layers):
    """the rects against the technology of the routed database: a layer it lacks, or a rect without area on the database grid (rounded as the route Tcl does), stops"""
    def grid(v):
        return int(math.copysign(math.floor(abs(v * dbu) + 0.5), v))
    for b in blocks:
        if b["layer"] not in layers:
            raise SystemExit("--block-dir: %s: the technology has no routing layer %s (it has %s)" % (Path(path) / b["name"], b["layer"], " ".join(layers)))
        for no, x0, y0, x1, y1 in b["rects"]:
            if grid(x1) <= grid(x0) or grid(y1) <= grid(y0):
                raise SystemExit("--block-dir: %s:%d: the rect %g %g %g %g has no area (x0 < x1 and y0 < y1 on the grid of 1/%d um)" % (Path(path) / b["name"], no, x0, y0, x1, y1, dbu))


BLOCK_TECH = """read_db /in.odb
set l {}
foreach x [[ord::get_db_tech] getLayers] { if {[$x getType] eq "ROUTING"} { lappend l [$x getName] } }
puts "OT_BLOCK_TECH [[ord::get_db_block] getDbUnitsPerMicron] $l"
exit
"""


def block_tech(user, image, odb):
    """-> (database units per um, routing layer names) of a database, read in a container of its own"""
    with tempfile.TemporaryDirectory(prefix="ot_hei_blocks_") as d:
        (Path(d) / "tech.tcl").write_text(BLOCK_TECH)
        o = subprocess.run(["docker", "run", "--rm"] + user + ["-v", "%s:/in.odb:ro" % Path(odb).resolve(), "-v", "%s:/t:ro" % d,
                           image, OPENROAD, "-no_init", "-exit", "/t/tech.tcl"], capture_output=True, text=True).stdout
    for ln in o.splitlines():
        w = ln.split()
        if len(w) > 2 and w[0] == "OT_BLOCK_TECH" and w[1].isdigit():
            return int(w[1]), w[2:]
    raise SystemExit("--block-dir: the routing layers of %s could not be read, the blocks are not checked" % odb)


def block_record(blocks):
    return [{k: b[k] for k in ("name", "layer", "rows", "sha256")} for b in blocks]


def recorded_blocks(option, given, recorded, folder):
    """a resume or --release-only takes the blocks its first run recorded, by itself: -> the record or None.  A --block-dir that says something else, or saved files that
    are gone or changed, stop"""
    if given is not None and block_record(read_block_dir(given)) != (recorded or []):
        raise SystemExit("%s: --block-dir %s differs from what the first run recorded (%s)"
                         % (option, given, ", ".join("%s %s" % (b["name"], b["sha256"][:12]) for b in recorded) if recorded else "no blocks"))
    if not recorded:
        return None
    for b in recorded:
        f = Path(folder) / b["name"]
        if not f.is_file():
            raise SystemExit("%s: the recorded block file %s is missing" % (option, f))
        if file_sha256(f) != b["sha256"]:
            raise SystemExit("%s: %s is not the recorded block file (sha256 %s, recorded %s)" % (option, f, file_sha256(f), b["sha256"]))
    extra = sorted({f.name for f in Path(folder).iterdir()} - {b["name"] for b in recorded})
    if extra:
        raise SystemExit("%s: %s holds files the first run did not record: %s" % (option, folder, ", ".join(extra)))
    return recorded


def recorded_spots(given, layers, recorded, path):
    """a resume takes the die spots its first run recorded, by itself: -> the record or None.  The saved insert was placed around exactly these spots, so a --die-spots that says
    something else, and a spots.tsv that is gone or changed, stop"""
    if given is not None and not recorded:
        raise SystemExit("--resume-route-from: --die-spots given, but the first run had none: its pad cells were placed without them, start afresh")
    if not recorded:
        return None
    if not path.is_file():
        raise SystemExit("--resume-route-from: the first run had die spots, but %s is missing" % path)
    if recorded.get("sha256") and file_sha256(path) != recorded["sha256"]:
        raise SystemExit("--resume-route-from: %s is not the recorded spot list (sha256 %s, recorded %s)" % (path, file_sha256(path), recorded["sha256"]))
    if given is not None and (Path(given).read_bytes() != path.read_bytes() or layers != recorded["layers"]):
        raise SystemExit("--resume-route-from: --die-spots %s on %s differs from the first run's %s on %s" % (given, layers, path, recorded["layers"]))
    return recorded


def copy_blocks(src, record, dst):
    """the recorded files, and nothing else, into <out>/ins/blocks; the copy must be the bytes that were checked"""
    dst.mkdir()
    for b in record:
        shutil.copyfile(Path(src) / b["name"], dst / b["name"])
        if file_sha256(dst / b["name"]) != b["sha256"]:
            raise SystemExit("--block-dir: %s changed while it was copied" % (Path(src) / b["name"]))


def blocks_not_laid(record, log_text, spots=None):
    """what the route log says about the recorded blocks: "" = every file was laid with its row count, else what differs.  A route resumed at the detail route lays nothing: its
    checkpoint already holds the rects, together with the die spots' (rows x layers), and the log names their number"""
    ck = re.findall(r"^OT_HEI_ROUTE checkpoint block rects present: ([0-9]+) of ", log_text, re.M)
    if ck:
        want = sum(b["rows"] for b in record) + (spots["rows"] * len(spots["layers"].split()) if spots else 0)
        return "" if ck == [str(want)] else "the checkpoint holds %s temporary rect(s), recorded %d" % (" / ".join(ck), want)
    have = sorted((f, l, int(n)) for n, l, f in re.findall(r"^OT_HEI_ROUTE blocked ([0-9]+) rect\(s\) on (M[0-9]+) from (\S+) for this route", log_text, re.M))
    want = sorted((b["name"], b["layer"], b["rows"]) for b in record)
    if have == want:
        return ""
    return "laid %s, recorded %s" % (" ".join("%s:%d" % (f, n) for f, _l, n in have) or "nothing", " ".join("%s:%d" % (f, n) for f, _l, n in want))


def route_env(threads, kit, allow_congestion, drt_end_iter, fz_env, die_spots_layers=None, environ=None, blocks=None):
    """the -e list of the ECO route container: OT_HEI_* entries, the kit's max layer and route options, allow_congestion, the drt end iteration, the freeze env, the
    die-spot obstruction layers (None = no die spots) and the recorded --block-dir files (None = none).  The one construction of the normal run and --release-only (RELEASE-ONLY 12-24)."""
    environ = os.environ if environ is None else environ
    env = ["-e", "OT_HEI_IN=/out/ins.odb", "-e", "OT_HEI_CELLS=/out/hold_eco_internal_cells.tsv", "-e", "OT_HEI_OUT=/out/route",
           "-e", "OT_HEI_LIBS=/out/libs.txt", "-e", "OT_HEI_PG_DIR=/work", "-e", "OT_HEI_THREADS=%d" % threads]
    cfg = kit / "config.mk" if isinstance(kit, Path) else Path(kit) / "config.mk"
    top = max_routing_layer(cfg.read_text(errors="replace") if cfg.is_file() else "")
    if top:
        env += ["-e", "OT_HEI_MAX_LAYER=" + top]
    if environ.get("OT_HEI_FORCE_TOP"):     # the route Tcl reads it; without this the variable was silently without effect (S81 leaf t74, 12-25)
        env += ["-e", "OT_HEI_FORCE_TOP=" + environ["OT_HEI_FORCE_TOP"]]
    ropts = route_options_env(cfg)          # DETAILED_ROUTE_ARGS pin-access options of the unit's own config (route_opts.py); none: nothing added
    if ropts:
        env += ["-e", "OT_HEI_ROUTE_OPTS=" + ropts]
        print("OT_HEI_ROUTE_OPTS from %s DETAILED_ROUTE_ARGS: %s" % (cfg, ropts), flush=True)
    allow_cong = allow_congestion or int(environ.get("OT_HEI_ALLOW_CONGESTION") or 0)
    if allow_cong > 0:
        env += ["-e", "OT_HEI_ALLOW_CONGESTION=%d" % allow_cong]
    env += drt_end_iter_env(drt_end_iter)
    env += fz_env
    if die_spots_layers:
        env += ["-e", "OT_HEI_BLOCK_TSV=/out/spots.tsv", "-e", "OT_HEI_BLOCK_LAYERS=" + die_spots_layers]
    if blocks:
        env += ["-e", "OT_HEI_BLOCK_DIR=/out/blocks"]
    return env


RELEASE_END_ITER = 12
RELEASE_LIST_BYTES = 120000
_RELEASE_SKIP_NAME = re.compile(r"clk|clock|rst|reset|^VDD|^VSS", re.I)


def drc_markers(rpt_text):
    """the router's DRC report as [(type, layer, [src, ...])]; a src is "net:NAME" or "inst:NAME" (nets without the backslashes of the odb names)"""
    out, typ, src = [], None, []
    for ln in rpt_text.splitlines():
        if ln.startswith("violation type:"):
            typ, src = ln.split(":", 1)[1].strip(), []
        elif ln.strip().startswith("srcs:"):
            src = [s.replace("\\", "") for s in ln.strip()[5:].split()]
        else:
            m = re.search(r"on Layer (\w+)", ln)
            if m and typ is not None and "bbox" in ln:
                out.append((typ, m.group(1), list(src)))
    return out


def release_candidates(rpt_text, selected):
    """S81-COL-STAGE2 12-22 (COORD): the frozen nets to release for a second route pass.  A marker between a selected net and a frozen net names that
    frozen net; markers on a cell pin / macro / power net / one net alone, and markers between two selected or two frozen nets, name nothing.  Names that
    look like a clock or a reset (or a power net) are never released; the database check (release_check.tcl) judges the rest.  Sorted, and always all of them: a list cut at 200
    left col_h9_r1 pv4ef1b59c, which needed 297, with 176 shorts the second report did not show (COORD 12-25)."""
    sel = {s.replace("\\", "") for s in selected}
    rel = set()
    for _t, _layer, src in drc_markers(rpt_text):
        nets = [s[4:] for s in src if s.startswith("net:")]
        if any(s.startswith("inst:") for s in src) or len(nets) < 2 or any(re.match(r"^(VDD|VSS)", n) for n in nets):
            continue
        flags = [n in sel for n in nets[:2]]
        if any(flags) and not all(flags):
            rel.update(n for n in nets[:2] if n not in sel and not _RELEASE_SKIP_NAME.search(n))
    return sorted(rel)


def marker_blocks(rpt_text):
    """the report cut into its markers, text unchanged; as many as drc_markers() counts"""
    out = []
    for b in re.split(r"(?m)^(?=violation type:)", rpt_text):
        out += [b] * (len(drc_markers(b)) == 1)
    return out


def marker_nets(block):
    """the signal nets a marker names"""
    return [s[4:] for s in drc_markers(block)[0][2] if s.startswith("net:") and not re.match(r"^(VDD|VSS)", s[4:])]


def release_partners(rpt_text, selected, released):
    """FROZEN-PAIR 12-25 (S81-COL): the ECO's own nets to route again as well: those of every marker that names no net of `released`.  Pass 2 fixes every net that
    is not released, and the router does not judge fixed against fixed, so a short against a clock net was gone from the report and still in the database"""
    sel, rel, out = {s.replace("\\", "") for s in selected}, set(released), set()
    for b in marker_blocks(rpt_text):
        nets = marker_nets(b)
        if not rel.intersection(nets):
            out.update(sel.intersection(nets))
    return sorted(out)


def unjudged_markers(rpt_text, routed_again):
    """the markers of pass 1 none of whose nets pass 2 routed again: still in the database, whatever the report of pass 2 says"""
    done = set(routed_again)
    return [b for b in marker_blocks(rpt_text) if not done.intersection(marker_nets(b))]


def relchk_ok(text):
    """the nets release_check.tcl accepted, in order"""
    return [ln.split()[1] for ln in text.splitlines() if ln.startswith("RELCHK ") and ln.split()[2:3] == ["OK"]]


def parse_extra_nets(text):
    """--extra-nets: odb net names (escaped brackets as the database spells them, e.g. u.w\\[21\\]) separated by white space, or @FILE with one
    name per line; '' -> [].  EXTRA-NETS 12-24 (S81-COLUMNS): the named nets are ripped and routed again with the ECO's own nets (the route Tcl
    already takes OT_HEI_EXTRA_NETS; an unknown name stops it with "missing extra net").  Duplicates drop, order kept."""
    text = (text or "").strip()
    if text.startswith("@"):
        text = Path(text[1:]).read_text()
    out = []
    for n in text.split():
        if n not in out:
            out.append(n)
    return out


def route_extra_env(extra, restart):
    """the route container's EXTRA / resume arguments: named nets (the Tcl then starts at the global route) else the checkpoint restart"""
    return ["-e", "OT_HEI_EXTRA_NETS=" + " ".join("{%s}" % n for n in extra)] if extra else restart


def second_pass_extra(broken, user_extra):
    """DRT-0206 second pass: the nets the router could not walk, then the user's --extra-nets, once each"""
    return list(broken) + [n for n in user_extra if n not in broken]


def route_passes(run_pass, log, user_extra, restart, res):
    """the ECO route and, only for DRT-0206, ONE more pass: the nets the router could not walk (named in the log) plus the user's --extra-nets are
    ripped and routed again.  run_pass(extra_env_args) -> rc.  -> the last pass's rc.  EXTRA-NETS 12-24"""
    extra = list(user_extra)
    if user_extra:
        res["limits"]["extra_nets"] = list(user_extra)
    retried = False
    for _ in range(2):
        route_rc = run_pass(route_extra_env(extra, restart))
        broken = broken_nets(Path(log).read_text(errors="replace"))
        if retried or not broken:
            break
        retried = True
        extra = second_pass_extra(broken, user_extra)
        shutil.copyfile(log, Path(log).with_name("route_drt0206.log"))
        res["limits"]["rerouted_broken_nets"] = broken
    return route_rc


def release_extra_nets(names):
    """OT_HEI_EXTRA_NETS value: Tcl list of odb net names, [ ] escaped"""
    return " ".join("{%s}" % n.replace("[", "\\[").replace("]", "\\]") for n in names)


def release_env(env, extra, end_iter=RELEASE_END_ITER):
    """the second pass's container env: the first pass's env with input / cells / output moved to /out/pass2, the released nets added, the end iteration set"""
    drop = ("OT_HEI_IN=", "OT_HEI_CELLS=", "OT_HEI_OUT=", "OT_ECO_DRT_MAX_ITER=", "OT_HEI_EXTRA_NETS=", "OT_HEI_GRT_IN=")
    kept, i = [], 0
    while i < len(env):
        if env[i] == "-e" and env[i + 1].startswith(drop):
            i += 2
        elif env[i] == "-v" and env[i + 1].endswith(":/resume:ro"):
            i += 2
        else:
            kept.append(env[i]); i += 1
    return kept + ["-e", "OT_HEI_IN=/out/pass2/in.odb", "-e", "OT_HEI_CELLS=/out/pass2/cells.tsv", "-e", "OT_HEI_OUT=/out/pass2/route",
                   "-e", "OT_ECO_DRT_MAX_ITER=%d" % end_iter, "-e", "OT_HEI_EXTRA_NETS=" + release_extra_nets(extra)]


def release_pass(ins, common, env, ro, kit, image, openroad, runner, copy=shutil.copyfile, end_iter=RELEASE_END_ITER):
    """S81-COL-STAGE2 12-22 (COORD): after a frozen ECO route that ended with DRC markers, release the frozen nets that touch a selected-vs-frozen marker
    (database-checked, all of them) and route once more from the routed database (end iteration `end_iter`, default 12).  Measured on col_h9_r1 pva2370bfd: the frozen route
    ended at 169 violations; releasing 122 nets gave 1432, 47, 19, 0.  The second result replaces ins/route/hei_routed.odb + hei_drc.rpt only if it has fewer
    markers; the first stays in ins/route_pass1.  FROZEN-PAIR 12-25: a marker whose frozen net may not be released gets the ECO's own net routed again, and a
    marker with no net routed again stays in the adopted report and count.  Returns the record for RESULT.json.  `runner(cmd, log)` runs a command and returns its exit code."""
    route = ins / "route"
    rpt = (route / "hei_drc.rpt").read_text(errors="replace") if (route / "hei_drc.rpt").is_file() else ""
    n1 = len(drc_markers(rpt))
    rec = {"markers_pass1": n1}
    if n1 == 0:
        rec["skipped"] = "no DRC markers"
        return rec
    selected = (route / "selected_nets.txt").read_text().split()
    names = release_candidates(rpt, selected)
    rec["candidates"] = len(names)
    p2 = ins / "pass2"
    p2.mkdir(exist_ok=True)
    ok = []
    if names:
        (p2 / "rel_in.txt").write_text("\n".join(names) + "\n")
        chk = p2 / "relchk.log"
        rc = runner(common + ["-v", "%s:/out" % ins, "-v", "%s:/ro:ro" % ro, "-e", "OT_REL_ODB=/out/ins.odb", "-e", "OT_REL_LIST=/out/pass2/rel_in.txt",
                              image, openroad, "-no_init", "-exit", "/ro/release_check.tcl"], chk)
        ok = relchk_ok(chk.read_text(errors="replace")) if chk.is_file() else []
        if rc:
            rec["skipped"] = "release check failed (pass2/relchk.log)"
            return rec
    rec["released"] = len(ok)
    rec["dropped"] = len(names) - len(ok)
    partners = release_partners(rpt, selected, ok)          # no database check: pass 1 routed them already
    rec["own_nets_again"] = len(partners)
    ok = ok + partners
    if not ok:
        rec["skipped"] = "no marker names a net that may be routed again"
        return rec
    left = unjudged_markers(rpt, ok)
    rec["markers_not_judged"] = len(left)
    print("RELEASE-PASS: %d marker(s) of pass 1; %d frozen net(s) to release, %d released, %d refused by the database check (pass2/relchk.log); %d own net(s) routed "
          "again; %d marker(s) not judged again, kept in the count" % (n1, rec["candidates"], rec["released"], rec["dropped"], rec["own_nets_again"], len(left)), flush=True)
    size = len(release_extra_nets(ok))
    if size > RELEASE_LIST_BYTES:                           # one argument of a command holds 128 KiB
        rec["skipped"] = "%d nets to route again, their list of %d bytes does not fit into one command argument (%d): the first result stays" % (len(ok), size, RELEASE_LIST_BYTES)
        print("RELEASE-PASS: STOP, " + rec["skipped"], flush=True)
        return rec
    copy(route / "hei_routed.odb", p2 / "in.odb")
    (p2 / "cells.tsv").write_text("capture\tstage\tname\tx_um\ty_um\torient\n")
    (p2 / "route").mkdir(exist_ok=True)
    rc = runner(common + ["-v", "%s:/out" % ins, "-v", "%s:/ro:ro" % ro, "-v", "%s:/work:ro" % kit] + release_env(env, ok, end_iter) +
                [image, openroad, "-no_init", "-exit", "/ro/hold_eco_internal_route.tcl"], p2 / "route.log")
    r2 = p2 / "route"
    log2 = (p2 / "route.log").read_text(errors="replace") if (p2 / "route.log").is_file() else ""
    if rc or "OT_HEI_ROUTE_DONE" not in log2 or not (r2 / "hei_routed.odb").is_file() or not (r2 / "hei_drc.rpt").is_file():
        rec["skipped"] = "second route failed (pass2/route.log): the first result stays"
        return rec
    rpt2 = (r2 / "hei_drc.rpt").read_text(errors="replace")
    again = set(marker_blocks(rpt2))
    left = [b for b in left if b not in again]
    n2 = len(drc_markers(rpt2)) + len(left)
    rec["markers_pass2"] = n2
    if n2 >= n1:
        rec["skipped"] = "second route has no fewer markers: the first result stays"
        return rec
    (ins / "route_pass1").mkdir(exist_ok=True)
    for f in ("hei_routed.odb", "hei_drc.rpt"):
        os.replace(route / f, ins / "route_pass1" / f)
        os.replace(r2 / f, route / f)
    if left:                                                # the report every reader counts from
        (r2 / "hei_drc.rpt").write_text(rpt2)
        (route / "hei_drc.rpt").write_text(rpt2 + ("" if rpt2.endswith("\n") or not rpt2 else "\n") + "".join(b if b.endswith("\n") else b + "\n" for b in left))
    rec["adopted"] = True
    return rec


def route_exit_note(rc, meminfo):
    """why the router's container stopped (a kill leaves no line in its own log): exit status + host memory just after it"""
    what = {0: "ok", 137: "SIGKILL (memory kill or docker kill)", 143: "SIGTERM (earlyoom / stop)", 139: "SIGSEGV", 134: "abort",
            125: "docker daemon error"}.get(rc, "error")
    m = [ln.split() for ln in meminfo.splitlines() if ln.startswith("MemAvailable:")]
    return "rc %s %s; host MemAvailable %s GB" % (rc, what, int(m[0][1]) // 1048576 if m else "?")


def insert_failure_cause(log_text):
    """which of the distinct causes behind "insert failed (ins/drv.log)" fired, read from the log itself (HOLD-ECO-GRT 12-11):
    (a) stale global-route guide under repair_timing -setup's rebuffer (RSZ-0074 error, or SIGSEGV in getPinGridPositions / makeBufferedNet);
    (b) S2S_FRAME_UNRELIABLE, the setup step's own deliberate guard (the placement-estimate frame does not rank the ends like the sign-off)."""
    if "S2S_FRAME_UNRELIABLE" in log_text:
        return "cause (b) S2S_FRAME_UNRELIABLE: the setup-repair frame guard refused, not a crash"
    if "RSZ-0074" in log_text or "getPinGridPositions" in log_text or ("Signal 11" in log_text and "makeBufferedNet" in log_text):
        return "cause (a) stale global-route guide in the setup rebuffer (RSZ-0074 / SIGSEGV getPinGridPositions)"
    return "cause not classified"


RESUME_FILES = (
    "in/6_final.odb",
    "ins/ins.odb",
    "ins/hold_eco_internal_cells.tsv",
    "ins/libs.txt",
    "ins/obs.tcl",
    "ins/drv.log",
)


def route_checkpoint(previous, base, kit, name, routed):
    """Bind the saved insert to the exact prior invocation and routed input."""
    try:
        result = previous / "RESULT.json"
        if result.is_file():
            res = json.loads(result.read_text())
            if res.get("exit") != 3 or not res.get("why", "").startswith("incremental route failed"):
                return None
        else:
            res = json.loads((previous / "INSERTED.json").read_text())
        if (any(res.get(k) != str(v) for k, v in (("base", base), ("kit", kit), ("name", name), ("routed", routed)))
                or not all((previous / f).is_file() for f in RESUME_FILES)
                or not os.path.samefile(previous / "in/6_final.odb", routed)
                or "DRV check_placement OK" not in (previous / "ins/drv.log").read_text()):
            return None
        return res
    except (OSError, ValueError):
        return None


def grt_checkpoint(previous):
    route = previous / "ins" / "route"
    if all((route / f).is_file() for f in ("hei_grt.odb", "selected_nets.txt")):
        return route
    return None


def signoff_cmd(rt, base, kit, name, out, image):
    if (Path(kit) / "NO_SDC.json").is_file():       # kitless.py --no-sdc kit: physical-only, timing NOT MEASURED, never signed
        raise SystemExit("hold_eco_internal_run: kit %s has no constraint.sdc (NO_SDC.json): the timing sign-off needs the golden SDC" % kit)
    cmd = [sys.executable, "-I", str(rt / "tools/die_plan/signoff.py"), "run", "--base", str(base), "--kit", str(kit),
           "--sdc", str(kit / "constraint.sdc"), "--name", name, "--corners", "tt,ff", "--margin-policy", "nominal",
           "--image", image, "--docker", "docker", "--out", str(out)]
    if (Path(kit) / "KITLESS.json").is_file() and (Path(kit) / "record.json").is_file():   # kitless.py kit: the route metrics are gone, the archived record's DRC count stands
        cmd += ["--record", str(Path(kit) / "record.json")]
    fl = Path(kit) / "signoff_flags.json"
    if fl.is_file():          # kitless.py: the record's own FF reference (bound-ff + declared bound), never the auto pin-flop mean
        f = json.loads(fl.read_text())
        cmd += ["--ff-vclk", f["ff_vclk"], "--ff-bound-ps", repr(float(f["ff_bound_ps"])),
                "--ff-vclk-contract", "declared core FF insertion %s" % (Path(kit) / "sdc_lint.json")]
        if f.get("tt_vclk") == "rebind":
            cmd += ["--tt-vclk", "rebind", "--tt-vclk-contract", "record.json policy.tt_vclk rebind (%s)" % (Path(kit) / "record.json")]
    return cmd


# ASK-FLOOR 12-24 (FLEET-FIX / COORD): the ECO route peaks at 83-92 GiB and the class ask is 100 GB (MEM-ASK-1224); a lane that
# submitted 60 lost the route to earlyoom at 82.9 GiB.  The ask is the ot-run --mem, i.e. this process's cgroup limit.
HOLD_ECO_ASK_FLOOR_GB = 95        # GiB = 102,005,473,280 bytes: above the 92 GiB class peak, at or below the 100 GiB class ask


# SPLIT 12-25 (S81-COL): the route job (--stop-after-route) by the size of the counted database, measured router peak x 1.25: 41.4 GiB at 1.03 GB, 47.3 at 1.5 GB, highest
# router log 54.5 up to 1.74 GB, 72.2 at 2.19 GB (one point above 1.8 GB).  The peaks of the insert and the refill are not measured yet, so the lower floors are OFF:
# every phase asks 95 until ROUTE_FLOOR_ON is set together with those numbers.  The sign-off job has no number of its own.
ROUTE_FLOOR_ON = False
ROUTE_FLOOR_GB = ((1.8e9, 68), (2.2e9, 90))      # (database bytes up to, GiB)


# COLUMN-FLOOR 12-25 (COORD): S81 columns, every phase: the highest measured peak plus a quarter, rounded up to 5.  Peaks in GiB; "cgroup" = memory.peak of the router's
# container, read while it ran (so a lower bound; the two on epyc7 were stopped by a disk guard at 09:44 PST before they ended), "router log" = the router's own number (DRT-0267).  The two sign-off corners take about 15 each, at the same time.  ot-run gives
# every container the job's limit as its own --memory: one that needs more is killed (rc 137), named in RESULT.json, and the host is not touched.
COLUMN_PEAKS_GB = {"col_h9_r0_p6__t1__pv082a7609": (48.9, "cgroup, epyc7 prd-s2eco-dp_col_h9_r0_p6__t1__pv082a7609-2896536"),
                   "col_h10_r0_p4__t1__pvd8c0565f": (45.2, "cgroup, epyc7 prd-s2eco-dp_col_h10_r0_p4__t1__pvd8c0565f-2904892"),
                   "col_h10_r2__t1__clac068e56": (42.0, "router log"),
                   "col_h9_r2__t1__clce45cab5__pvf390b1f5": (40.2, "router log, epyc9"),
                   "col_h9_r0_p4__t1__clcb2fbfe8__pvec137455": (40.0, "router log")}


def column_floor_gb():
    return 5 * math.ceil(1.25 * max(gb for gb, _ in COLUMN_PEAKS_GB.values()) / 5)


def is_column(name):
    """an S81 column block by its unit name, with or without the export prefix dp_"""
    return re.match(r"(?:dp_)?col_h\d+_r\d+(?:_p\d+)?__t\d+(?:__|$)", str(name)) is not None


def ask_floor_gb(phase, db_bytes=None, on=None, column=False):
    """the memory ask floor in GiB of one job: phase "whole" (insert to sign-off), "route" or "signoff"; db_bytes None = unknown size"""
    if column:
        return column_floor_gb()
    if phase == "route" and (ROUTE_FLOOR_ON if on is None else on) and db_bytes is not None:
        for upto, gb in ROUTE_FLOOR_GB:
            if db_bytes <= upto:
                return gb
    return HOLD_ECO_ASK_FLOOR_GB


def own_memory_limit_gb(proc_cgroup="/proc/self/cgroup", cgroot="/sys/fs/cgroup"):
    """The first finite memory.max in GiB (ot-heavy sets limits in GiB: ot-run --mem 100 is 100 GiB) on this process's cgroup path and its parents; None when unreadable or unlimited."""
    try:
        rel = ""
        for line in Path(proc_cgroup).read_text().splitlines():
            if line.startswith("0::"):
                rel = line[3:].strip()
        d = Path(cgroot) / rel.lstrip("/")
        while True:
            f = d / "memory.max"
            if f.is_file():
                v = f.read_text().strip()
                if v and v != "max":
                    return int(v) / 2**30
            if d == Path(cgroot) or d == d.parent:
                return None
            d = d.parent
    except (OSError, ValueError):
        return None


def check_ask_floor(limit_gb, floor_gb=HOLD_ECO_ASK_FLOOR_GB, environ=None):
    """-> refusal text when this launch's ask (cgroup limit) is below the class floor and not explicitly allowed, else None.
    OT_HEI_ALLOW_SMALL_ASK=<reason> lets a short, small-db run through; the reason is printed (logged) every time."""
    environ = os.environ if environ is None else environ
    if limit_gb is None:
        print("hold_eco_internal_run: ASK-FLOOR check skipped: this process's memory limit is unreadable or unlimited (no cgroup v2 memory.max)", flush=True)
        return None
    if limit_gb >= floor_gb:
        return None
    why = environ.get("OT_HEI_ALLOW_SMALL_ASK", "").strip()
    if why:
        print("hold_eco_internal_run: ASK-FLOOR override: ask %.0f GiB < %d GiB, reason: %s" % (limit_gb, floor_gb, why), flush=True)
        return None
    if floor_gb != HOLD_ECO_ASK_FLOOR_GB:
        return ("hold_eco_internal_run: refusing, this job's memory limit is %.1f GiB, below the floor of %d GiB for this class of job.  Resubmit with "
                "ot-run --mem %d (GiB), or set OT_HEI_ALLOW_SMALL_ASK='<reason>'" % (limit_gb, floor_gb, floor_gb))
    return ("hold_eco_internal_run: refusing, this job's memory limit is %.1f GiB; the hold-ECO route peaks at 83-92 GiB (class ask %d GiB, "
            "MEM-ASK-1224) and a 60 GB ask was killed by earlyoom at 82.9 GiB.  Resubmit with ot-run --mem %d (GiB), or set "
            "OT_HEI_ALLOW_SMALL_ASK='<reason>' for a small db whose own measured peak is lower" % (limit_gb, 100, 100))


def file_sha256(path, chunk=1 << 24):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(chunk), b""):
            h.update(blk)
    return h.hexdigest()


def rt_sha(rt):
    """the commit of the checkout --rt (its tools/die_plan Tcl is what the route runs), 'unknown' outside git"""
    try:
        r = subprocess.run(["git", "-C", str(rt), "rev-parse", "HEAD"], capture_output=True, text=True, timeout=30)
        return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else "unknown"
    except (OSError, subprocess.SubprocessError):
        return "unknown"


RC_GATES_NOT_RUN = 5


def count_obstructions(user, out, image, odb_dir, odb_name):
    """the `LIM obstructions N` count of a database (obs.tcl of out/ins), None when the session printed none"""
    o = subprocess.run(["docker", "run", "--rm"] + user + ["-v", "%s:/d:ro" % odb_dir, "-v", "%s:/ro:ro" % (Path(out) / "ins"),
                       "-e", "OBS_ODB=/d/" + odb_name, image, OPENROAD, "-no_init", "-exit", "/ro/obs.tcl"],
                       capture_output=True, text=True).stdout
    for ln in o.splitlines():
        if ln.startswith("LIM obstructions"):
            return int(ln.split()[-1])
    return None


RELEASE_ONLY_NEEDS = ("ins/route/hei_routed.odb", "ins/route/hei_drc.rpt", "ins/route/selected_nets.txt", "ins/route/fz_state.tsv", "ins/ins.odb", "ins/libs.txt", "ins/route.log")
TAIL_ARTIFACTS = ("so_run", "so_out", "so.log", "wv.tcl", "fill_in.tcl", "fill.log")


def release_only(a, rt, base, kit, out, ro, user):
    """RELEASE-ONLY 12-24 (COORD via QC-REBUILD-3): run ONLY the release pass on the existing --out of a frozen ECO run.  The container prefix and the route env come from
    docker_common / route_env, the functions the normal run uses; the freeze, allow_congestion and die-spot layers are the ORIGINAL run's (RESULT.json / INSERTED.json).
    TAIL CHOICE: the sign-off tail (obstructions, filler refill, write_verilog, so_run, sign-off) is NOT run: refill edits ins/route/hei_routed.odb in place and so_run
    is created with mkdir(parents=True), so the tail is not idempotent from existing files.  After the pass this checks the obstruction count of the (possibly
    replaced) database, writes RELEASE-ONLY.json and RESULT.json (old one kept as RESULT.json.pre-release), prints the next step and returns 5 = RC_GATES_NOT_RUN (release
    pass done, refill / sign-off NOT run, not signed; 4 when the obstruction count differs from the input's).  Never 0.  Refuses a hei_routed.odb or base database whose
    sha256 differs from the original run's (limits.first_route, or --first-pass-sha), and a tail that already ran unless --release-only-force-tail-exists."""
    if not out.is_dir():
        raise SystemExit("--release-only: %s is not an existing ECO output directory" % out)
    for prior in ("ins/pass2/route", "ins/route_pass1", "RESULT.json.pre-release", "RELEASE-ONLY.json"):
        if (out / prior).exists():
            raise SystemExit("--release-only: %s/%s exists, a release pass already ran here (never overwrite a previous one)" % (out, prior))
    src = [out / n for n in ("RESULT.json", "INSERTED.json") if (out / n).is_file()]
    if not src:
        raise SystemExit("--release-only: neither RESULT.json nor INSERTED.json in %s: the original run's settings are unknown" % out)
    res = json.loads(src[0].read_text())
    lim = res.get("limits", {})
    for key, now in (("name", a.name), ("kit", str(kit)), ("base", str(base))):
        if key in res and res[key] != now:
            raise SystemExit("--release-only: the original run's %s is %s, not %s" % (key, res[key], now))
    frozen = lim.get("freeze_unrelated")
    if frozen is None:
        frozen = (out / "ins/route/fz_state.tsv").is_file()
    if not frozen:
        raise SystemExit("--release-only: the original run was not frozen (limits.freeze_unrelated false): the release pass needs the frozen route")
    miss = [f for f in RELEASE_ONLY_NEEDS if not (out / f).is_file()]
    if miss:
        raise SystemExit("--release-only: %s lacks %s (the first route's result): nothing to release from" % (out, ", ".join(miss)))
    if "OT_HEI_ROUTE_DONE" not in (out / "ins/route.log").read_text(errors="replace"):
        raise SystemExit("--release-only: %s/ins/route.log has no OT_HEI_ROUTE_DONE: the first route did not finish" % out)
    tail = [n for n in TAIL_ARTIFACTS if (out / n).exists()]
    if tail and not a.release_only_force_tail_exists:
        raise SystemExit("--release-only: %s exist in %s: the sign-off tail already ran, the filler refill may have edited hei_routed.odb and the sign-off measured it; "
                         "pass --release-only-force-tail-exists to release anyway (recorded)" % (", ".join(tail), out))
    fr = lim.get("first_route", {})
    sha_now = file_sha256(out / "ins/route/hei_routed.odb")
    sha_want = fr.get("hei_routed_sha256") or a.first_pass_sha
    if sha_want and sha_want != sha_now:
        raise SystemExit("--release-only: sha256 of ins/route/hei_routed.odb is %s, the first pass left %s (%s)" % (sha_now, sha_want, "recorded" if fr.get("hei_routed_sha256") else "--first-pass-sha"))
    routed_db = Path(res.get("routed") or (base / "6_final.odb"))
    base_now = file_sha256(routed_db) if routed_db.is_file() else None
    if fr.get("base_sha256") and fr["base_sha256"] != base_now:
        raise SystemExit("--release-only: sha256 of the base database %s is %s, the original run recorded %s" % (routed_db, base_now, fr["base_sha256"]))
    notes = []
    if not sha_want:
        notes.append("hei_routed.odb identity NOT verified: the original run recorded no sha and no --first-pass-sha was given")
    if fr.get("image") and fr["image"] != a.image:
        notes.append("image differs: original %s, now %s" % (fr["image"], a.image))
    rt_now = rt_sha(rt)
    if fr.get("rt_sha") and fr["rt_sha"] != rt_now:
        notes.append("rt sha differs: original %s, now %s" % (fr["rt_sha"], rt_now))
    for n in notes:
        print("OT_RELEASE_ONLY WARNING", n, flush=True)
    allow = lim.get("allow_congestion")
    if allow is None:
        allow = a.allow_congestion or int(os.environ.get("OT_HEI_ALLOW_CONGESTION") or 0)
        print("OT_RELEASE_ONLY allow_congestion not recorded by the original run: using %d (from --allow-congestion / OT_HEI_ALLOW_CONGESTION)" % allow, flush=True)
    elif a.allow_congestion and a.allow_congestion != allow:
        print("OT_RELEASE_ONLY --allow-congestion %d ignored: the original run used %d" % (a.allow_congestion, allow), flush=True)
    rec_spots = res.get("die_spots")
    spots_layers = None
    if rec_spots or a.die_spots:
        if not (out / "ins/spots.tsv").is_file():
            raise SystemExit("--release-only: die spots asked or recorded but %s/ins/spots.tsv is missing" % out)
        spots_layers = rec_spots["layers"] if rec_spots else a.die_spots_layers
        if a.die_spots and not rec_spots and Path(a.die_spots).read_bytes() != (out / "ins/spots.tsv").read_bytes():
            raise SystemExit("--release-only: --die-spots differs from %s/ins/spots.tsv" % out)
    blocks = recorded_blocks("--release-only", a.block_dir, res.get("blocks"), out / "ins/blocks")
    so1 = Path(a.first_signoff).resolve() if a.first_signoff else out / "so_first"
    if not (so1 / "tt" / "cmd.sh").is_file():
        raise SystemExit("--release-only: no %s/tt/cmd.sh (give --first-signoff): the /nomcap mount of the libraries is read from it" % so1)
    common = docker_common(user, so1, out if res.get("resumed_from") else None, False)       # a resumed first run mounted /nomcap only when its libs.txt names it
    env = route_env(a.threads, kit, allow, lim.get("drt_end_iter", a.drt_end_iter), freeze_env_args(rt), spots_layers, blocks=blocks)
    ins = out / "ins"
    drv_log = (ins / "drv.log").read_text(errors="replace") if (ins / "drv.log").is_file() else ""
    rec = release_pass(ins, common, env, ro, kit, a.image, OPENROAD, lambda cmd, log: run(cmd, log), end_iter=a.release_end_iter)
    not_laid = blocks_not_laid(blocks, (ins / "pass2/route.log").read_text(errors="replace")) if blocks and rec.get("adopted") else ""
    obs_in = count_obstructions(user, out, a.image, out / "in", "6_final.odb")
    obs_out = count_obstructions(user, out, a.image, ins / "route", "hei_routed.odb")
    ok = obs_in is not None and obs_in == obs_out
    n_removed = filler_removed(drv_log) if drv_log else None
    info = {"release_pass": rec, "release_end_iter": a.release_end_iter, "threads": a.threads, "obstructions_in": obs_in, "obstructions_out": obs_out,
            "obstructions_ok": ok, "filler_removed": n_removed, "tail_artifacts_present": tail, "force_tail_exists": bool(tail and a.release_only_force_tail_exists),
            "hei_routed_sha256_before": sha_now, "hei_routed_sha256_verified": bool(sha_want), "base_db": str(routed_db), "base_sha256": base_now,
            "image": a.image, "rt": str(rt), "rt_sha": rt_now, "warnings": notes, "rc": RC_GATES_NOT_RUN,
            "route_container_env": [env[i + 1] for i in range(len(env) - 1) if env[i] == "-e"],
            "next": "GATES NOT RUN: refill/sign-off still to be run on the new hei_routed.odb. Sign-off tail NOT run: it is not idempotent from existing files. Take ins/route/hei_routed.odb (%s) as the routed database; the filler refill "
                    "(only when filler_removed > 0 and fill.log is absent) and the sign-off must be run on it, and any so_out/so_run listed in tail_artifacts_present was "
                    "measured on the FIRST-pass database%s" % ("replaced by pass 2" if rec.get("adopted") else "unchanged: pass 2 was not adopted", " and is stale" if rec.get("adopted") and tail else "")}
    if blocks:
        info["blocks"], info["blocks_not_laid"] = blocks, not_laid
    (out / "RELEASE-ONLY.json").write_text(json.dumps(info, indent=1) + "\n")
    if (out / "RESULT.json").is_file():
        shutil.copy(out / "RESULT.json", out / "RESULT.json.pre-release")
        old = json.loads((out / "RESULT.json").read_text())
        old.setdefault("limits", {})["release_pass"] = rec
        old["limits"]["obstructions_out_after_release"] = obs_out
        old["release_only"] = {"end_iter": a.release_end_iter, "threads": a.threads, "signoff_stale": bool(rec.get("adopted") and tail), "gates_run": False,
                               "hei_routed_sha256_before": sha_now, "image": a.image, "rt_sha": rt_now}
        (out / "RESULT.json").write_text(json.dumps(old, indent=1) + "\n")
    print("RELEASE-ONLY", json.dumps(rec))
    print("RELEASE-ONLY next:", info["next"])
    if not_laid:
        print("OT_LIMIT block_dir: %s (ins/pass2/route.log): the second route ran without the recorded blocks, do not use it" % not_laid)
        return 4
    if not ok:
        print("OT_LIMIT pg_obstructions_left input %s output %s (the route step's temporary PG obstructions must all be gone)" % (obs_in, obs_out))
        return 4
    print("GATES NOT RUN: refill/sign-off still to be run on the new hei_routed.odb (exit %d: release pass done, NOT signed)" % RC_GATES_NOT_RUN)
    return RC_GATES_NOT_RUN


ROUTED_ONLY = "ROUTED, SIGN-OFF NOT RUN"
SIGNOFF_ONLY_OPTIONS = ("--base", "--kit", "--name", "--out", "--image", "--sign-image", "--rt", "--serial-corners", "--signoff-only")


def write_result(out, res, code, why):
    res.update(exit=code, why=why)
    (out / "RESULT.json").write_text(json.dumps(res, indent=1) + "\n")
    print("RESULT", code, why)
    return code


def signoff_only(a, rt, base, kit, out, routed):
    """SPLIT 12-25 (S81-COL): the second job of a hold ECO, section 5 of the whole run on what --stop-after-route left.  The refill of the first job edited hei_routed.odb in
    place and is not repeated: the database and its DRC report must be, byte for byte, the ones the first job recorded"""
    def stop(why):
        raise SystemExit("--signoff-only: " + why)
    f = out / "RESULT.json"
    if not f.is_file():
        stop("no RESULT.json in %s: run --stop-after-route first" % out)
    res = json.loads(f.read_text())
    rec = res.get("stopped_after_route")
    if not rec or res.get("exit") != RC_GATES_NOT_RUN:
        stop("%s is not the result of a --stop-after-route run waiting for its sign-off (exit %s, %s)" % (f, res.get("exit"), res.get("why")))
    for key, now in (("name", a.name), ("kit", str(kit)), ("base", str(base)), ("routed", str(routed))):
        if res.get(key) != now:
            stop("the route job's %s is %s, not %s" % (key, res.get(key), now))
    tail = [n for n in ("so_run", "so_out") if (out / n).exists()]
    if tail:
        stop("%s exist in %s: a sign-off already started here; move them away to repeat it" % (", ".join(tail), out))
    for what, path, want in (("routed database", out / "ins/route/hei_routed.odb", rec["hei_routed_sha256"]), ("DRC report", out / "ins/route/hei_drc.rpt", rec["hei_drc_sha256"]),
                             ("base database", routed, rec["base_sha256"])):
        have = file_sha256(path) if path.is_file() else "missing"
        if have != want:
            stop("the %s %s changed since the route job: sha256 %s, recorded %s" % (what, path, have, want))
    now = rt_sha(rt)
    if now != rec.get("rt_sha") or a.image != rec.get("image"):
        res["signoff_only_note"] = "route job: tools %s image %s; sign-off job: tools %s image %s" % (rec.get("rt_sha"), rec.get("image"), now, a.image)
        print("hold_eco_internal_run: NOTE " + res["signoff_only_note"], flush=True)
    return final_signoff(a, rt, base, kit, out, ["-u", "%d:%d" % (os.getuid(), os.getgid())], res, rec["obstructions_out"])


def final_signoff(a, rt, base, kit, out, user, res, obs_out):
    """section 5: copy the ECO database, write its netlist, route receipt, sign-off, verdict -> exit code"""
    routed2 = out / "ins" / "route" / "hei_routed.odb"
    # 5. final sign-off on the re-routed DB
    sr = out / "so_run"
    b2 = sr / "results" / base.parent.parent.name / base.parent.name / "base"
    b2.mkdir(parents=True)
    (sr / "reports" / base.parent.parent.name / base.parent.name / "base").mkdir(parents=True)
    shutil.copy(kit / "config.mk", sr / "config.mk")
    copy_writable(routed2, b2 / "6_final.odb")
    for f in base.iterdir():
        if f.is_file() and f.name in ("1_2_yosys.v", "6_final.v", "6_final.sdc", "clock_period.txt"):
            copy_writable(f, b2 / f.name)         # a routed run's files are read-only; the netlist is rewritten below
    # 5a. the sign-off netlist is the ECO database's (the copied 6_final.v is the pre-ECO one)
    (out / "wv.tcl").write_text(write_verilog_tcl())
    rw = subprocess.run(["docker", "run", "--rm"] + user + ["-v", "%s:/b" % b2, "-v", "%s:/wv.tcl:ro" % (out / "wv.tcl"),
                                                            a.image, OPENROAD, "-no_init", "-exit", "/wv.tcl"], capture_output=True, text=True)
    (out / "wv.log").write_text(rw.stdout + rw.stderr)
    if "WV_DONE" not in rw.stdout:
        return write_result(out, res, 3, "write_verilog of the ECO database failed (wv.log)")
    shutil.copy(out / "ins" / "route" / "hei_drc.rpt", sr / "reports" / base.parent.parent.name / base.parent.name / "base" / "5_route_drc.rpt")
    try:                                  # route binding: this copy is the database the ECO's router wrote
        sys.path.append(str(HERE))
        import route_bind as RB
        RB.router_receipt(b2 / "6_final.odb", out / "ins" / "route" / "hei_drc.rpt", "internal hold ECO incremental route", out / "ins" / "route.log",
                          obstructions=obs_out)
    except Exception as exc:  # noqa: BLE001 - the sign-off then measures by itself
        print("ROUTE_BIND no receipt: %s: %s" % (type(exc).__name__, exc), flush=True)
    os.environ.setdefault("OT_ROUTE_BIND_BUDGET_S", "10800")    # an edited database: the re-measurement gets a larger budget
    env2 = dict(os.environ, OT_SIGNOFF_PROFILE="minimal")
    if a.serial_corners:
        env2["OT_SIGNOFF_SERIAL_CORNERS"] = "1"
    res["final_signoff_rc"] = run(signoff_cmd(rt, b2, kit, a.name, out / "so_out", a.sign_image), out / "so.log", False, env=env2, cwd=str(rt))
    sj = out / "so_out" / "signoff.json"
    if not sj.is_file():
        return write_result(out, res, 3, "final sign-off wrote no signoff.json (so.log)")
    code = subprocess.run([sys.executable, "-I", str(rt / "tools/die_plan/signoff.py"), "verdict", str(sj)], capture_output=True).returncode
    res["final_routed_db"] = str(out / "so_run" / "results" / base.parent.parent.name / base.parent.name / "base" / "6_final.odb")
    return write_result(out, res, 0 if code == 0 else 1, "SIGNED" if code == 0 else "NOT SIGNED (so.log)")



def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", required=True)
    ap.add_argument("--kit", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--first-signoff")
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--image", default="openroad/orfs:asap7lock")
    ap.add_argument("--sign-image", default="openroad/orfs:latest")
    ap.add_argument("--rt", default=str(HERE.parent.parent), help="checkout whose tools/die_plan is used (default: this one)")
    ap.add_argument("--max-worst-ps", type=float, default=15.0, help="refuse when the worst internal FF hold is below -this (default 15)")
    ap.add_argument("--max-ends", type=int, default=100, help="refuse when more ends than this would be padded (default 100)")
    ap.add_argument("--min-setup-room-ps", type=float, default=0.0, help="TT setup left on a padded end after its HB4s (default 0)")
    ap.add_argument("--plan-file", help="supplied per-pin pad table (capture_pin TAB n_hb4) instead of the planner (default off)")
    ap.add_argument("--skip-setup-room", action="store_true", help="with --plan-file: do not judge pre-insert setup room (port-load pins are not endpoints)")
    ap.add_argument("--allow-port-nets", action="store_true", help="with --plan-file: a capture pin on a net that has a block port is allowed")
    ap.add_argument("--allow-congestion", type=int, default=0, metavar="N", help="ECO route: pass -allow_congestion to global_route and fail only when the congestion report counts more than N overflows (OT_HEI_ALLOW_CONGESTION; 0 = off, env OT_HEI_ALLOW_CONGESTION is the default)")
    ap.add_argument("--release-pass", action="store_true", help="after a frozen ECO route that ended with DRC markers: release the frozen nets that touch a selected-vs-frozen marker (all of them, database-checked, never clock / reset) and route once more from the routed database, end iteration 12")
    ap.add_argument("--release-end-iter", type=int, default=RELEASE_END_ITER, metavar="N", help="end iteration of the release pass's second route (OT_ECO_DRT_MAX_ITER, 1-22; default %d); with --release-pass or --release-only" % RELEASE_END_ITER)
    ap.add_argument("--release-only", action="store_true", help="RELEASE-ONLY 12-24: run ONLY the release pass on an existing --out of a frozen ECO run (no insert, no first route, no sign-off tail); refuses when ins/route/hei_routed.odb, hei_drc.rpt, selected_nets.txt or the first route's result are missing, or the original run was not frozen; needs --first-signoff or out/so_first for the /nomcap mount. EXIT CODES of --release-only: 5 = release pass done but the final gates (filler refill, sign-off) have NOT run, never read it as signed; 4 = obstruction count differs; 3/other = refusal (SystemExit text); 0 is never returned")
    ap.add_argument("--release-only-force-tail-exists", action="store_true", help="with --release-only: go on although so_run / so_out / fill.log exist (the first-pass database may then have been refilled and the sign-off was measured on it); recorded in RELEASE-ONLY.json")
    ap.add_argument("--first-pass-sha", help="with --release-only: sha256 of ins/route/hei_routed.odb as the first route left it, for a run that did not record it (limits.first_route)")
    ap.add_argument("--max-cells-per-bin", type=int, default=0, metavar="N", help="BINCAP 12-25: the hold insert puts at most N hold cells of this insert into one 10 x 10 um bin (block frame, cell origin): a site in a full bin is skipped for the next legal free site within the slot radius; an end the cap alone leaves short is REFUSED by name (OT_HEI bin_cap_refused) and the insert fails. 0 = off (default)")
    ap.add_argument("--hold-reserve-ps", type=float, default=None, metavar="R", help="HOLD-RESERVE 12-25: pad every end to its hold target PLUS R ps (planner ends and --plan-file ends with a measured FF slack); --min-setup-room-ps and the TT room cut apply with the extra delay. Default off (the plan targets are unchanged). Not the sign-off margin policy")
    ap.add_argument("--drt-end-iter", type=int, default=0, metavar="N", help="ECO route: end the detail route at iteration N (OT_ECO_DRT_MAX_ITER; 0 = the guard's cap of 22)")
    ap.add_argument("--extra-nets", default="", metavar="NAMES|@FILE", help="ECO route: also rip and route again these odb nets (white space separated, escaped brackets as in the database; @FILE = one per line). An unknown name stops the route. Default: none (the route is unchanged)")
    ap.add_argument("--no-freeze-unrelated", action="store_true", help="HEI-FREEZE-DEFAULT 12-24: the plain ECO route (every net re-routed); the default freezes every unrelated net")
    ap.add_argument("--freeze-unrelated", action="store_true", help="ECO route: hold every net outside the ECO's own nets (nets of the inserted cells, nets a pin moved off) FIXED during the route and give its wire back byte for byte (post_route_drv/eco_freeze_unrelated.tcl; env OT_HEI_FREEZE_UNRELATED=1 is the default; off = today's route that re-routes ~2,000 unrelated nets)")
    ap.add_argument("--avoid-short-scan", type=Path, help="HB4 retry only: prior short_scan.json from this block in the same coordinate frame. Exclude pad sites within 36 nm of projected short boxes. Does not obstruct routing or replace the fresh scan.")
    ap.add_argument("--die-spots", help="die clock-spot list (x0 y0 x1 y1 um, block frame, die_spots/<die>/<type>.tsv): no pad cell is placed on a spot and the ECO route avoids them (obstructions on --die-spots-layers, removed before the database is written)")
    ap.add_argument("--die-spots-layers", default=DIE_SPOT_LAYERS, help="routing layers the spots are obstructed on during the ECO route (default every signal layer M1-M9: the die spot check counts a cell, a signal wire on ANY layer, or PG above M2 inside the box, die_bays.py)")
    ap.add_argument("--block-dir", help="BLOCK-DIR 12-25: folder of block_M<n>.tsv files (x0 y0 x1 y1 um, block frame) and nothing else: the ECO route may not use these rects, each file on its own layer (temporary obstructions, removed before the database is written). Copied to ins/blocks and recorded with row count and sha256; a resume and --release-only take the recorded ones by themselves. Default: none")
    ap.add_argument("--wire-window", action="store_true",
                    help="After ordinary insertions, retry skipped two-terminal hard macro inputs along their own existing wire. Anchor within min(radius,20um), chain within min(radius,8um).")
    ap.add_argument("--macro-entry-search", action="store_true",
                    help="retry otherwise skipped hard-macro captures within the same site radius around a routed edge access")
    ap.add_argument("--avoid-frozen-m2", action="store_true", help="reject HB4 sites crossed by unrelated M2 wires or via enclosures (use with --freeze-unrelated --slot-radius-um 20)")
    ap.add_argument("--slot-radius-um", type=float, help="free-site search radius around a padded capture pin (default: the insert's 7.2)")
    ap.add_argument("--insert-tcl", help="custom insert script run in place of the HB4 insert (needs --plan-file in that script's format)")
    ap.add_argument("--insert-corner", default="tt", choices=("tt", "ff"), help="libraries of the --insert-tcl session (default tt)")
    ap.add_argument("--resume-route-from", type=Path, help="continue a failed incremental route in a fresh output directory")
    ap.add_argument("--stop-after-route", action="store_true", help="SPLIT 12-25: insert, route, release pass, obstruction counts and filler refill, then stop with exit 5 (not signed); "
                    "the sign-off is a second job: the same command line options --base --kit --name --out with --signoff-only")
    ap.add_argument("--signoff-only", action="store_true", help="SPLIT 12-25: run only the final sign-off of an --out that --stop-after-route left; refused when its database changed")
    ap.add_argument("--serial-corners", action="store_true", help="final sign-off: TT and FF one after the other (OT_SIGNOFF_SERIAL_CORNERS=1), lower memory peak (default: at the same time)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    user_extra = parse_extra_nets(a.extra_nets)       # before any work: an unreadable @FILE ends the run here
    if not a.dry_run:
        phase = "route" if a.stop_after_route else "signoff" if a.signoff_only else "whole"
        dbs = [f for f in (Path(a.base) / "6_final.odb", Path(a.base) / "5_route.odb") if f.is_file()]
        refuse = check_ask_floor(own_memory_limit_gb(), ask_floor_gb(phase, dbs[0].stat().st_size if dbs else None,
                                                                       column=is_column(a.name)))
        if refuse:
            raise SystemExit(refuse)
    if not 1 <= a.release_end_iter <= 22:
        raise SystemExit("--release-end-iter must be 1..22 (the route guard caps the detail route at 22), got %d" % a.release_end_iter)
    if a.max_cells_per_bin < 0:
        raise SystemExit("--max-cells-per-bin must be >= 0")
    if a.hold_reserve_ps is not None and not (a.hold_reserve_ps >= 0 and a.hold_reserve_ps < 1e4):
        raise SystemExit("--hold-reserve-ps must be a number >= 0")
    if (a.max_cells_per_bin or a.hold_reserve_ps is not None) and (a.insert_tcl or a.resume_route_from or a.release_only):
        raise SystemExit("--max-cells-per-bin / --hold-reserve-ps belong to the standard HB4 insert of a fresh run: not with --insert-tcl, --resume-route-from or --release-only")
    if a.stop_after_route and (a.signoff_only or a.release_only or a.dry_run):
        raise SystemExit("--stop-after-route is a run of its own: not with --signoff-only, --release-only or --dry-run")
    if a.signoff_only:
        given = [x.split("=")[0] for x in (sys.argv[1:] if argv is None else argv) if str(x).startswith("--")]
        bad = sorted(set(given) - set(SIGNOFF_ONLY_OPTIONS))
        if bad:
            raise SystemExit("--signoff-only runs on an existing --out and takes only %s, not %s" % (" ".join(SIGNOFF_ONLY_OPTIONS), " ".join(bad)))
    if a.release_only:
        bad = [n for n, v in (("--insert-tcl", a.insert_tcl), ("--plan-file", a.plan_file), ("--resume-route-from", a.resume_route_from), ("--avoid-short-scan", a.avoid_short_scan),
                              ("--no-freeze-unrelated", a.no_freeze_unrelated), ("--wire-window", a.wire_window), ("--macro-entry-search", a.macro_entry_search),
                              ("--avoid-frozen-m2", a.avoid_frozen_m2), ("--slot-radius-um", a.slot_radius_um), ("--dry-run", a.dry_run)) if v]
        if bad:
            raise SystemExit("--release-only runs on an existing --out and takes no insert / resume / dry-run option: %s" % " ".join(bad))
    if a.avoid_short_scan and (a.insert_tcl or a.resume_route_from):
        raise SystemExit("--avoid-short-scan requires a fresh default HB4 insert")
    retry_scan = a.avoid_short_scan.read_bytes() if a.avoid_short_scan else None
    boxes = retry_boxes(json.loads(retry_scan)) if retry_scan is not None else None
    custom = Path(a.insert_tcl).resolve() if a.insert_tcl else None
    if custom is not None and (not a.plan_file or not custom.is_file()):
        raise SystemExit("--insert-tcl needs an existing script and --plan-file")
    if a.allow_port_nets and not a.plan_file:
        raise SystemExit("--allow-port-nets needs --plan-file")
    supplied = read_pad_table(a.plan_file) if a.plan_file and custom is None else None
    if a.die_spots and not Path(a.die_spots).is_file():
        raise SystemExit("--die-spots: %s is missing" % a.die_spots)
    rt, base, kit, out = Path(a.rt), Path(a.base).resolve(), Path(a.kit).resolve(), Path(a.out).resolve()
    ro = rt / "tools/die_plan/post_route_drv"
    sys.path.insert(0, str(rt / "tools/die_plan"))      # hold_eco_internal (HB4 constants) of the SAME checkout as the Tcl, not of this file
    for need in (ro / "hold_eco_internal_insert.tcl", ro / "hold_eco_internal_route.tcl", rt / "tools/die_plan/hold_eco_internal.py"):
        if not need.is_file():
            raise SystemExit("missing %s" % need)
    routed = base / "6_final.odb"
    if not routed.is_file():
        routed = base / "5_route.odb"
    if not routed.is_file():
        raise SystemExit("no 6_final.odb / 5_route.odb in %s" % base)
    if a.release_only:
        return release_only(a, rt, base, kit, out, ro, ["-u", "%d:%d" % (os.getuid(), os.getgid())])
    if a.signoff_only:
        return signoff_only(a, rt, base, kit, out, routed)
    if out.exists() and any(out.iterdir()):
        raise SystemExit("%s exists and is not empty (never overwrite a previous ECO)" % out)
    previous = a.resume_route_from.resolve() if a.resume_route_from is not None else None
    prior = route_checkpoint(previous, base, kit, a.name, routed) if previous is not None else None
    if a.wire_window and custom is not None:
        raise SystemExit("--wire-window requires the standard HB4 insert")
    if a.wire_window and prior is not None and not prior.get("wire_window"):
        raise SystemExit("cannot enable --wire-window on a saved insert without it")
    if a.macro_entry_search and custom is not None:
        raise SystemExit("--macro-entry-search requires the standard HB4 insert")
    if a.macro_entry_search and prior is not None and not prior.get("macro_entry_search"):
        raise SystemExit("cannot enable --macro-entry-search on a saved insert without it")
    if a.avoid_frozen_m2 and custom is not None:
        raise SystemExit("--avoid-frozen-m2 requires the standard HB4 insert")
    if a.avoid_frozen_m2 and prior is not None and not prior.get("avoid_frozen_m2"):
        raise SystemExit("cannot enable --avoid-frozen-m2 on an unguarded saved insert")
    if previous is not None and (prior is None or a.dry_run or not a.first_signoff):
        raise SystemExit("--resume-route-from needs a matching legal insert and --first-signoff")
    user = ["-u", "%d:%d" % (os.getuid(), os.getgid())]
    dry = a.dry_run
    blocks, blocks_from = None, None
    spots = None
    if prior is not None:
        spots = recorded_spots(a.die_spots, a.die_spots_layers, prior.get("die_spots"), previous / "ins/spots.tsv")
        blocks_from = previous / "ins/blocks"
        blocks = recorded_blocks("--resume-route-from", a.block_dir, prior.get("blocks"), blocks_from)
    elif a.block_dir is not None:
        blocks_from = Path(a.block_dir)
        found = read_block_dir(blocks_from)
        if not dry:
            check_blocks(blocks_from, found, *block_tech(user, a.image, routed))
        blocks = block_record(found)
    for d in ("in", "ins", "dump"):
        (out / d).mkdir(parents=True, exist_ok=True)
    res = {"base": str(base), "routed": str(routed), "kit": str(kit), "name": a.name, "steps": {}}
    if blocks:
        copy_blocks(blocks_from, blocks, out / "ins/blocks")          # mounted as /out/blocks in the route session
        res["blocks"] = blocks
    if spots:
        shutil.copyfile(previous / "ins/spots.tsv", out / "ins/spots.tsv")
        res["die_spots"] = spots

    def finish(code, why):
        return write_result(out, res, code, why)

    # 1. first sign-off (its tt/ff session dumps carry the exact libraries and the STA session the endpoints are read from)
    so1 = Path(a.first_signoff).resolve() if a.first_signoff else out / "so_first"
    if not a.first_signoff:
        env = dict(os.environ, OT_SIGNOFF_PROFILE="minimal")
        run(signoff_cmd(rt, base, kit, a.name, so1, a.sign_image), out / "so_first.log", dry, env=env, cwd=str(rt))
    for c in ("ff", "tt"):
        if not dry and not (so1 / c / "session.tcl").is_file():
            return finish(3, "first sign-off has no %s/session.tcl: %s" % (c, so1))
    common = docker_common(user, so1, previous if prior is not None else None, dry)
    if prior is not None:
        for f in RESUME_FILES:
            link_readonly(previous / f, out / f)
        for key in ("steps", "limits", "custom_insert", "supplied_plan", "slot_radius_um", "avoid_frozen_m2", "macro_entry_search", "wire_window", "avoid_short_scan"):
            if key in prior:
                res[key] = prior[key]
        res["resumed_from"] = str(previous)
        drv_log = (out / "ins" / "drv.log").read_text()
    else:
        libs_all, libs_std = ([], [])
        if not dry:
            libs_all, libs_std = libs_from_receipt(so1 / "tt" / "libraries.json")
            (out / "ins" / "libs.txt").write_text("\n".join(libs_all) + "\n")
            if custom is not None and a.insert_corner == "ff":
                libs_std = libs_from_receipt(so1 / "ff" / "libraries.json")[1]
            (out / "ins" / "libs_std.txt").write_text("\n".join(libs_std) + "\n")

        # 2. endpoint dump from the sign-off's own sessions (ROUTE-LOSS 11-18: a current sign-off already wrote both tables)
        procs = []
        native = (not dry) and native_tables(so1)
        res["steps"]["endpoint_tables"] = "signoff" if native else "dump"
        for c in ("ff", "tt"):
            d = out / "dump" / c
            if native:
                d.mkdir(parents=True, exist_ok=True)
                shutil.copy(so1 / c / ("ep_%s.tsv" % c), d / ("ep_%s.tsv" % c))
                continue
            if not dry:
                shutil.copytree(so1 / c, d)
                (d / "session.tcl").write_text(patch_session((so1 / c / "session.tcl").read_text(), c))
                (d / "cmd.sh").write_text(retarget_cmd((so1 / c / "cmd.sh").read_text(), str(so1 / c), str(d), "hei_dump_%s_%d" % (c, os.getpid())))
                print("+ bash", d / "cmd.sh", flush=True)
                procs.append(subprocess.Popen(["bash", str(d / "cmd.sh")], stdout=open(d / "run.log", "w"), stderr=subprocess.STDOUT))
        if any(p.wait() for p in procs):
            return finish(3, "endpoint dump failed (dump/*/run.log)")
        if dry:
            return finish(0, "dry run")
        n = merge_endpoints(out / "dump", out / "hold_endpoints.tsv")
        res["steps"]["negative_hold_endpoints"] = n
        if custom is not None:
            shutil.copy(a.plan_file, out / "plan.tsv")
            res["custom_insert"] = {"tcl": str(custom), "plan": str(Path(a.plan_file).resolve()), "corner": a.insert_corner}
        elif supplied is not None:
            if a.hold_reserve_ps:
                supplied, n_raised, n_unmatched = reserve_supplied(supplied, out / "hold_endpoints.tsv", a.hold_reserve_ps)
                res["steps"]["reserve_supplied"] = {"raised": n_raised, "no_measured_slack": n_unmatched}
            (out / "plan.tsv").write_text("# supplied pad table %s\n" % a.plan_file + "".join("%s\t%d\n" % r for r in supplied))
            res["supplied_plan"] = {"file": str(Path(a.plan_file).resolve()), "allow_port_nets": a.allow_port_nets,
                                    "hb4": sum(n for _p, n in supplied)}
        elif run([sys.executable, "-I", str(rt / "tools/die_plan/hold_eco_internal.py"), "plan", str(out / "hold_endpoints.tsv"), str(out / "plan.tsv")]
               + (["--reserve-ps", "%g" % a.hold_reserve_ps] if a.hold_reserve_ps else []),
               out / "plan.log"):
            return finish(3, "hold_eco_internal.py plan failed (plan.log)")
        rows = [ln for ln in (out / "plan.tsv").read_text().splitlines() if ln and not ln.startswith("#")]
        res["steps"]["plan_rows"] = len(rows)
        if not rows:
            return finish(2, "no endpoint selected by the plan (nothing to pad)")
        viol = [] if custom is not None else check_limits(out / "hold_endpoints.tsv", out / "plan.tsv", a.max_worst_ps, a.max_ends, a.min_setup_room_ps)
        if supplied is not None:                                   # port-start ends are not in the FF-negative table: judge room on the full TT dump
            sys.path.insert(0, str(HERE))
            import hold_eco_internal as HEI
            viol = [v for v in viol if not v.startswith("setup_room ")]
            if not a.skip_setup_room:
                viol += supplied_room(out / "dump" / "tt" / "ep_tt.tsv", supplied, a.min_setup_room_ps, HEI.HB4_TT_MAX_PS)
        res["limits"] = {"max_worst_ps": a.max_worst_ps, "max_ends": a.max_ends, "min_setup_room_ps": a.min_setup_room_ps, "violations": viol}
        if a.hold_reserve_ps is not None:
            res["limits"]["hold_reserve_ps"] = a.hold_reserve_ps
        if viol:
            for v in viol:
                print("OT_LIMIT", v)
            return finish(4, "REFUSED by limits: " + "; ".join(viol))
        link_readonly(routed, out / "in" / "6_final.odb")           # mounted read-only: the routed DB itself is never opened for writing
        if custom is not None:
            # the sign-off times a routed base with its own SPEF: the custom insert (setup repair) needs the same parasitics.  A base written by an ECO has
            # no 6_final.spef: the SPEF its sign-off extracted (so1/tt/rcx.spef, the sign-off OF this database) is the same extraction (R37 T1: the setup step
            # failed the same way on 3 units, S2S_FRAME_UNRELIABLE, gap spread 176 ps, because the session extracted by itself)
            for cand in (base / "6_final.spef", so1 / "tt" / "rcx.spef"):
                if cand.is_file():
                    link_readonly(cand, out / "in" / "6_final.spef")
                    res["spef_for_insert"] = str(cand)
                    break
        if custom is None:
            # WELDED-PIN guard (TOOLFIX 12-24): a capture pin whose shape touches another macro's / a die port's pin shape ends on two nets once the ECO
            # moves it onto its hold_int net (pvd9381c1d: 35 shorts).  Read-only, before anything is inserted: a welded pin refuses the whole run.
            wrc = run(welded_cmd(common, a.name, os.getpid(), out, rt / "tools/die_plan", a.image), out / "ins" / "welded.log")
            wcode, wwhy, wrep = welded_check(out / "ins" / "welded.json", wrc)
            if wrep is not None:
                res["limits"]["welded"] = {k: wrep[k] for k in ("welded_pins", "welded_pairs", "too_close_pairs", "candidates", "seconds") if k in wrep}
                res["limits"]["welded_pins"] = [{"inst": w["inst"], "pin": w["pin"], "touching": w["touching"]} for w in wrep["welded"]]
                for tc in wrep["too_close"]:
                    print("OT_WARN too close %s nm < %s nm: %s/%s %s vs %s/%s" % (tc["gap_nm"], tc["min_nm"], tc["cand_shape"]["owner"], tc["cand_shape"]["pin"],
                          tc["cand_shape"]["layer"], tc["partner"]["owner"], tc["partner"]["pin"]))
                for w in wrep["welded"]:
                    for t in w["touching"]:
                        print("OT_WELDED %s/%s %s %s <-> %s/%s %s %s" % (w["inst"], w["pin"], t["cand_shape"]["layer"], t["cand_shape"]["rect"],
                              t["partner"]["owner"], t["partner"]["pin"], t["partner"]["layer"], t["partner"]["rect"]))
            if wcode:
                res["limits"]["violations"] = [wwhy]
                return finish(wcode, "REFUSED: " + wwhy if wcode == 4 else wwhy)
        setup_frame = None
        if custom is not None and custom.name == SETUP_INSERT and a.insert_corner == "tt":
            setup_frame = native_setup_vclk(so1 / "tt" / "corner.json")
            if setup_frame is not None:
                res["setup_vclk"] = {"clock": setup_frame[0], "latency_ps": float(setup_frame[1])}
        shutil.copy(out / "plan.tsv", out / "ins" / "plan.tsv")
        driver = custom_drv_tcl(custom.name, setup_frame) if custom is not None else drv_tcl(a.slot_radius_um, a.avoid_frozen_m2, a.macro_entry_search, a.wire_window)
        if a.die_spots:
            shutil.copyfile(a.die_spots, out / "ins" / "spots.tsv")           # mounted as /out/spots.tsv in the insert and the route sessions
            driver = driver.replace("source /ro/hold_eco_internal_insert.tcl\n", "set ::env(OT_HEI_SPOTS) /out/spots.tsv\nsource /ro/hold_eco_internal_insert.tcl\n") if custom is None else driver
            res["die_spots"] = {"file": str(Path(a.die_spots).resolve()), "rows": sum(1 for ln in Path(a.die_spots).read_text().splitlines() if re.match(r"\s*-?[0-9.]+\s", ln)), "layers": a.die_spots_layers,
                                "sha256": file_sha256(out / "ins" / "spots.tsv")}
        if boxes:
            driver = retry_driver(driver, boxes)
            res["avoid_short_scan"] = {"file": str(a.avoid_short_scan.resolve()), "boxes": len(boxes),
                                       "sha256": hashlib.sha256(retry_scan).hexdigest()}
        (out / "ins" / "drv.tcl").write_text(driver)
        if custom is not None:
            sdc = base / (routed.stem + ".sdc")
            shutil.copy(sdc if sdc.is_file() else kit / "constraint.sdc", out / "ins" / "in.sdc")
        if a.slot_radius_um is not None:
            res["slot_radius_um"] = a.slot_radius_um
        (out / "ins" / "netcheck.tcl").write_text(netcheck_tcl(a.allow_port_nets))
        (out / "ins" / "obs.tcl").write_text(OBS)

        # 3. insert, 4. incremental route of the touched nets only
        ins_rc = run(insert_cmd(common, a.name, os.getpid(), out, ro, kit, custom, a.image, a.max_cells_per_bin), out / "ins" / "drv.log")
        if ins_rc:
            note = route_exit_note(ins_rc, Path("/proc/meminfo").read_text())    # a kill / crash leaves no line in drv.log
            with open(out / "ins" / "drv.log", "a") as fh:
                fh.write("\nOT_HEI_INSERT_EXIT %s\n" % note)
            refused = bin_cap_evidence((out / "ins" / "drv.log").read_text(errors="replace"), a.max_cells_per_bin)[1]
            if refused:
                res["limits"]["violations"] = [refused]
                return finish(4, "REFUSED: " + refused)
            try:
                kind = insert_failure_cause((out / "ins" / "drv.log").read_text(errors="replace"))
            except OSError:
                kind = "cause not classified"
            return finish(3, "insert failed (ins/drv.log): %s; %s" % (note, kind))
        drv_log = (out / "ins" / "drv.log").read_text()
        if a.wire_window:
            if "OT_HEI wire_window enabled" not in drv_log.splitlines():
                return finish(3, "missing wire window evidence from insert")
            res["wire_window"] = True
        if a.macro_entry_search:
            if "OT_HEI macro_entry_search enabled" not in drv_log.splitlines():
                return finish(3, "missing macro entry search evidence from insert")
            res["macro_entry_search"] = True
        if a.avoid_frozen_m2:
            if "OT_HEI frozen_m2 rejected_sites " not in drv_log:
                return finish(3, "missing frozen M2 guard evidence from insert")
            res["avoid_frozen_m2"] = True
        if a.max_cells_per_bin:
            top, refused = bin_cap_evidence(drv_log, a.max_cells_per_bin)
            if refused:
                res["limits"]["violations"] = [refused]
                return finish(4, "REFUSED: " + refused)
            if top is None:
                return finish(3, "missing bin cap evidence from insert (ins/drv.log)")
            res["limits"]["max_cells_per_bin"] = {"cap": a.max_cells_per_bin, "max_bin_count": top}
        net_viol = [ln for ln in drv_log.splitlines() if ln.startswith("OT_LIMIT")]
        if net_viol:
            res["limits"]["violations"] = net_viol
            return finish(4, "REFUSED by limits: " + "; ".join(net_viol))
        skipped = [ln for ln in drv_log.splitlines() if ln.startswith("OT_HEI skip ")]
        if boxes and ("OT_HEI retry boxes %d" % len(boxes) not in drv_log.splitlines() or skipped):
            return finish(4, "REFUSED: short retry guard missing or incomplete placement (ins/drv.log)")
        if skipped:
            res["limits"]["skipped_ends"] = {"count": len(skipped), "first": skipped[:50]}
        if supplied is not None and skipped and len(skipped) >= len(supplied):       # nothing at all could be placed
            res["limits"]["violations"] = skipped
            return finish(4, "REFUSED: all %d supplied rows were skipped, e.g. %s" % (len(skipped), skipped[0]))
        if "DRV check_placement OK" not in drv_log:
            return finish(3, "check_placement did not pass after the insert (ins/drv.log)")
        if custom is not None and custom.name == SETUP_INSERT and empty_setup_repair(out / "ins", drv_log):
            # No route targets. Let the closer try the next step on the original, filled database.
            return finish(4, "REFUSED: setup repair made no cell edits (empty routing target list)")
    inserted = out / "INSERTED.json"
    pending = inserted.with_suffix(".tmp")
    pending.write_text(json.dumps(res, indent=1) + "\n")
    pending.replace(inserted)
    (out / "ins" / "route").mkdir(exist_ok=True)
    allow_cong_flag = a.allow_congestion
    freeze, fz_env = route_freeze_env(rt, a.freeze_unrelated, a.no_freeze_unrelated, grt_checkpoint(previous) if previous is not None else None)
    env = route_env(a.threads, kit, allow_cong_flag, a.drt_end_iter, fz_env, res["die_spots"]["layers"] if res.get("die_spots") else None, blocks=blocks)
    allow_cong = allow_cong_flag or int(os.environ.get("OT_HEI_ALLOW_CONGESTION") or 0)
    res["limits"]["freeze_unrelated"] = bool(freeze)
    res["limits"]["freeze_reason"] = freeze_why(a.freeze_unrelated, a.no_freeze_unrelated, grt_checkpoint(previous) if previous is not None else None)
    res["limits"]["allow_congestion"] = allow_cong        # RELEASE-ONLY 12-24: a later --release-only rebuilds the route env from the original run's values
    res["limits"]["drt_end_iter"] = a.drt_end_iter
    checkpoint = grt_checkpoint(previous) if previous is not None else None
    restart = []
    if checkpoint is not None:
        restart = ["-v", "%s:/resume:ro" % checkpoint, "-e", "OT_HEI_GRT_IN=/resume/hei_grt.odb"]
        res["resumed_stage"] = "detail_route"
    elif previous is not None:
        res["resumed_stage"] = "global_route"
    route_rc = route_passes(lambda xe: run(common + ["--name", eco_container(a.name, os.getpid()), "-v", "%s:/out" % (out / "ins"), "-v", "%s:/ro:ro" % ro, "-v", "%s:/work:ro" % kit] + env
                                           + xe + [a.image, OPENROAD, "-no_init", "-exit", "/ro/hold_eco_internal_route.tcl"], out / "ins" / "route.log"),
                            out / "ins" / "route.log", user_extra, restart, res)
    note = route_exit_note(route_rc, Path("/proc/meminfo").read_text())
    res["limits"]["route_exit"] = note
    with open(out / "ins" / "route.log", "a") as fh:
        fh.write("\nOT_HEI_ROUTE_EXIT %s\n" % note)
    routed2 = out / "ins" / "route" / "hei_routed.odb"
    if route_rc or not routed2.is_file() or "OT_HEI_ROUTE_DONE" not in (out / "ins" / "route.log").read_text():
        return finish(3, "incremental route failed (ins/route.log)")
    not_laid = blocks_not_laid(blocks, (out / "ins/route.log").read_text(errors="replace"), prior.get("die_spots") if prior is not None else None) if blocks else ""
    if not_laid:
        return finish(4, "REFUSED: --block-dir: %s (ins/route.log)" % not_laid)

    res["limits"]["first_route"] = {"hei_routed_sha256": file_sha256(routed2), "base_db": str(routed), "base_sha256": file_sha256(routed),
                                    "image": a.image, "rt": str(rt), "rt_sha": rt_sha(rt)}        # RELEASE-ONLY 12-24: what a later --release-only verifies

    def obstructions(odb_dir, odb_name):
        return count_obstructions(user, out, a.image, odb_dir, odb_name)
    if a.release_pass and freeze:
        res["limits"]["release_pass"] = release_pass(out / "ins", common, env, ro, kit, a.image, OPENROAD,
                                                     lambda cmd, log: run(cmd, log), end_iter=a.release_end_iter)
        if blocks and res["limits"]["release_pass"].get("adopted"):
            not_laid = blocks_not_laid(blocks, (out / "ins/pass2/route.log").read_text(errors="replace"))
            if not_laid:
                return finish(4, "REFUSED: --block-dir: %s (ins/pass2/route.log)" % not_laid)
    obs_in, obs_out = obstructions(out / "in", "6_final.odb"), obstructions(out / "ins" / "route", "hei_routed.odb")
    res["limits"]["obstructions_in"], res["limits"]["obstructions_out"] = obs_in, obs_out
    if obs_in is None or obs_out is None or obs_in != obs_out:
        msg = "pg_obstructions_left input %s output %s (the route step's temporary PG obstructions must all be gone)" % (obs_in, obs_out)
        print("OT_LIMIT", msg)
        res["limits"]["violations"] = [msg]
        return finish(4, "REFUSED by limits: " + msg)

    # 4b. FILL-REFILL (main, whenever the insert removed filler cells): refill the freed sites on the routed DB before sign-off
    n_removed = filler_removed(drv_log)
    res["filler_removed"] = n_removed
    if n_removed:
        for name, odb, src in (("fill_in", out / "in", "6_final.odb"), ("fill_out", out / "ins" / "route", "hei_routed.odb")):
            (out / (name + ".tcl")).write_text(empty_census_tcl("/d/" + src) if name == "fill_in" else refill_tcl("/d/" + src))
        def ora(tcl, dpath, ro):
            return subprocess.run(["docker", "run", "--rm"] + user + ["-v", "%s:/d%s" % (dpath, ":ro" if ro else ""), "-v", "%s:/t.tcl:ro" % tcl,
                                   a.image, OPENROAD, "-no_init", "-exit", "/t.tcl"], capture_output=True, text=True).stdout
        txt_in = ora(out / "fill_in.tcl", out / "in", True)
        txt_out = ora(out / "fill_out.tcl", out / "ins" / "route", False)
        (out / "fill.log").write_text(txt_in + txt_out)
        e_in, e_after = parse_sites(txt_in, "EMPTY_SITES"), parse_sites(txt_out, "EMPTY_SITES_AFTER")
        res["fill"] = {"empty_sites_input": e_in, "empty_sites_before_refill": parse_sites(txt_out, "EMPTY_SITES_BEFORE"), "empty_sites_after": e_after}
        fv = refill_verdict(e_in, e_after) if "FILL_DONE" in txt_out else ["filler refill did not finish (fill.log)"]
        if fv:
            res["limits"]["violations"] = fv
            return finish(4, "REFUSED: " + "; ".join(fv))
    if n_removed:                         # the receipted file is the REFILLED one: count the obstructions of exactly those bytes
        obs_out = obstructions(out / "ins" / "route", "hei_routed.odb")
        res["limits"]["obstructions_out"] = obs_out
        if obs_out is None or obs_out != obs_in:
            msg = "pg_obstructions_left after the refill: input %s output %s" % (obs_in, obs_out)
            res["limits"]["violations"] = [msg]
            return finish(4, "REFUSED by limits: " + msg)
    if a.stop_after_route:
        res["stopped_after_route"] = {"hei_routed_sha256": file_sha256(routed2), "hei_drc_sha256": file_sha256(out / "ins" / "route" / "hei_drc.rpt"), "obstructions_out": obs_out,
                                      "base_db": str(routed), "base_sha256": res["limits"]["first_route"]["base_sha256"], "image": a.image, "rt_sha": rt_sha(rt)}
        return finish(RC_GATES_NOT_RUN, ROUTED_ONLY + ": run the same --base --kit --name --out with --signoff-only")
    return final_signoff(a, rt, base, kit, out, user, res, obs_out)


if __name__ == "__main__":
    sys.exit(main())
