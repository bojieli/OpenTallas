"""S81-LEAF-OVF 12-17 PAD-KEEPOUT in a REAL OpenROAD route: a 40 x 40 um fixture block (ASAP7 tech, vertical M7 VDD / VSS straps, a
clock-tap and a reset pin on M7, 13 signal nets whose pins sit on M8 / M9 exactly in line with the pad windows) is taken through the
ORFS stage order with the hooks the REAL generator writes (gen_phys.install_pad_keepout + route_prehook.wrap):

  place   process: read the floorplan db, source PRE_GLOBAL_PLACE_TCL (ot_pad_halo), write 3_place.odb
  grt     process: read 3_place.odb, source PRE_GLOBAL_ROUTE_TCL inside a proc (ORFS global_route.tcl:9 global_route_helper), global_route,
                   write 5_1_grt.odb
  drt     process: read 5_1_grt.odb (a NEW process, as ORFS detail_route.tcl:3 load_design 5_1_grt.odb: nothing of the grt process
                   survives), detailed_route with ::all_args, source POST_DETAIL_ROUTE_TCL at top level (detail_route.tcl:71), write
                   5_2_route.odb (detail_route.tcl:85 orfs_write_db)

then the SAME checker the fleet uses (odb_short_scan.load_odb + die_pads_record, OT_DIE_PADS=1) on the saved 5_2_route.odb, and an
obstruction census of every saved database read back from disk.  The control arm is the same fixture and flow with no keepout.

  T1 pads free: keepout arm pg_hits == tap_hits == 0 (each of M8 and M9), control arm pg_hits > 0 and tap_hits > 0 on M8 AND M9
  T2 denominator: the pads ot_pad_keepout covered (its log line, pg / tap) EQUAL the checker's pg_pads / tap_pads, both > 0
  T3 no leftovers: 5_2_route.odb from disk has exactly the floorplan's obstructions (count and rectangles), no OT_PAD_KEEPOUT one;
     the two pre-existing obstructions over pads (a one-track m8_grant-style M8 strip across a pad row and an M9 obstruction with the
     very rectangle of a pad) survive

Needs OpenROAD: OT_PAD_ROUTE_IMAGE=<orfs docker image> (openroad and the ASAP7 tech LEF from the image), or OT_PAD_ROUTE_OPENROAD=<binary>
with OT_PAD_ROUTE_TECH_LEF=<asap7 tech lef>.  Neither set: skipped (never reported as passed)."""
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

import gen_phys as G
import route_prehook

HERE = Path(__file__).resolve().parent
IMAGE = os.environ.get("OT_PAD_ROUTE_IMAGE", "").strip()
NATIVE = os.environ.get("OT_PAD_ROUTE_OPENROAD", "").strip()
IMG_OR = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
IMG_LEF = "/OpenROAD-flow-scripts/flow/platforms/asap7/lef/asap7_tech_1x_201209.lef"

pytestmark = pytest.mark.skipif(not (IMAGE and shutil.which("docker")) and not (NATIVE and os.environ.get("OT_PAD_ROUTE_TECH_LEF")),
                                reason="needs real OpenROAD: OT_PAD_ROUTE_IMAGE (docker) or OT_PAD_ROUTE_OPENROAD + OT_PAD_ROUTE_TECH_LEF")

DIE = 40000                                    # dbu (ASAP7 tech LEF: 1000 / um)
STRAPS = (("VDD", 10000), ("VSS", 20000), ("VDD", 30000))     # M7, 0.288 um wide, full height
PG_ROWS = (6480, 10800, 15120, 19440, 23760, 28080, 32400)    # die_pads_of rows: 2.16 + 4.32 k um, >= 4.411 um from S / N
TAPS = (("clk_t0", 15040, 17280), ("rst_n", 24960, 21600))    # M7 tap / reset pins
H_ROWS = PG_ROWS[:-1] + (17280, 21600)         # M8 nets left -> right, in line with the pad rows and the two taps (32.4 = recipe strip)
V_COLS = (10000, 20000, 30000, 15040, 24960)   # M9 nets bottom -> top, in line with the straps and the two taps
PRE_OBS = (("M8", 2000, 32380, 38000, 32420),  # m8_grant-style one-track M8 obstruction across the 32.4 um pad row
           ("M9", 29856, 27980, 30144, 28180)) # an M9 obstruction with exactly the rectangle of the x = 30 / y = 28.08 PG pad


