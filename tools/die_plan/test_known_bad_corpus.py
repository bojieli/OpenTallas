"""Known-bad database corpus (REVIEW-R22 1.4): one real OpenDB per defect, run through the real container path of each short check.
Every defect must FAIL, the clean database must pass, a half-routed one must be NOT RUN.  At the release gate (OT_RELEASE_GATE=1)
a missing container is a FAILURE, not a skip.  Other checks add their cases here.
    python3 -m pytest -q tools/die_plan/test_known_bad_corpus.py"""
import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
IMAGE = os.environ.get("ORFS_IMAGE", "openroad/orfs:latest")
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
DEFECTS = ("pin_pin", "wire_on_block_pin", "wire_on_macro_pin", "wire_on_cell_pin", "wire_wire", "rect_short", "strap_on_macro_pin")


def have_docker():
    return bool(shutil.which("docker")) and subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True).returncode == 0


def run(work, *args, **env):
    e = [x for k, v in env.items() for x in ("-e", "%s=%s" % (k, v))]
    return subprocess.run(["docker", "run", "--rm", "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/w" % work] + e +
                          [IMAGE, OPENROAD, "-no_init", "-python", "-exit"] + list(args), capture_output=True, text=True, timeout=900)


@pytest.fixture(scope="module")
def corpus(tmp_path_factory):
    if not have_docker():
        if os.environ.get("OT_RELEASE_GATE") == "1":
            pytest.fail("release gate: no docker / ORFS image: the corpus did NOT RUN")
        pytest.skip("needs docker and the ORFS image")
    w = tmp_path_factory.mktemp("kb")
    for f, src in (("gen.py", HERE / "known_bad_gen.py"), ("odb_short_scan.py", HERE / "odb_short_scan.py"),
                   ("short_scan.py", HERE.parent / "physloop" / "actions" / "short_scan.py")):
        shutil.copyfile(src, w / f)
    p = run(w, "/w/gen.py")
    assert "CORPUS built" in p.stdout, p.stdout[-3000:] + p.stderr[-2000:]
    return w


def record_scan(w, case):
    p = run(w, "/w/odb_short_scan.py", OT_SHORT_SCAN_ARGS="/w/%s.odb --out /w/%s.json --min-wired-frac 0.5 --fail-exit" % (case, case))
    rep = json.loads((w / (case + ".json")).read_text()) if (w / (case + ".json")).exists() else None
    return p, rep


@pytest.mark.parametrize("case", DEFECTS)
def test_record_scan_fails_each_defect(corpus, case):
    p, rep = record_scan(corpus, case)
    assert p.returncode != 0 and rep and rep["shorts"] >= 1, (case, p.stdout[-2000:])
    assert "ODB_SHORT_SCAN LOADED" in p.stdout
    if case == "strap_on_macro_pin":
        assert any({s["a"], s["b"]} == {"VDD", "VSS"} and s["layer"] == "M4"
                   and (s["w_nm"], s["h_nm"]) == (600, 100) for s in rep["sites"]), rep


def test_record_scan_passes_the_clean_database_and_says_what_it_loaded(corpus):
    p, rep = record_scan(corpus, "clean")
    assert p.returncode == 0 and rep["shorts"] == 0, p.stdout[-2000:]
    s = rep["stats"]
    assert s["block_pin_shapes"] and s["macro_pin_shapes"] and s["cell_pin_shapes"] and s["wired"] == 4


@pytest.mark.parametrize("case", ("rect_landing", "rect_clear"))
def test_patch_reaches_own_pin_or_stops_short_of_foreign_wire(corpus, case):
    p, rep = record_scan(corpus, case)
    assert p.returncode == 0 and rep["shorts"] == 0, (case, p.stdout[-2000:])
    assert rep["macro_overlaps"] == 0 and rep["macro_pin_cover"] >= 1


def test_wire_over_a_macro_obstruction_is_reported_and_own_pin_access_is_not(corpus):
    p, rep = record_scan(corpus, "wire_over_macro_obs")
    assert p.returncode == 1 and rep["shorts"] == 0 and rep["macro_overlaps"] >= 1, p.stdout[-2000:]
    _p, clean = record_scan(corpus, "clean")              # its wire ends on its own pin under the same blanket obstruction
    assert clean["macro_overlaps"] == 0 and clean["macro_pin_cover"] >= 1 and clean["stats"]["macro_obs_shapes"] == 1


def test_a_connection_that_ends_on_a_block_which_is_not_pin_metal_is_open(corpus):
    p, rep = record_scan(corpus, "open_on_blanket_pin")
    assert p.returncode == 1 and rep["stats"]["macro_pin_landing"]["open_on_suspect"] == 1, p.stdout[-2000:]
    _p, clean = record_scan(corpus, "clean")
    assert clean["stats"]["macro_pin_landing"] == dict(rule=2, checked=1, open_on_suspect=0, first=[], macro_masters=1, suspect_masters=1,
                                                       macro_connections=2)


