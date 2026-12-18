"""S81-LEAF-OVF 12-17 PAD-KEEPOUT in a REAL OpenROAD route: a 40 x 40 um fixture block (ASAP7 tech, vertical M7 VDD / VSS straps, a
clock-tap and a reset pin on M7, 13 signal nets whose pins sit on M8 / M9 exactly in line with the pad windows) is taken through the
ORFS stage order with the hooks the REAL generator writes (gen_phys.install_pad_keepout + route_prehook.wrap):

  place   process: read the floorplan db, source PRE_GLOBAL_PLACE_TCL (ot_pad_halo), write 3_place.odb
  grt     process: read 3_place.odb, source PRE_GLOBAL_ROUTE_TCL inside a proc (ORFS global_route.tcl:9 global_route_helper), global_route,
                   write 5_1_grt.odb
  drt     process: read 5_1_grt.odb (a NEW process, as ORFS detail_route.tcl:3 load_design 5_1_grt.odb: nothing of the grt process
                   survives), detailed_route with ::all_args, source POST_DETAIL_ROUTE_TCL at top level (detail_route.tcl:71), write
                   5_2_route.odb (detail_route.tcl:85 orfs_write_db)

then the SAME checker the fleet uses (odb_short_scan.load_odb + die_pads_record, OT_DIE_PADS=1) on the saved 5_2_route.odb, an
obstruction census of every saved database read back from disk, and the REAL stage-1 binding digest (route_digest.py) of the prehook
seed 5_2_route.prehook.odb against the final 5_2_route.odb.  Arms (ARMS): control (no keepout), keepout (plan key true, prehook-wrapped
as the generator does), keepout_noprehook (the pad_drt_post removal alone), and three M9-recipe arms that run the REAL m9apply.py on the
kit: m9full_control (m9stack + S81B_TAPPADS), m9notap_control / m9notap_keepout (m9stack without S81B_TAPPADS, as t45).

  T1 pads free: keepout arms pg_hits == tap_hits == 0 (each of M8 and M9), control arm pg_hits > 0 and tap_hits > 0 on M8 AND M9
  T2 denominator: the pads ot_pad_keepout covered (its log line, pg / tap) EQUAL the checker's pg_pads / tap_pads, both > 0
  T3 no leftovers: 5_2_route.odb from disk has exactly the floorplan's obstructions (count and rectangles), no OT_PAD_KEEPOUT one;
     the two pre-existing obstructions over pads (a one-track m8_grant-style M8 strip across a pad row and an M9 obstruction with the
     very rectangle of a pad) survive
  B1 seed = final: route_digest equal on every prehook-wrapped arm (the prehook takes the marked keepouts off before its save)
  B2 m9apply: m9stack runs before the keepout in pad_grt_pre.tcl; m9stack alone keeps the PG pads free; without S81B_TAPPADS the taps
     are hit and the keepout closes them; the keepout duplicates m9stack's PG pads (counted)
  F3 ot_pad_keepout twice before GRT (keepout_twice): 46 tagged obstructions, not 92; the same routed geometry (route_digest)
  F4 the reverse order m9apply -> install_pad_keepout (m9first_keepout): the keepout laid again after m9stack, pads free
  F5 the REAL physloop ECO re-route (eco_reroute.tcl) of a routed db: block property OT_PAD_KEEPOUT_ROUTE -> keepout laid again,
     pads free, none left in edited.odb; OT_PAD_ECO=0 / a block routed without it -> straight through the pads, no-op
OT_PAD_ROUTE_ARMS=a,b,... routes only those arms / ECOs (the tests needing others are skipped).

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
S, _dbu, stats, _name = O.load_odb(os.environ.get("OT_FIX_SCAN_DB") or "/w/5_2_route.odb")
rec = O.die_pads_record(S)
rec["wired"], rec["nets"] = stats.get("wired"), stats.get("nets")
rec["by_layer"] = {L: {k: v for k, v in O.die_pad_hits(S, S.die_pads, layers=(L,)).items() if k.endswith("_hits")} for L in ("M8", "M9")}
print("OT_FIX_SCAN " + json.dumps(rec, sort_keys=True), flush=True)
"""

BASE_HOOKS = {"base_gpl.tcl": 'puts "OT_FIX_BASE_GPL ran"\n',
              "base_grt.tcl": 'puts "OT_FIX_BASE_GRT obstructions=[llength [[ord::get_db_block] getObstructions]]"\n',
              "base_drt.tcl": 'puts "OT_FIX_BASE_POST_DRT obstructions=[llength [[ord::get_db_block] getObstructions]]"\n'}