def fixture_def():
    pins, nets = [], []
    for i, y in enumerate(H_ROWS):
        n = "h%d" % i
        nets.append("- %s ( PIN %s_a ) ( PIN %s_b ) + USE SIGNAL ;" % (n, n, n))
        for s, x in (("a", 40), ("b", DIE - 40)):
            pins.append("- %s_%s + NET %s + DIRECTION INPUT + USE SIGNAL + LAYER M8 ( -40 -20 ) ( 40 20 ) + FIXED ( %d %d ) N ;" % (n, s, n, x, y))
    for i, x in enumerate(V_COLS):
        n = "v%d" % i
        nets.append("- %s ( PIN %s_a ) ( PIN %s_b ) + USE SIGNAL ;" % (n, n, n))
        for s, y in (("a", 40), ("b", DIE - 40)):
            pins.append("- %s_%s + NET %s + DIRECTION INPUT + USE SIGNAL + LAYER M9 ( -20 -40 ) ( 20 40 ) + FIXED ( %d %d ) N ;" % (n, s, n, x, y))
    for name, x, y in TAPS:
        nets.append("- %s ( PIN %s ) + USE SIGNAL ;" % (name, name))
        pins.append("- %s + NET %s + DIRECTION INPUT + USE SIGNAL + LAYER M7 ( -32 -32 ) ( 32 32 ) + FIXED ( %d %d ) N ;" % (name, name, x, y))
    sp = []
    for net, use in (("VDD", "POWER"), ("VSS", "GROUND")):
        xs = [x for n, x in STRAPS if n == net]
        segs = "\n    NEW ".join("M7 288 + SHAPE STRIPE ( %d 200 ) ( %d %d )" % (x, x, DIE - 200) for x in xs)
        sp.append("- %s + ROUTED %s + USE %s ;" % (net, segs, use))
    blk = ["- LAYER %s RECT ( %d %d ) ( %d %d ) ;" % r for r in PRE_OBS]
    return "\n".join([
        "VERSION 5.8 ;", "DIVIDERCHAR \"/\" ;", "BUSBITCHARS \"[]\" ;", "DESIGN padfix ;", "UNITS DISTANCE MICRONS 1000 ;",
        "DIEAREA ( 0 0 ) ( %d %d ) ;" % (DIE, DIE),
        "PINS %d ;" % len(pins), *pins, "END PINS",
        "BLOCKAGES %d ;" % len(blk), *blk, "END BLOCKAGES",
        "SPECIALNETS %d ;" % len(sp), *sp, "END SPECIALNETS",
        "NETS %d ;" % len(nets), *nets, "END NETS", "END DESIGN", ""])


TRACKS = "\n".join("make_tracks %s -x_offset 0 -x_pitch %s -y_offset 0 -y_pitch %s" % (l, p, p)
                   for l, p in (("M1", 0.036), ("M2", 0.039), ("M3", 0.036), ("M4", 0.048), ("M5", 0.048), ("M6", 0.064),
                                ("M7", 0.064), ("M8", 0.08), ("M9", 0.08)))