def test_the_landing_check_holds_on_a_mirrored_macro(corpus):
    _p, ok = record_scan(corpus, "mirrored_clean")
    assert ok["shorts"] == 0 and ok["stats"]["macro_pin_landing"]["checked"] == 1 and ok["stats"]["macro_pin_landing"]["open_on_suspect"] == 0
    p, bad = record_scan(corpus, "mirrored_open_on_blanket_pin")
    assert p.returncode == 1 and bad["stats"]["macro_pin_landing"]["open_on_suspect"] == 1, p.stdout[-2000:]


def test_two_exchanged_macro_pin_nets_fail(corpus):
    p, rep = record_scan(corpus, "net_swap")
    assert p.returncode == 1 and rep["shorts"] >= 1, p.stdout[-2000:]


def test_signal_metal_inside_a_die_pad_fails_whatever_the_kit_script_says(corpus):
    for case, want in (("wire_in_die_pad", True), ("clean", False)):
        p = run(corpus, "/w/odb_short_scan.py", OT_SHORT_SCAN_ARGS="/w/%s.odb --out /w/%s.pads.json --die-pads --fail-exit" % (case, case))
        dp = json.loads((corpus / (case + ".pads.json")).read_text())["stats"]["die_pads"]
        assert dp["tap_pads"] and dp["pg_pads"] and bool(dp["tap_hits"]) is want, (case, dp, p.stdout[-1500:])
        assert dp["shapes_checked"] == 1 and dp["own_net_excluded"] == 0 and dp["pg_hits"] == 0, dp
        assert (p.returncode == 1) is want, p.stdout[-1500:]


def test_no_upper_metal_cannot_pass_the_die_pad_scan(corpus):
    # The mirrored control is clean for short checks but has no M8+ wire.
    p = run(corpus, "/w/odb_short_scan.py",
            OT_SHORT_SCAN_ARGS="/w/mirrored_clean.odb --out /w/empty.pads.json --die-pads --fail-exit")
    dp = json.loads((corpus / "empty.pads.json").read_text())["stats"]["die_pads"]
    assert dp["tap_pads"] and dp["pg_pads"] and dp["shapes_checked"] == 0, dp
    assert p.returncode == 1, p.stdout[-1500:]


def test_the_tap_nets_own_metal_is_excluded_and_counted(corpus):
    p = run(corpus, "/w/odb_short_scan.py", OT_SHORT_SCAN_ARGS="/w/own_wire_in_die_pad.odb --out /w/own.json --die-pads")
    dp = json.loads((corpus / "own.json").read_text())["stats"]["die_pads"]
    assert dp["tap_hits"] == 0 and dp["own_net_excluded"] >= 1 and dp["shapes_checked"] >= 1, (dp, p.stdout[-1500:])


def test_half_routed_is_not_a_pass(corpus):
    p, _rep = record_scan(corpus, "half_routed")
    assert p.returncode == 3 and "UNROUTED" in p.stdout, p.stdout[-2000:]


@pytest.mark.parametrize("case", DEFECTS + ("clean",))
def test_physloop_scan_agrees(corpus, case):
    p = run(corpus, "/w/short_scan.py", SS_DB="/w/%s.odb" % case, SS_OUT="/w/%s.ss.json" % case)
    rep = json.loads((corpus / (case + ".ss.json")).read_text())
    assert (p.returncode == 1 and rep["shorts"] >= 1) if case in DEFECTS else (p.returncode == 0 and rep["shorts"] == 0), (case, p.stdout[-1500:])