def _openroad(run, kit, script, env, python=False, mounts=(), check=True):
    args = (["-python"] if python else []) + ["-no_init", "-exit", script if script.startswith("/") else "/w/" + script]
    if IMAGE:
        cmd = ["docker", "run", "--rm", "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/w" % run, "-v", "%s:/work" % kit,
               "-v", "%s:/t:ro" % HERE, "--entrypoint", IMG_OR]
        for host, inside in mounts:
            cmd += ["-v", "%s:%s" % (host, inside)]
        for k, v in env.items():
            cmd += ["-e", "%s=%s" % (k, v)]
        cmd += [IMAGE] + args
        r = subprocess.run(cmd, capture_output=True, text=True)
    else:      # native: /w, /work, /t are the run dir, kit dir and this dir (bind them yourself, e.g. with a container of your own)
        r = subprocess.run([NATIVE] + args, capture_output=True, text=True, env=dict(os.environ, **env))
    (Path(run) / ("%s%s.log" % (os.path.basename(script), "." + env["OT_FIX_DB"] if "OT_FIX_DB" in env else ""))).write_text(r.stdout + r.stderr)
    if not check:
        return r
    assert r.returncode == 0, "%s failed rc %d:\n%s" % (script, r.returncode, (r.stdout + r.stderr)[-4000:])
    return r.stdout


PDN_M7 = "add_pdn_stripe -grid top -layer {M7} -width {0.288} -spacing {9.712} -pitch {20.0} -offset {10.0}\n"   # = STRAPS (stack14.m7_straps)
ARMS = {           # name: (pad keepout key on, route_prehook wrap, m9apply: None | "full" | "notap", m9apply BEFORE install_pad_keepout,
                   #        the kit's own GRT hook calls ot_pad_keepout a second time)
    "control": (False, True, None, False, False),
    "keepout": (True, True, None, False, False),
    "keepout_noprehook": (True, False, None, False, False),     # a kit the prehook did not wrap: the pad_drt_post removal alone
    "m9full_control": (False, True, "full", False, False),      # m9apply as it is today: m9stack PG pads + S81B_TAPPADS
    "m9notap_control": (False, True, "notap", False, False),    # an m9 kit made by a copy without S81B_TAPPADS (t45)
    "m9notap_keepout": (True, True, "notap", False, False),
    "m9first_keepout": (True, True, "notap", True, False),      # F4: the REVERSE order, m9apply first, then install_pad_keepout
    "keepout_twice": (True, True, None, False, True),           # F3: ot_pad_keepout twice before GRT (its own pre-removal)
}
TWICE_GRT = ('ot_pad_keepout\n'
             'set ot_fx_m 0\n'
             'foreach o [[ord::get_db_block] getObstructions] { if {[odb::dbIntProperty_find $o OT_PAD_KEEPOUT] ne "NULL"} { incr ot_fx_m } }\n'
             'puts "OT_FIX_TWICE marked=$ot_fx_m total=[llength [[ord::get_db_block] getObstructions]]"\n')


def _grab(pat, text, keys):
    m = re.search(pat, text)
    return dict(zip(keys, map(int, m.groups()))) if m else None