STAGES = {
    "floorplan": """read_lef $::env(OT_TECH_LEF)
read_def /w/fixture.def
%s
write_db /w/2_floorplan.odb
""" % TRACKS,
    "place": """read_db /w/2_floorplan.odb
if {[info exists ::env(PRE_GLOBAL_PLACE_TCL)] && $::env(PRE_GLOBAL_PLACE_TCL) ne ""} { source $::env(PRE_GLOBAL_PLACE_TCL) }
write_db /w/3_place.odb
""",
    "grt": """read_db /w/3_place.odb
set_routing_layers -signal M8-M9
proc global_route_helper {} {
  if {[info exists ::env(PRE_GLOBAL_ROUTE_TCL)] && $::env(PRE_GLOBAL_ROUTE_TCL) ne ""} { source $::env(PRE_GLOBAL_ROUTE_TCL) }
  global_route -verbose
}
global_route_helper
write_db /w/5_1_grt.odb
""",
    "drt": """read_db /w/5_1_grt.odb
puts "OT_FIX_DRT_PROCESS keepout_procs_defined=[expr {[info procs ot_pad_keepout] ne {}}]"
set all_args [list -output_drc /w/5_route_drc.rpt -verbose 1]
detailed_route {*}$all_args
puts "OT_FIX_DRT_VIOLATIONS [drt::detailed_route_num_drvs]"
if {[info exists ::env(POST_DETAIL_ROUTE_TCL)] && $::env(POST_DETAIL_ROUTE_TCL) ne ""} { source $::env(POST_DETAIL_ROUTE_TCL) }
write_db /w/5_2_route.odb
""",
    "census": """read_db /w/$::env(OT_FIX_DB).odb
set b [ord::get_db_block]
set obs {}
foreach o [$b getObstructions] {
  set bb [$o getBBox]
  lappend obs "\\"[[$bb getTechLayer] getName] [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax] [expr {[odb::dbIntProperty_find $o OT_PAD_KEEPOUT] ne {NULL}}]\\""
}
puts "OT_FIX_CENSUS {\\"db\\": \\"$::env(OT_FIX_DB)\\", \\"blockages\\": [llength [$b getBlockages]], \\"obstructions\\": \\[[join $obs ,]\\]}"
""",
}

SCAN = """import json, os, sys
sys.path.insert(0, "/t")
os.environ["OT_DIE_PADS"] = "1"
import odb_short_scan as O
S, _dbu, stats, _name = O.load_odb("/w/5_2_route.odb")
rec = O.die_pads_record(S)
rec["wired"], rec["nets"] = stats.get("wired"), stats.get("nets")
rec["by_layer"] = {L: {k: v for k, v in O.die_pad_hits(S, S.die_pads, layers=(L,)).items() if k.endswith("_hits")} for L in ("M8", "M9")}
print("OT_FIX_SCAN " + json.dumps(rec, sort_keys=True), flush=True)
"""

BASE_HOOKS = {"base_gpl.tcl": 'puts "OT_FIX_BASE_GPL ran"\n',
              "base_grt.tcl": 'puts "OT_FIX_BASE_GRT obstructions=[llength [[ord::get_db_block] getObstructions]]"\n',
              "base_drt.tcl": 'puts "OT_FIX_BASE_POST_DRT obstructions=[llength [[ord::get_db_block] getObstructions]]"\n'}


def _openroad(run, kit, script, env, python=False):
    args = (["-python"] if python else []) + ["-no_init", "-exit", "/w/" + script]
    if IMAGE:
        cmd = ["docker", "run", "--rm", "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/w" % run, "-v", "%s:/work" % kit,
               "-v", "%s:/t:ro" % HERE, "--entrypoint", IMG_OR]
        for k, v in env.items():
            cmd += ["-e", "%s=%s" % (k, v)]
        cmd += [IMAGE] + args
        r = subprocess.run(cmd, capture_output=True, text=True)
    else:      # native: /w, /work, /t are the run dir, kit dir and this dir (bind them yourself, e.g. with a container of your own)
        r = subprocess.run([NATIVE] + args, capture_output=True, text=True, env=dict(os.environ, **env))
    (Path(run) / ("%s%s.log" % (script, "." + env["OT_FIX_DB"] if "OT_FIX_DB" in env else ""))).write_text(r.stdout + r.stderr)
    assert r.returncode == 0, "%s failed rc %d:\n%s" % (script, r.returncode, (r.stdout + r.stderr)[-4000:])
    return r.stdout