def test_wire_readers_include_exact_patch_on_its_own_layer(corpus):
    # These tools run as separate copied scripts in the flow. Exercise each reader on the same ODB.
    for name in ("clk_geom_cover", "die_real_block_check", "infra_replay", "clock_pin_publish",
                 "kvpc_exact_m45_gate", "pg_sliver_repair"):
        shutil.copyfile(HERE / (name + ".py"), corpus / (name + ".py"))
    shutil.copyfile(HERE.parent / "physloop" / "actions" / "verify_pins.py", corpus / "verify_pins.py")
    (corpus / "taper.def").write_text("""VERSION 5.8 ;
DIVIDERCHAR "/" ;
BUSBITCHARS "[]" ;
DESIGN patch_probe ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 1000000 1000000 ) ;
COMPONENTS 0 ;
END COMPONENTS
PINS 0 ;
END PINS
NETS 5 ;
- N1 + ROUTED M2 ( 452493 816255 ) RECT ( -23 -9 0 9 ) ;
- M4stub + ROUTED M4 TAPER ( 529512 36168 ) RECT ( 0 -12 49 12 ) ;
- M4peer + ROUTED M4 ( 529597 36168 ) ( 529893 * ) ;
- hi_q329 + ROUTED M8 ( 365180 727320 ) ( 365240 * )
    NEW M8 ( 365240 727320 ) RECT ( 0 -20 144 20 ) ;
- N10 + ROUTED M8 ( 365320 727320 ) ( 369056 * ) ;
END NETS
END DESIGN
""")
    (corpus / "patch.py").write_text("""
import sys
sys.path.insert(0, '/w')
import odb, clk_geom_cover, die_real_block_check as block, infra_replay
import clock_pin_publish, kvpc_exact_m45_gate, pg_sliver_repair

path = '/w/rect_short.odb'
db = odb.dbDatabase.create()
odb.read_db(db, path)
d = db.getChip().getBlock().findNet('d')
patch = (3003, 4991, 3026, 5009)
assert list(block.wire_shapes(odb, d, block.Vias())).count((2, patch)) == 1
assert [(ly.getName(), box) for ly, box, kind in infra_replay.route_shapes(d) if kind == 'patch'] == [('M2', patch)]
assert clk_geom_cover.shapes(path, ['d'])['d']['M2'].count(patch) == 1
nodes, _, records, segments = clock_pin_publish.wire_geometry(d)
assert nodes.count(('M2', patch)) == 1 and len(segments) == 1
assert ('patch', 'M2', *patch) in records
assert ('d', patch, 'wire|d') in pg_sliver_repair.collect(db, 'M2')[1]
kvpc_exact_m45_gate.dump('/w/rect_landing.odb', '/w/patch.tsv')
rows, _ = kvpc_exact_m45_gate.read_shapes('/w/patch.tsv')
assert rows.count(('WIRE', 'a', 'M4', (19970, 20988, 20046, 21012))) == 1
import verify_pins
landing = odb.dbDatabase.create()
odb.read_db(landing, '/w/rect_landing.odb')
blk = landing.getChip().getBlock()
net = blk.findNet('a')
shapes, length = verify_pins.net_shapes(odb, net, blk.findInst('m0').findITerm('A'))
assert (19970, 20988, 20046, 21012) in shapes
assert length == verify_pins.net_shapes(odb, net)[1]
import odb_short_scan
_, _, stats, _ = odb_short_scan.load_odb('/w/rect_only.odb', die_top='kb_rect_only')
assert 'b' in stats['die_routes']['SIGNAL']['missing']
assert stats['wire_layers']['M2'] == 3
# QC336 scale. An NDR taper patch extends the stub to within 24 DBU of the next wire.
techdb = odb.dbDatabase.create()
odb.read_lef(techdb, "/OpenROAD-flow-scripts/flow/platforms/asap7/lef/asap7_tech_1x_201209.lef")
odb.read_def(techdb.getTech(), '/w/taper.def')
shapes = {n.getName(): list(block.wire_shapes(odb, n, block.Vias()))
          for n in techdb.getChip().getBlock().getNets()}
assert shapes['N1'] == [(2, (452470, 816246, 452493, 816264))]
assert shapes['M4stub'] == [(4, (529512, 36156, 529561, 36180))]
assert shapes['M4peer'][0][1][0] - shapes['M4stub'][0][1][2] == 24
# QC326 Lfix reported zero router violations. Only the patch overlaps N10.
odb.write_db(techdb, '/w/patch.odb')
metal, dbu, _, _ = odb_short_scan.load_odb('/w/patch.odb')
report = odb_short_scan.scan(metal, dbu)
assert report['shorts'] == 1, report
site = report['sites'][0]
assert {site['a'], site['b']} == {'hi_q329', 'N10'}
assert (site['layer'], site['w_nm'], site['h_nm']) == ('M8', 84, 40), site
print('RECT readers checked')
""")
    p = run(corpus, "/w/patch.py")
    assert p.returncode == 0 and "RECT readers checked" in p.stdout, (p.stdout[-1500:], p.stderr[-1500:])


def test_hold_eco_rejects_patch_only_m2_overlap(corpus):
    source = (HERE / "post_route_drv" / "hold_eco_internal_insert.tcl").read_text()
    # Load the real indexing procedures without starting insertion.
    procs, sep, main = source.rpartition("\not_hei_run")
    assert sep and not main.strip()
    (corpus / "index.tcl").write_text(procs + """
read_db /w/rect_short.odb
set bins [ot_hei_index_m2 [ord::get_db_block] 1000]
# b ends at 3009 and d's ordinary wire starts at 3017. Only d's RECT covers 3010..3015.
if {![ot_hei_m2_blocked $bins 1000 {} b 3010 4999 3015 5001]} {error "missing patch"}
if {[ot_hei_m2_blocked $bins 1000 {} d 3010 4999 3015 5001]} {error "wrong patch owner"}
puts "RECT index checked"
""")
    p = subprocess.run(["docker", "run", "--rm", "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/w" % corpus,
                        IMAGE, OPENROAD, "-no_init", "-exit", "/w/index.tcl"], capture_output=True, text=True, timeout=900)
    assert p.returncode == 0 and "RECT index checked" in p.stdout, (p.stdout[-1500:], p.stderr[-1500:])