def run_arm(root, name):
    """one arm: kit hooks from the real generator (+ the real route_prehook.wrap, + the real m9apply.py), the four stage processes,
    the checker, the obstruction census of every saved db, route_digest(prehook seed, final) -> dict of results"""
    keepout, prehook, m9, m9_first, twice = ARMS[name]
    run, kit = root / "run", root / "kit"
    run.mkdir(parents=True)
    kit.mkdir()
    for n, body in BASE_HOOKS.items():
        (kit / n).write_text(body)
    (kit / "config.mk").write_text("export DIE_AREA = 0 0 40 40\nexport CORE_AREA = 0 0 40 40\n"
                                   "export PRE_GLOBAL_PLACE_TCL = /work/base_gpl.tcl\nexport PRE_GLOBAL_ROUTE_TCL = /work/base_grt.tcl\n"
                                   "export POST_DETAIL_ROUTE_TCL = /work/base_drt.tcl\n")
    (kit / "pdn.tcl").write_text(PDN_M7)
    if twice:
        (kit / "base_grt.tcl").write_text(BASE_HOOKS["base_grt.tcl"] + TWICE_GRT)

    def m9apply():                            # m9apply prepends m9stack to the LAST PRE_GLOBAL_ROUTE file of the kit as it is then
        r = subprocess.run(["python3", str(HERE / "m9apply.py"), str(kit)], capture_output=True, text=True)
        assert r.returncode == 0, r.stdout + r.stderr
        if m9 == "notap":
            s = (kit / "m9stack.tcl").read_text()
            (kit / "m9stack.tcl").write_text(s[:s.index("# S81B_TAPPADS")])
    if m9 and m9_first:
        m9apply()
    rows = G.install_pad_keepout(kit, "ot_s81sl_leaf__t15", {"pad_keepout": True} if keepout else {})
    assert bool(rows) is keepout
    if prehook:
        assert route_prehook.wrap(kit)["status"] == "wrapped"      # the generator's last step on every kit (gen_phys main)
    if m9 and not m9_first:
        m9apply()
    mk = (kit / "config.mk").read_text().splitlines()
    env = {v: G._last_hook(mk, v) for v in ("PRE_GLOBAL_PLACE_TCL", "PRE_GLOBAL_ROUTE_TCL", "POST_DETAIL_ROUTE_TCL")}
    env.update(OT_TECH_LEF=IMG_LEF if IMAGE else os.environ.get("OT_PAD_ROUTE_TECH_LEF", ""), RESULTS_DIR="/w")
    (run / "fixture.def").write_text(fixture_def())
    for n, body in STAGES.items():
        (run / (n + ".tcl")).write_text(body)
    (run / "scan.py").write_text(SCAN)
    logs = {n: _openroad(run, kit, n + ".tcl", env) for n in ("floorplan", "place", "grt", "drt")}
    dbs = [f for f in ("2_floorplan", "3_place", "5_1_grt", "5_2_route.prehook", "5_2_route") if (run / (f + ".odb")).is_file()]
    logs["census"] = "".join(_openroad(run, kit, "census.tcl", dict(OT_FIX_DB=f)) for f in dbs)
    rec = json.loads(re.search(r"^OT_FIX_SCAN (.*)$", _openroad(run, kit, "scan.py", {}, python=True), re.M).group(1))
    census = {c["db"]: c for c in (json.loads(m) for m in re.findall(r"^OT_FIX_CENSUS (.*)$", logs["census"], re.M))}
    out = dict(name=name, logs=logs, scan=rec, census=census, env=env, grt_hook=(kit / env["PRE_GLOBAL_ROUTE_TCL"][6:]).read_text(), run=run,
               kit=kit)
    out["twice"] = _grab(r"OT_FIX_TWICE marked=(\d+) total=(\d+)", logs["grt"], ("marked", "total"))
    out["keepout"] = _grab(r"OT_PAD_KEEPOUT pads=(\d+) pg=(\d+) tap=(\d+) obstructions=(\d+)", logs["grt"], ("pads", "pg", "tap", "obstructions"))
    out["removed"] = _grab(r"OT_PAD_KEEPOUT_REMOVE removed=(\d+) pad_matched=(\d+) kept=(\d+)", logs["drt"], ("removed", "pad_matched", "kept"))
    m = re.search(r"OT_PREHOOK pad keepouts \(OT_PAD_KEEPOUT\) removed before the save: (\d+)", logs["drt"])
    out["prehook_removed"] = int(m.group(1)) if m else 0
    out["drv"] = int(re.search(r"OT_FIX_DRT_VIOLATIONS (\d+)", logs["drt"]).group(1))
    out["census_counts"] = {db: dict(obstructions=len(c["obstructions"]), marked=sum(o.endswith(" 1") for o in c["obstructions"]),
                                     blockages=c["blockages"]) for db, c in census.items()}
    out["digest"] = None
    if (run / "5_2_route.prehook.odb").is_file():         # the REAL stage-1 binding digest of seed (prehook) against final
        _openroad(run, kit, "/t/route_digest.py", dict(OT_RD_SEED="/w/5_2_route.prehook.odb", OT_RD_FINAL="/w/5_2_route.odb",
                                                       OT_RD_OUT="/w/digest.json", OT_RD_TMP="/w/rdtmp"), python=True)
        out["digest"] = json.loads((run / "digest.json").read_text())
    print("OT_FIX_RESULT %s %s" % (name, json.dumps(dict({k: out[k] for k in ("keepout", "removed", "prehook_removed", "drv", "census_counts")},
                                                         hits={k: out["scan"][k] for k in ("pg_hits", "tap_hits", "pg_pads", "tap_pads", "by_layer")},
                                                         digest_equal=(out["digest"] or {}).get("equal"),
                                                         digest_difference=(out["digest"] or {}).get("difference")), sort_keys=True)))
    return out


RIP = ["h%d" % i for i in range(len(H_ROWS))] + ["v%d" % i for i in range(len(V_COLS))]
ECOS = {           # name: (routed arm whose 5_2_route.odb is re-routed, extra env)
    "eco_on": ("keepout", {}),                  # a block routed with the keepout: the ECO lays it again (block property)
    "eco_off": ("keepout", {"OT_PAD_ECO": "0"}),  # the same block, opted out: control, the re-route crosses the pads
    "eco_ctl": ("control", {}),                 # a block routed WITHOUT the keepout: the ECO path is a no-op
}


def run_eco(root, src, name, extra):
    """F5: the REAL physloop ECO re-route (tools/physloop/actions/eco_reroute.tcl, ER_MODE=nets) of every signal net of a routed
    5_2_route.odb, staged as eco_reroute.py session() stages it (script, clk_freeze.tcl and pad_keepout.tcl copied beside each other in
    the session's out dir); then the same checker and census on its edited.odb"""
    out = root / name
    out.mkdir(parents=True)
    for f in (HERE.parent / "physloop" / "actions" / "eco_reroute.tcl", HERE / "clk_freeze.tcl", HERE / "pad_keepout.tcl"):
        shutil.copy2(f, out / f.name)
    (out / "rip_nets.txt").write_text("\n".join(RIP) + "\n")
    (out / "scan.py").write_text(SCAN)
    (out / "census.tcl").write_text(STAGES["census"])
    env = dict(ER_DB="/db/5_2_route.odb", ER_OUT="/w", ER_MODE="nets", ER_THREADS="4", ER_RIPNETS="/w/rip_nets.txt", ER_MIN_LAYER="M8",
               ER_MAX_LAYER="M9", **extra)
    log = _openroad(out, src["kit"], "eco_reroute.tcl", env, mounts=[(src["run"], "/db:ro")])
    rec = json.loads(re.search(r"^OT_FIX_SCAN (.*)$", _openroad(out, src["kit"], "scan.py", dict(OT_FIX_SCAN_DB="/w/edited.odb"), python=True),
                               re.M).group(1))
    c = json.loads(re.search(r"^OT_FIX_CENSUS (.*)$", _openroad(out, src["kit"], "census.tcl", dict(OT_FIX_DB="edited")), re.M).group(1))
    res = dict(name=name, log=log, scan=rec, census=c, laid=_grab(r"OT_PAD_KEEPOUT pads=(\d+) pg=(\d+) tap=(\d+) obstructions=(\d+)", log,
                                                                   ("pads", "pg", "tap", "obstructions")),
               removed=_grab(r"OT_PAD_KEEPOUT_REMOVE removed=(\d+) pad_matched=(\d+) kept=(\d+)", log[log.rfind("OT_PAD_KEEPOUT_REMOVE"):] if "OT_PAD_KEEPOUT_REMOVE" in log else "",
                             ("removed", "pad_matched", "kept")),   # the LAST removal (ot_pad_keepout starts with one of its own)
               drv=int(re.search(r"ER RESULT drvs (\d+)", log).group(1)))
    print("OT_FIX_ECO %s %s" % (name, json.dumps(dict(laid=res["laid"], removed=res["removed"], drv=res["drv"],
                                                       obstructions=len(c["obstructions"]), marked=sum(o.endswith(" 1") for o in c["obstructions"]),
                                                       hits={k: rec[k] for k in ("pg_hits", "tap_hits", "by_layer")}), sort_keys=True)))
    return res