def run_arm(root, keepout):
    """one arm: kit hooks from the real generator, the four stage processes, the checker, the census -> dict of results"""
    run, kit = root / "run", root / "kit"
    run.mkdir(parents=True)
    kit.mkdir()
    for n, body in BASE_HOOKS.items():
        (kit / n).write_text(body)
    (kit / "config.mk").write_text("export PRE_GLOBAL_PLACE_TCL = /work/base_gpl.tcl\nexport PRE_GLOBAL_ROUTE_TCL = /work/base_grt.tcl\n"
                                   "export POST_DETAIL_ROUTE_TCL = /work/base_drt.tcl\n")
    rows = G.install_pad_keepout(kit, "ot_s81sl_leaf__t15" if keepout else "fa", {})
    assert bool(rows) is keepout
    assert route_prehook.wrap(kit)["status"] == "wrapped"      # the generator's last step on every kit (gen_phys main)
    mk = (kit / "config.mk").read_text().splitlines()
    env = {v: G._last_hook(mk, v) for v in ("PRE_GLOBAL_PLACE_TCL", "PRE_GLOBAL_ROUTE_TCL", "POST_DETAIL_ROUTE_TCL")}
    env.update(OT_TECH_LEF=IMG_LEF if IMAGE else os.environ.get("OT_PAD_ROUTE_TECH_LEF", ""), RESULTS_DIR="/w")
    (run / "fixture.def").write_text(fixture_def())
    for n, body in STAGES.items():
        (run / (n + ".tcl")).write_text(body)
    (run / "scan.py").write_text(SCAN)
    logs = {n: _openroad(run, kit, n + ".tcl", env) for n in ("floorplan", "place", "grt", "drt")}
    logs["census"] = "".join(_openroad(run, kit, "census.tcl", dict(OT_FIX_DB=f)) for f in
                             ("2_floorplan", "3_place", "5_1_grt", "5_2_route.prehook", "5_2_route") if (run / (f + ".odb")).is_file())
    scan = _openroad(run, kit, "scan.py", {}, python=True)
    rec = json.loads(re.search(r"^OT_FIX_SCAN (.*)$", scan, re.M).group(1))
    census = {c["db"]: c for c in (json.loads(m) for m in re.findall(r"^OT_FIX_CENSUS (.*)$", logs["census"], re.M))}
    out = dict(logs=logs, scan=rec, census=census, env=env)
    m = re.search(r"OT_PAD_KEEPOUT pads=(\d+) pg=(\d+) tap=(\d+) obstructions=(\d+)", logs["grt"])
    out["keepout"] = dict(zip(("pads", "pg", "tap", "obstructions"), map(int, m.groups()))) if m else None
    m = re.search(r"OT_PAD_KEEPOUT_REMOVE removed=(\d+) pad_matched=(\d+) kept=(\d+)", logs["drt"])
    out["removed"] = dict(zip(("removed", "pad_matched", "kept"), map(int, m.groups()))) if m else None
    out["drv"] = int(re.search(r"OT_FIX_DRT_VIOLATIONS (\d+)", logs["drt"]).group(1))
    out["census_counts"] = {db: dict(obstructions=len(c["obstructions"]), marked=sum(o.endswith(" 1") for o in c["obstructions"]),
                                     blockages=c["blockages"]) for db, c in census.items()}
    print("OT_FIX_RESULT keepout=%s %s" % (keepout, json.dumps({k: out[k] for k in ("scan", "keepout", "removed", "drv", "census_counts")},
                                                                sort_keys=True)))
    return out