GUIDED = {        # review-168 N3 / N4b: post_route_drv/capskew_eco_route.tcl (eco_drt_guard.tcl ot_eco_detailed_route) on a GRT-stage db with guides
    # name: (routed arm whose 5_1_grt.odb is the guided input, pad_keepout.tcl reachable, extra env)
    "n3_refuse": ("keepout", False, {}),                  # hei_grt.odb resume: tagged keepouts + property, no pad_keepout.tcl -> REFUSED
    "n3_optout": ("keepout", False, {"OT_PAD_ECO": "0"}),  # the same, opted out: the tagged leftovers removed by property, none written
    "n4b_guided_on": ("control", True, {"OT_PAD_ECO": "1"}),  # guides made WITHOUT the keepout, DRT WITH it (capskew / serdes / fwd form)
    "n4b_guided_off": ("control", True, {}),              # the same guided db, no keepout (block without the property): control
    # review-177 M1: a #168-era pad_keepout.tcl (begin / end, no tagged drop, no ::ot_pad_keepout_version) is treated like a missing one
    "m1_old_default": ("keepout", "pr168", {}),           # -> REFUSED, no output db
    "m1_old_optout": ("keepout", "pr168", {"OT_PAD_ECO": "0"}),   # -> the tagged keepouts dropped by property, 0 written
    # review-177 M3 / M2: the CURRENT file, OT_PAD_ECO=0, a db that holds tagged keepouts: routed WITH the stale keepouts, stripped by
    # ot_pad_eco_end before the write (the drop K12 removes)
    "m3_file_optout": ("keepout", True, {"OT_PAD_ECO": "0"}),
}
ECO_N3 = {"eco_n3_refuse": ("keepout", {}), "eco_n3_optout": ("keepout", {"OT_PAD_ECO": "0"})}   # eco_reroute.tcl, no pad_keepout.tcl


def run_guided(root, src, name, pad, extra):
    """the REAL capskew_eco_route.tcl + eco_drt_guard.tcl, staged as capskew_eco_run.py runs them (post_route_drv read-only at /ro,
    tools/die_plan at /padko with OT_PAD_KEEPOUT_TCL when PAD), on a copy of a 5_1_grt.odb (its guides); an empty /work"""
    out, ro, work = root / name, root / (name + "_ro"), root / (name + "_work")
    for d in (out, ro, work):
        d.mkdir(parents=True)
    for f in ("capskew_eco_route.tcl", "eco_drt_guard.tcl"):
        shutil.copy2(HERE / "post_route_drv" / f, ro / f)
    shutil.copy2(src["run"] / "5_1_grt.odb", out / "in.odb")
    (out / "scan.py").write_text(SCAN)
    (out / "census.tcl").write_text(STAGES["census"])
    env = dict(X_IN="/w/in.odb", X_OUT="/w/out.odb", X_DIR="/w", X_THREADS="4", **extra)
    mounts = [(ro, "/ro:ro")]
    if pad == "pr168":                       # the file as #168 shipped it (fixtures/pad_keepout/pad_keepout_pr168.tcl)
        mounts.append((HERE / "fixtures" / "pad_keepout", "/padko:ro"))
        env["OT_PAD_KEEPOUT_TCL"] = "/padko/pad_keepout_pr168.tcl"
    elif pad:
        mounts.append((HERE, "/padko:ro"))
        env["OT_PAD_KEEPOUT_TCL"] = "/padko/pad_keepout.tcl"
    r = _openroad(out, work, "/ro/capskew_eco_route.tcl", env, mounts=mounts, check=False)
    log = r.stdout + r.stderr
    res = dict(name=name, rc=r.returncode, log=log, written=(out / "out.odb").is_file(), scan=None, census=None, drv=None)
    if res["written"]:
        res["scan"] = json.loads(re.search(r"^OT_FIX_SCAN (.*)$", _openroad(out, work, "scan.py", dict(OT_FIX_SCAN_DB="/w/out.odb"), python=True),
                                           re.M).group(1))
        res["census"] = json.loads(re.search(r"^OT_FIX_CENSUS (.*)$", _openroad(out, work, "census.tcl", dict(OT_FIX_DB="out")), re.M).group(1))
    v = re.findall(r"Number of violations = (\d+)", log)
    res["drv"] = int(v[-1]) if v else None
    print("OT_FIX_GUIDED %s %s" % (name, json.dumps(dict(
        rc=r.returncode, written=res["written"], refused="OT_PAD_ECO REFUSED" in log, drv=res["drv"],
        laid=_grab(r"OT_PAD_KEEPOUT pads=(\d+) pg=(\d+) tap=(\d+) obstructions=(\d+)", log, ("pads", "pg", "tap", "obstructions")),
        obstructions=len(res["census"]["obstructions"]) if res["census"] else None,
        marked=sum(o.endswith(" 1") for o in res["census"]["obstructions"]) if res["census"] else None,
        hits={k: res["scan"][k] for k in ("pg_hits", "tap_hits", "by_layer", "wired")} if res["scan"] else None), sort_keys=True)))
    return res


def run_eco_n3(root, src, name, extra):
    """eco_reroute.tcl as eco_reroute.py stages it, BUT without pad_keepout.tcl (no copy, empty /work) on a db holding tagged keepouts"""
    out, work = root / name, root / (name + "_work")
    out.mkdir(parents=True)
    work.mkdir()
    for f in (HERE.parent / "physloop" / "actions" / "eco_reroute.tcl", HERE / "clk_freeze.tcl"):
        shutil.copy2(f, out / f.name)
    (out / "rip_nets.txt").write_text("\n".join(RIP) + "\n")
    (out / "census.tcl").write_text(STAGES["census"])
    env = dict(ER_DB="/db/5_1_grt.odb", ER_OUT="/w", ER_MODE="nets", ER_THREADS="4", ER_RIPNETS="/w/rip_nets.txt", ER_MIN_LAYER="M8",
               ER_MAX_LAYER="M9", **extra)
    r = _openroad(out, work, "eco_reroute.tcl", env, mounts=[(src["run"], "/db:ro")], check=False)
    res = dict(name=name, rc=r.returncode, log=r.stdout + r.stderr, written=(out / "edited.odb").is_file(), census=None)
    if res["written"]:
        res["census"] = json.loads(re.search(r"^OT_FIX_CENSUS (.*)$", _openroad(out, work, "census.tcl", dict(OT_FIX_DB="edited")), re.M).group(1))
    print("OT_FIX_ECO_N3 %s %s" % (name, json.dumps(dict(rc=r.returncode, written=res["written"], refused="OT_PAD_ECO REFUSED" in res["log"],
                                                          marked=sum(o.endswith(" 1") for o in res["census"]["obstructions"]) if res["census"] else None,
                                                          obstructions=len(res["census"]["obstructions"]) if res["census"] else None))))
    return res


def _wanted(names):
    sel = [x for x in os.environ.get("OT_PAD_ROUTE_ARMS", "").split(",") if x]
    return [n for n in names if not sel or n in sel]


@pytest.fixture(scope="module")
def base_dir(tmp_path_factory):
    base = Path(os.environ["OT_PAD_ROUTE_DIR"]) if os.environ.get("OT_PAD_ROUTE_DIR") else tmp_path_factory.mktemp("padroute")
    base.mkdir(parents=True, exist_ok=True)
    return base / str(os.getpid())


@pytest.fixture(scope="module")
def arms(base_dir):
    """OT_PAD_ROUTE_ARMS=a,b,... routes only those arms (a test that needs another one is skipped, never passed)"""
    need = set(_wanted(list(ARMS) + list(ECOS) + list(GUIDED) + list(ECO_N3)))
    need |= {ECOS[e][0] for e in ECOS if e in need} | {GUIDED[g][0] for g in GUIDED if g in need} | {ECO_N3[e][0] for e in ECO_N3 if e in need}
    return {n: run_arm(Path("%s_%s" % (base_dir, n)), n) for n in ARMS if n in need}


@pytest.fixture(scope="module")
def ecos(arms, base_dir):
    return {e: run_eco(Path("%s_eco" % base_dir), arms[src], e, extra) for e, (src, extra) in ECOS.items() if e in _wanted(list(ECOS))}


@pytest.fixture(scope="module")
def guided(arms, base_dir):
    out = {g: run_guided(Path("%s_guided" % base_dir), arms[src], g, pad, extra) for g, (src, pad, extra) in GUIDED.items()
           if g in _wanted(list(GUIDED))}
    out.update({e: run_eco_n3(Path("%s_econ3" % base_dir), arms[src], e, extra) for e, (src, extra) in ECO_N3.items()
                if e in _wanted(list(ECO_N3))})
    return out


def need(d, *names):
    miss = [n for n in names if n not in d]
    if miss:
        pytest.skip("arms not routed in this run (OT_PAD_ROUTE_ARMS): %s" % ", ".join(miss))
    return [d[n] for n in names]