@pytest.fixture(scope="module")
def arms(tmp_path_factory):
    base = Path(os.environ["OT_PAD_ROUTE_DIR"]) if os.environ.get("OT_PAD_ROUTE_DIR") else tmp_path_factory.mktemp("padroute")
    base.mkdir(parents=True, exist_ok=True)
    tag = str(os.getpid())
    return {k: run_arm(base / ("%s_%s" % (tag, "keepout" if k else "control")), k) for k in (False, True)}


def _rects(c):
    return sorted(o.rsplit(" ", 1)[0] for o in c["obstructions"])


def test_t1_pads_are_free_with_the_keepout_and_hit_without_it(arms):
    ctl, ko = arms[False]["scan"], arms[True]["scan"]
    for rec in (ctl, ko):                     # both scans really looked: pads found, upper-layer shapes examined
        assert rec["checked"] is True and rec["pg_pads"] > 0 and rec["tap_pads"] > 0 and rec["shapes_checked"] > 0
    for L in ("M8", "M9"):                    # the fixture is not vacuous: without the keepout signal metal sits in pads on both layers
        assert ctl["by_layer"][L]["pg_hits"] > 0 and ctl["by_layer"][L]["tap_hits"] > 0, (L, ctl["by_layer"])
    assert ko["pg_hits"] == 0 and ko["tap_hits"] == 0, ko
    assert ko["by_layer"] == {"M8": {"pg_hits": 0, "tap_hits": 0}, "M9": {"pg_hits": 0, "tap_hits": 0}}
    assert arms[True]["drv"] == 0             # routed clean, every net wired (the checker would refuse a vacuous db)


def test_t2_keepout_covers_exactly_the_checkers_pads(arms):
    k, rec = arms[True]["keepout"], arms[True]["scan"]
    assert k is not None, "ot_pad_keepout never ran in the grt process"
    assert k["pg"] > 0 and k["tap"] > 0
    assert (k["pg"], k["tap"]) == (rec["pg_pads"], rec["tap_pads"])
    assert k["obstructions"] == 2 * (k["pg"] + k["tap"])          # M8 + M9 over every pad
    grt = arms[True]["census"]["5_1_grt"]                          # and they are in the saved grt db, marked
    assert sum(o.endswith(" 1") for o in grt["obstructions"]) == k["obstructions"]
    assert len(grt["obstructions"]) == len(PRE_OBS) + k["obstructions"]


def test_t3_the_saved_routed_db_has_only_the_preexisting_obstructions(arms):
    c = arms[True]["census"]
    pre = c["2_floorplan"]
    assert len(pre["obstructions"]) == len(PRE_OBS)
    assert _rects(pre) == sorted("%s %d %d %d %d" % r for r in PRE_OBS)
    routed = c["5_2_route"]                                        # read back from disk in a fresh process
    assert len(routed["obstructions"]) == len(pre["obstructions"])
    assert _rects(routed) == _rects(pre)                           # the m8_grant strip and the pad-exact M9 obstruction survive
    assert not any(o.endswith(" 1") for o in routed["obstructions"])
    r = arms[True]["removed"]
    assert r == {"removed": 2 * (arms[True]["keepout"]["pg"] + arms[True]["keepout"]["tap"]),
                 "pad_matched": r["removed"], "kept": len(PRE_OBS)}
    # the drt process is a NEW process: the keepout procs were not loaded until the POST hook sourced pad_keepout.tcl again
    assert "keepout_procs_defined=0" in arms[True]["logs"]["drt"]
    # the kit's own POST_DETAIL_ROUTE hook ran first, with the keepouts still in place
    drt = arms[True]["logs"]["drt"]
    m = re.search(r"OT_FIX_BASE_POST_DRT obstructions=(\d+)", drt)
    assert m and int(m.group(1)) == len(PRE_OBS) + r["removed"]
    assert drt.index("OT_FIX_BASE_POST_DRT") < drt.index("OT_PAD_KEEPOUT_REMOVE")