def _rects(c):
    return sorted(o.rsplit(" ", 1)[0] for o in c["obstructions"])


def _clean(rec):
    return rec["pg_hits"] == 0 and rec["tap_hits"] == 0 and rec["by_layer"] == {"M8": {"pg_hits": 0, "tap_hits": 0},
                                                                                "M9": {"pg_hits": 0, "tap_hits": 0}}


def test_t1_pads_are_free_with_the_keepout_and_hit_without_it(arms):
    ctl = arms["control"]["scan"]
    for a in arms.values():                   # every scan really looked: pads found, upper-layer shapes examined, nets routed clean
        rec = a["scan"]
        assert rec["checked"] is True and rec["pg_pads"] > 0 and rec["tap_pads"] > 0 and rec["shapes_checked"] > 0, a["name"]
        assert rec["wired"] == len(H_ROWS) + len(V_COLS) and a["drv"] == 0, a["name"]
    for L in ("M8", "M9"):                    # the fixture is not vacuous: without the keepout signal metal sits in pads on both layers
        assert ctl["by_layer"][L]["pg_hits"] > 0 and ctl["by_layer"][L]["tap_hits"] > 0, (L, ctl["by_layer"])
    for n in ("keepout", "keepout_noprehook", "m9notap_keepout"):
        assert _clean(arms[n]["scan"]), (n, arms[n]["scan"])


def test_t2_keepout_covers_exactly_the_checkers_pads(arms):
    for n, pre in (("keepout", len(PRE_OBS)), ("keepout_noprehook", len(PRE_OBS))):
        k, rec = arms[n]["keepout"], arms[n]["scan"]
        assert k is not None, "ot_pad_keepout never ran in the grt process"
        assert k["pg"] > 0 and k["tap"] > 0
        assert (k["pg"], k["tap"]) == (rec["pg_pads"], rec["tap_pads"])
        assert k["obstructions"] == 2 * (k["pg"] + k["tap"])          # M8 + M9 over every pad
        grt = arms[n]["census"]["5_1_grt"]                             # and they are in the saved grt db, marked
        assert sum(o.endswith(" 1") for o in grt["obstructions"]) == k["obstructions"]
        assert len(grt["obstructions"]) == pre + k["obstructions"]


@pytest.mark.parametrize("name", ["keepout", "keepout_noprehook"])
def test_t3_the_saved_routed_db_has_only_the_preexisting_obstructions(arms, name):
    a = arms[name]
    c = a["census"]
    pre = c["2_floorplan"]
    assert len(pre["obstructions"]) == len(PRE_OBS)
    assert _rects(pre) == sorted("%s %d %d %d %d" % r for r in PRE_OBS)
    routed = c["5_2_route"]                                        # read back from disk in a fresh process
    assert len(routed["obstructions"]) == len(pre["obstructions"])
    assert _rects(routed) == _rects(pre)                           # the m8_grant strip and the pad-exact M9 obstruction survive
    assert not any(o.endswith(" 1") for o in routed["obstructions"])
    added = a["keepout"]["obstructions"]
    # the drt process is a NEW process: the keepout procs were not loaded until the POST hook sourced pad_keepout.tcl again
    assert "keepout_procs_defined=0" in a["logs"]["drt"]
    drt = a["logs"]["drt"]
    seen = int(re.search(r"OT_FIX_BASE_POST_DRT obstructions=(\d+)", drt).group(1))
    if name == "keepout":
        # generator order: route_prehook outermost -> its snippet takes the keepouts off BEFORE saving the seed; the kit's own hook and the
        # pad_drt_post removal then find none
        assert a["prehook_removed"] == added
        assert seen == len(PRE_OBS) and a["removed"] == {"removed": 0, "pad_matched": 0, "kept": len(PRE_OBS)}
    else:
        # no prehook: the kit's own POST_DETAIL_ROUTE hook runs first with the keepouts in place, then pad_drt_post removes them
        assert a["prehook_removed"] == 0 and seen == len(PRE_OBS) + added
        assert a["removed"] == {"removed": added, "pad_matched": added, "kept": len(PRE_OBS)}
        assert drt.index("OT_FIX_BASE_POST_DRT") < drt.index("OT_PAD_KEEPOUT_REMOVE")


def test_b1_seed_and_final_have_the_same_route_digest(arms):
    """review B1: the stage-1 binding compares the prehook seed with the final db (route_digest covers blockages).  With the keepout the
    seed must carry no keepout either: the REAL route_digest says equal on every arm whose kit the prehook wrapped."""
    for n, a in arms.items():
        if not ARMS[n][1]:
            continue
        seed = a["census"]["5_2_route.prehook"]
        assert not any(o.endswith(" 1") for o in seed["obstructions"]), n
        assert a["digest"] is not None and a["digest"]["equal"] is True, (n, a["digest"] and a["digest"]["difference"])


def test_b2_m9apply_order_duplication_and_tap_gain(arms):
    """review B2: m9apply prepends m9stack (destroy every M8 / M9 obstruction, then PG via-stack pads, + S81B_TAPPADS in today's copy) to
    the LAST PRE_GLOBAL_ROUTE file = pad_grt_pre.tcl; the keepout runs after it, so it survives the destroy-all."""
    hook = arms["m9notap_keepout"]["grt_hook"].splitlines()
    assert hook[0] == "source /work/m9stack.tcl"
    assert hook.index("source /work/m9stack.tcl") < hook.index("ot_pad_keepout") < hook.index("source /work/base_grt.tcl")
    # m9stack alone (with tap pads) already keeps every pad free: that is why the M9-recipe leaves count 0 pg hits
    assert _clean(arms["m9full_control"]["scan"])
    # an m9 kit without S81B_TAPPADS (t45): PG clean, taps hit on both layers ...
    nt = arms["m9notap_control"]["scan"]
    assert nt["pg_hits"] == 0 and all(nt["by_layer"][L]["tap_hits"] > 0 for L in ("M8", "M9")), nt
    # ... and the keepout closes them
    k = arms["m9notap_keepout"]
    assert _clean(k["scan"])
    m9n = arms["m9notap_control"]["census"]["5_1_grt"]["obstructions"]
    assert len(m9n) == 2 * k["keepout"]["pg"]          # m9stack: one M8 + one M9 obstruction per PG pad, the fixture's 2 destroyed
    grt = k["census"]["5_1_grt"]["obstructions"]
    assert len(grt) == len(m9n) + k["keepout"]["obstructions"]      # DUPLICATION: the keepout lays the PG pads a second time
    assert sum(o.endswith(" 1") for o in grt) == k["keepout"]["obstructions"]
    assert _rects(k["census"]["5_2_route"]) == sorted(o.rsplit(" ", 1)[0] for o in m9n)   # final = m9stack's own set, no keepout left


def test_f3_ot_pad_keepout_twice_lays_each_pad_once(arms):
    """F3: ot_pad_keepout's own first line (ot_pad_keepout_remove) makes it idempotent in a REAL session: called twice before GRT (the
    pad wrapper, then the kit's own GRT hook again) the block holds 46 tagged obstructions, not 92, and the route is the same route."""
    one, two = need(arms, "keepout", "keepout_twice")
    k = two["keepout"]
    assert two["twice"] == {"marked": k["obstructions"], "total": k["obstructions"] + len(PRE_OBS)}, two["twice"]
    assert two["census_counts"]["5_1_grt"] == one["census_counts"]["5_1_grt"]
    assert _clean(two["scan"]) and two["drv"] == one["drv"] == 0
    assert two["census_counts"]["5_2_route"] == one["census_counts"]["5_2_route"]
    # the routed geometry is the same as the single-call arm's (REAL route_digest across the two arms' final databases)
    a, b = one["run"], two["run"]
    _openroad(b, two["kit"], "/t/route_digest.py", dict(OT_RD_SEED="/one/5_2_route.odb", OT_RD_FINAL="/w/5_2_route.odb",
                                                         OT_RD_OUT="/w/digest_vs_once.json", OT_RD_TMP="/w/rdtmp2"),
              python=True, mounts=[(a, "/one:ro")])
    d = json.loads((b / "digest_vs_once.json").read_text())
    assert d["equal"] is True, d["difference"]


def test_f4_m9apply_before_the_keepout_is_handled(arms):
    """F4: the REVERSE order (m9apply already ran when install_pad_keepout chains the kit): the base chain starts with m9stack's
    destroy-all, so the wrapper lays the keepout again AFTER it.  Real route: pads free, taps included (m9stack without tap pads)."""
    (a,) = need(arms, "m9first_keepout")
    hook = a["grt_hook"].splitlines()
    base = next(x for x in hook if x.startswith("source /work/") and "pad_keepout" not in x)
    assert hook.index("ot_pad_keepout") < hook.index(base) < len(hook) - 1 - hook[::-1].index("ot_pad_keepout")
    assert _hook_text_sources(a["kit"], base.split()[1], "m9stack.tcl")
    assert _clean(a["scan"]), a["scan"]
    assert a["logs"]["grt"].count("OT_PAD_KEEPOUT pads=") == 2
    grt = a["census"]["5_1_grt"]["obstructions"]
    assert sum(o.endswith(" 1") for o in grt) == a["keepout"]["obstructions"]
    assert not any(o.endswith(" 1") for o in a["census"]["5_2_route"]["obstructions"])


def _hook_text_sources(kit, path, name):
    return G._hook_sources(kit, path, name)


def test_f5_eco_reroute_lays_the_keepout_again(ecos):
    """F5: a REAL ECO re-route (physloop eco_reroute.tcl, every signal net ripped) of a routed db: with the keepout block property it
    lays the pad keepout again (pads free) and removes it before edited.odb; opted out it crosses the pads; a block routed without the
    keepout sees nothing at all (no line, no obstruction)."""
    on, off, ctl = need(ecos, "eco_on", "eco_off", "eco_ctl")
    for e in (on, off, ctl):
        assert e["scan"]["checked"] is True and e["scan"]["wired"] == len(RIP) and e["drv"] == 0, e["name"]
    assert "OT_PAD_ECO eco_reroute: pad keepout laid again" in on["log"]
    assert on["laid"]["pg"] == on["scan"]["pg_pads"] and on["laid"]["tap"] == on["scan"]["tap_pads"]
    assert _clean(on["scan"]), on["scan"]
    assert on["removed"] == {"removed": on["laid"]["obstructions"], "pad_matched": on["laid"]["obstructions"], "kept": len(PRE_OBS)}
    assert len(on["census"]["obstructions"]) == len(PRE_OBS) and not any(o.endswith(" 1") for o in on["census"]["obstructions"])
    # opted out: the same db re-routed straight through the pads (the fixture is not vacuous for the ECO either)
    assert "OT_PAD_ECO" not in off["log"] and off["laid"] is None
    assert off["scan"]["pg_hits"] > 0 and off["scan"]["tap_hits"] > 0
    # no keepout at route time -> the ECO path is a no-op: no line, no keepout, the db's own obstructions only
    assert "OT_PAD_ECO" not in ctl["log"] and ctl["laid"] is None and ctl["removed"] is None
    assert len(ctl["census"]["obstructions"]) == len(PRE_OBS) and ctl["scan"]["pg_hits"] > 0


@pytest.mark.parametrize("refuse,optout", [("n3_refuse", "n3_optout"), ("eco_n3_refuse", "eco_n3_optout")])
def test_n3_no_pad_keepout_tcl_fails_closed_or_drops_the_tagged_keepouts(guided, refuse, optout):
    """review-168 N3: a session that cannot reach pad_keepout.tcl, on a db that holds tagged keepouts (the hei_grt.odb resume form; the
    keepout arm's 5_1_grt.odb: 46 tagged + OT_PAD_KEEPOUT_ROUTE), REFUSES before routing or writing; with OT_PAD_ECO=0 it routes and the
    tagged keepouts are removed by property, so the written db holds none.  Real eco_drt_guard (capskew_eco_route.tcl) and eco_reroute.tcl."""
    a, b = need(guided, refuse, optout)
    assert a["rc"] != 0 and "OT_PAD_ECO REFUSED" in a["log"] and "46 tagged obstructions" in a["log"], a["log"][-2000:]
    assert not a["written"], refuse
    assert b["rc"] == 0 and b["written"], b["log"][-2000:]
    assert "46 tagged pad keepouts removed (no pad_keepout.tcl)" in b["log"]
    assert not any(o.endswith(" 1") for o in b["census"]["obstructions"]) and len(b["census"]["obstructions"]) == len(PRE_OBS)


def test_n4b_guides_made_without_the_keepout_then_drt_with_it(guided):
    """review-168 N4b: capskew / serdes_arm / fwd_reconnect form: the guides of the input db were made WITHOUT the keepout (control arm's
    5_1_grt.odb, guides straight across the pads), then eco_drt_guard's detailed_route runs WITH it (OT_PAD_ECO=1).  Measured: whether
    DRT honours the obstructions against the guides (pad hits), its violations, and that every net is still routed."""
    on, off = need(guided, "n4b_guided_on", "n4b_guided_off")
    for g in (on, off):
        assert g["rc"] == 0 and g["written"] and g["scan"]["wired"] == len(RIP), g["log"][-2000:]
    assert off["scan"]["pg_hits"] > 0 and off["scan"]["tap_hits"] > 0          # the guides do cross the pads
    assert "OT_PAD_ECO eco_drt: pad keepout laid again" in on["log"]
    assert _clean(on["scan"]), on["scan"]                                       # DRT kept off the pads despite the guides
    assert not any(o.endswith(" 1") for o in on["census"]["obstructions"])


def test_m1_an_older_pad_keepout_tcl_counts_as_missing(guided):
    """review-177 M1: with the #168-era pad_keepout.tcl the only one reachable (OT_PAD_KEEPOUT_TCL; /work empty), a db holding 46 tagged
    keepouts is REFUSED by default and, under OT_PAD_ECO=0, written with 0 tagged.  Before the version gate the old file's
    ot_pad_eco_end ran (no drop) and 46 tagged were written (review measurement)."""
    a, b = need(guided, "m1_old_default", "m1_old_optout")
    assert a["rc"] != 0 and "OT_PAD_ECO REFUSED" in a["log"] and not a["written"], a["log"][-2000:]
    assert b["rc"] == 0 and b["written"] and "46 tagged pad keepouts removed (no pad_keepout.tcl)" in b["log"], b["log"][-2000:]
    assert not any(o.endswith(" 1") for o in b["census"]["obstructions"]) and len(b["census"]["obstructions"]) == len(PRE_OBS)


def test_m3_current_file_optout_strips_the_stale_keepouts_before_the_write(guided):
    """review-177 M3 (K12) and M2: the current pad_keepout.tcl with OT_PAD_ECO=0 on a db that holds 46 tagged keepouts: begin lays
    nothing, the route runs WITH the stale keepouts (pads free: M2's file-present meaning), and ot_pad_eco_end drops them by property
    before the write: 0 tagged in the output."""
    (g,) = need(guided, "m3_file_optout")
    assert g["rc"] == 0 and g["written"], g["log"][-2000:]
    assert "46 tagged pad keepouts left in the input db removed" in g["log"]
    assert not any(o.endswith(" 1") for o in g["census"]["obstructions"]) and len(g["census"]["obstructions"]) == len(PRE_OBS)
    assert _clean(g["scan"]), g["scan"]
