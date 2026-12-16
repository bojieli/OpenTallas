import os
import shutil
import subprocess

import pytest

import die_bays as B


def test_patch_chains_after_the_kits_own_hooks(tmp_path):
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\nexport POST_PDN_TCL = /work/mine.tcl\n")
    assert B.patch(tmp_path)
    cfg = (tmp_path / "config.mk").read_text()
    assert cfg.count("export POST_PDN_TCL") == 1 and "post_pdn_bays_chain.tcl" in cfg and "POST_DETAIL_ROUTE_TCL" in cfg
    chain = (tmp_path / "post_pdn_bays_chain.tcl").read_text()
    assert chain.index("/work/mine.tcl") < chain.index("/work/die_bays.tcl")
    assert not B.patch(tmp_path)


@pytest.mark.parametrize("expected", [False, True])
def test_type_kit_stages_explicitly_requested_die_bay_hooks(tmp_path, monkeypatch, expected):
    import json
    from pathlib import Path

    import gen_phys
    import schema

    monkeypatch.setenv("OT_GEN_DIE_BAYS", "1" if expected else "0")
    plan = Path(__file__).parent / "examples" / "tiny_plan.json"
    kit = gen_phys.write_type_kit(schema.Plan(json.loads(plan.read_text())), "mid", str(tmp_path), [])
    cfg = (kit / "config.mk").read_text()
    for var, source, chain in B.HOOKS:
        assert (kit / chain).is_file() is expected
        assert (kit / source).is_file() is expected
        assert (f"export {var} = /work/{chain}" in cfg) is expected
        if expected:
            assert (kit / chain).read_text().splitlines()[-1] == f"source /work/{source}"


def test_a_bay_with_metal_is_reported():
    bays = [(0, 0, 6480, 810), (69120, 0, 75600, 810)]
    shapes = [("wire", "M3", (100, 100, 200, 5000)), ("pg", "M7", (6480, 0, 6768, 810))]
    assert B.offending(bays, shapes) == {0: ("wire", "M3")}


MOCK = r"""
namespace eval ord {}
proc ord::get_db_block {} { return blk }
proc ord::get_db_tech {} { return tech }
proc blk {m args} {
  switch $m { getDbUnitsPerMicron { return 1000 } getCoreArea { return core } getDieArea { return core } getRows { return $::mock_rows }
              getInsts { return $::mock_insts } getNets { return {} } getObstructions { return {} } }
}
proc core {m} { return [dict get {xMin 0 yMin 0 xMax 216000 yMax 216000} $m] }
proc tech {m name} { return $name }
namespace eval odb {}
proc odb::dbBlockage_create {args} { incr ::blockages }
proc odb::dbObstruction_create {args} { incr ::obstructions }
set ::mock_rows {}
for {set k 0} {$k < 800} {incr k} {
  set y [expr {$k * 270}]
  proc row$k {m} "return box$k"
  proc box$k {m} "return $y"
  lappend ::mock_rows row$k
}
if {![info exists ::mock_insts]} { set ::mock_insts {} }
set ::blockages 0
set ::obstructions 0
# the flow: ORFS util.tcl sources a stage hook from inside two procs
proc log_cmd {cmd args} { uplevel 1 [list $cmd {*}$args] }
proc source_env_var_if_exists {v} { if {[info exists ::env($v)]} { log_cmd source $::env($v) } }
source_env_var_if_exists POST_PDN_TCL
puts "MOCK bays=$::blockages obstructions=$::obstructions"
source_env_var_if_exists POST_DETAIL_ROUTE_TCL
"""


LANDING = """puts "OT_CLAND face-window x"
set cland_groups {
  {u_cland_monitor_1 {0.00000 30.00000 216.00000 40.00000} ring:monitor_1+ff}
  {u_cland_monitor_2 {10.00000 90.00000 200.00000 112.00000} ring:monitor_2+ff}
}
set cland_optional_groups {
  {u_cland_reset_a {80.00000 100.00000 120.00000 110.00000} raw-copy-optional}
}
set cland_status {
  {cland_dn_trained_0 90.00000 172.00000}
}
"""


def overlaps(r, s):
    return r[0] < s[2] and s[0] < r[2] and r[1] < s[3] and s[1] < r[3]


@pytest.mark.parametrize("landing", [False, True])
def test_bays_stay_clear_of_the_clock_landing_bands(tmp_path, landing):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(tmp_path)
    if landing:
        (tmp_path / "landing_placement.tcl").write_text(LANDING)
    (tmp_path / "mock.tcl").write_text(MOCK.replace("source_env_var_if_exists POST_DETAIL_ROUTE_TCL\n", ""))
    chain = tmp_path / "post_pdn_bays_chain.tcl"
    chain.write_text(chain.read_text().replace("/work/", f"{tmp_path}/"))
    env = dict(os.environ, RESULTS_DIR=str(tmp_path), MAX_ROUTING_LAYER="M9", POST_PDN_TCL=str(chain))
    env.pop("DIE_BAYS_EXTRA", None)
    r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    bays = B.read_tsv(tmp_path / "die_bays.tsv")
    keep = [(0, 30000, 216000, 40000), (10000, 90000, 200000, 112000), (87840, 169840, 92160, 174160)]
    hit = [b for b in bays if any(overlaps(b, k) for k in keep)]
    assert len(bays) >= 6
    assert (not hit) if landing else hit, hit          # without the kit's bands the lattice does fall inside them
    assert ("landing_rects=4" if landing else "landing_rects=0") in r.stdout


def test_a_relay_rect_on_a_landing_band_is_skipped_and_listed(tmp_path):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(tmp_path)
    (tmp_path / "landing_placement.tcl").write_text(LANDING)
    (tmp_path / "relay.tsv").write_text("x0\ty0\tx1\ty1\n50\t35\t60\t36\n50\t60\t60\t61\n")
    (tmp_path / "mock.tcl").write_text(MOCK.replace("source_env_var_if_exists POST_DETAIL_ROUTE_TCL\n", ""))
    chain = tmp_path / "post_pdn_bays_chain.tcl"
    chain.write_text(chain.read_text().replace("/work/", f"{tmp_path}/"))
    env = dict(os.environ, RESULTS_DIR=str(tmp_path), MAX_ROUTING_LAYER="M9", POST_PDN_TCL=str(chain),
               DIE_BAYS_EXTRA=str(tmp_path / "relay.tsv"))
    r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    assert "relay_rects=1 relay_rects_skipped=1" in r.stdout
    skipped = [l.split("\t") for l in (tmp_path / "die_bays_skipped.tsv").read_text().split("\n")[1:] if l]
    relay = [s for s in skipped if s[0] == "relay"]
    assert relay == [["relay", "50.000", "35.000", "60.000", "36.000", "landing:u_cland_monitor_1"]]
    kinds = [l.split("\t")[5] for l in (tmp_path / "die_bays.tsv").read_text().split("\n")[1:] if l]
    assert kinds.count("relay") == 1


MACRO = r"""
set ::mock_insts {mac0}
proc mac0 {m} { switch $m { isFixed { return 1 } getMaster { return macm } getBBox { return macb } getName { return u_ram } } }
proc macm {m} { return 1 }
proc macb {m} { return [dict get {xMin 100000 yMin 120000 xMax 140000 yMax 160000} $m] }
"""


def test_a_relay_rect_inside_a_macro_is_skipped_and_listed(tmp_path):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(tmp_path)
    (tmp_path / "relay.tsv").write_text("x0\ty0\tx1\ty1\n110\t130\t114\t132\n50\t60\t60\t61\n")
    (tmp_path / "mock.tcl").write_text(MACRO + MOCK.replace("source_env_var_if_exists POST_DETAIL_ROUTE_TCL\n", ""))
    chain = tmp_path / "post_pdn_bays_chain.tcl"
    chain.write_text(chain.read_text().replace("/work/", f"{tmp_path}/"))
    env = dict(os.environ, RESULTS_DIR=str(tmp_path), MAX_ROUTING_LAYER="M9", POST_PDN_TCL=str(chain),
               DIE_BAYS_EXTRA=str(tmp_path / "relay.tsv"))
    r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    assert "relay_rects=1 relay_rects_skipped=1" in r.stdout
    assert "relay\t110.000\t130.000\t114.000\t132.000\tmacro:u_ram" in (tmp_path / "die_bays_skipped.tsv").read_text()


@pytest.mark.parametrize("header", ["x0\ty0\tx1\ty1\n", ""])
def test_every_listed_spot_is_reserved_with_or_without_a_header(tmp_path, header):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(tmp_path)
    (tmp_path / "relay.tsv").write_text(header + "50\t60\t60\t61\n70 80 74 81\n90\t100\t94\t101\n")
    (tmp_path / "mock.tcl").write_text(MOCK.replace("source_env_var_if_exists POST_DETAIL_ROUTE_TCL\n", ""))
    chain = tmp_path / "post_pdn_bays_chain.tcl"
    chain.write_text(chain.read_text().replace("/work/", f"{tmp_path}/"))
    env = dict(os.environ, RESULTS_DIR=str(tmp_path), MAX_ROUTING_LAYER="M9", POST_PDN_TCL=str(chain),
               DIE_BAYS_EXTRA=str(tmp_path / "relay.tsv"))
    r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    assert "relay_rects=3 relay_rects_skipped=0 relay_input_rows=3" in r.stdout
    (tmp_path / "relay.tsv").write_text(header + "50\t60\t60\t61\nbroken line\n")
    r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode != 0 and "is not 'x0 y0 x1 y1'" in r.stderr


def test_cells_are_kept_two_sites_off_every_obstruction_in_x(tmp_path):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(tmp_path)
    (tmp_path / "relay.tsv").write_text("50\t60\t60\t61\n")
    mock = MOCK.replace("source_env_var_if_exists POST_DETAIL_ROUTE_TCL\n", "")
    mock = mock.replace("proc odb::dbBlockage_create {args} { incr ::blockages }",
                        "proc odb::dbBlockage_create {args} { incr ::blockages; puts \"BLK [lrange $args 1 end]\" }")
    mock = mock.replace("proc odb::dbObstruction_create {args} { incr ::obstructions }",
                        "proc odb::dbObstruction_create {args} { incr ::obstructions; puts \"OBS [lrange $args 2 end]\" }")
    (tmp_path / "mock.tcl").write_text(mock)
    chain = tmp_path / "post_pdn_bays_chain.tcl"
    chain.write_text(chain.read_text().replace("/work/", f"{tmp_path}/"))
    env = dict(os.environ, RESULTS_DIR=str(tmp_path), MAX_ROUTING_LAYER="M9", POST_PDN_TCL=str(chain),
               DIE_BAYS_EXTRA=str(tmp_path / "relay.tsv"))
    r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    rows = [l.split() for l in r.stdout.split("\n")]
    blk = {(int(a[1]), int(a[3])) for a in rows if a[:1] == ["BLK"]}
    obs = {(int(a[1]), int(a[3])) for a in rows if a[:1] == ["OBS"]}
    assert obs and blk == {(x0 - 108, x1 + 108) for x0, x1 in obs}


def test_hooks_run_as_the_flow_sources_them(tmp_path):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(tmp_path)
    for chain in ("post_pdn_bays_chain.tcl", "post_drt_bays_chain.tcl"):          # /work is the kit in the flow
        p = tmp_path / chain
        p.write_text(p.read_text().replace("/work/", f"{tmp_path}/"))
    (tmp_path / "mock.tcl").write_text(MOCK)
    env = dict(os.environ, RESULTS_DIR=str(tmp_path), MAX_ROUTING_LAYER="M9",
               POST_PDN_TCL=str(tmp_path / "post_pdn_bays_chain.tcl"),
               POST_DETAIL_ROUTE_TCL=str(tmp_path / "post_drt_bays_chain.tcl"))
    env.pop("DIE_BAYS_EXTRA", None)
    r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    assert "OT_DIE_BAYS bays=" in r.stdout and "MOCK bays=0 " not in r.stdout and "OT_DIE_BAYS_OFF" in r.stdout
    assert len((tmp_path / "die_bays.tsv").read_text().split("\n")) > 3


@pytest.mark.parametrize("ceiling", ["M7", "M8", "M9"])
def test_clock_bays_are_reserved_through_m9_whatever_the_ceiling_at_pdn(tmp_path, ceiling):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(tmp_path)
    mock = MOCK.replace("source_env_var_if_exists POST_DETAIL_ROUTE_TCL\n", "")
    mock = mock.replace("proc odb::dbObstruction_create {args} { incr ::obstructions }",
                        "proc odb::dbObstruction_create {args} { incr ::obstructions; puts \"OBS [lindex $args 1]\" }")
    (tmp_path / "mock.tcl").write_text(mock)
    chain = tmp_path / "post_pdn_bays_chain.tcl"
    chain.write_text(chain.read_text().replace("/work/", f"{tmp_path}/"))
    env = dict(os.environ, RESULTS_DIR=str(tmp_path), MAX_ROUTING_LAYER=ceiling, POST_PDN_TCL=str(chain))
    env.pop("DIE_BAYS_EXTRA", None)
    r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    assert {"OBS M8", "OBS M9"} <= set(r.stdout.split("\n")) and "top=M9" in r.stdout


@pytest.mark.parametrize("seats", [False, True])
def test_bays_move_off_explicit_feed_through_register_seats(tmp_path, seats):
    """known bad (col_h10_r0_p1): an ft_bit_sites.tcl register seat where the lattice would put a die clock bay"""
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(tmp_path)
    (tmp_path / "mock.tcl").write_text(MOCK.replace("source_env_var_if_exists POST_DETAIL_ROUTE_TCL\n", ""))
    chain = tmp_path / "post_pdn_bays_chain.tcl"
    chain.write_text(chain.read_text().replace("/work/", f"{tmp_path}/"))
    env = dict(os.environ, RESULTS_DIR=str(tmp_path), MAX_ROUTING_LAYER="M9", POST_PDN_TCL=str(chain))
    env.pop("DIE_BAYS_EXTRA", None)

    def bays():
        r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
        assert r.returncode == 0, r.stderr
        return B.read_tsv(tmp_path / "die_bays.tsv"), r.stdout

    before, _ = bays()
    x, y = before[0][0] / 1000, before[0][1] / 1000                 # a seat exactly where the first bay goes
    seat = (before[0][0], before[0][1], before[0][0] + 1404, before[0][1] + 270)
    if not seats:
        assert any(overlaps(b, seat) for b in before)
        return
    (tmp_path / "ft_bit_sites.tcl").write_text("set ff_bit_sites {}\nset ff_bit_site_cells {}\n"
                                               "dict set ff_bit_site_cells {ft2} {1.404 0.27}\n"
                                               "dict set ff_bit_sites {ft2,2,62} {%.3f %.3f}\n" % (x, y))
    after, out = bays()
    assert "ft_seats=1" in out and len(after) == len(before) and not any(overlaps(b, seat) for b in after), after[:3]


@pytest.mark.parametrize(("tap_right", "tap_top", "passes"), [(50_000, 60_210, True), (50_054, 60_210, False),
                                                              (50_054, 60_100, False)])
def test_fixed_tap_affects_relay_halo_without_moving_the_reservation(tmp_path, tap_right, tap_top, passes):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(tmp_path)
    (tmp_path / "relay.tsv").write_text("50 59.94 51.404 60.21\n")
    mock = """
set ::mock_insts {tap}
proc tap {m} {return [dict get {isFixed 1 getMaster tapm getBBox tapb getName u_tap} $m]}
proc tapm {m} {return [dict get {isBlock 0 getName TAPCELL_TEST} $m]}
proc tapb {m} {return [dict get {xMin 49800 yMin 59940 xMax %d yMax %d} $m]}
""" % (tap_right, tap_top)
    mock += MOCK.replace("source_env_var_if_exists POST_DETAIL_ROUTE_TCL\n", "").replace(
        "proc odb::dbBlockage_create {args} { incr ::blockages }",
        'proc odb::dbBlockage_create {args} { incr ::blockages; puts "BLK [lrange $args 1 end]" }',
    )
    (tmp_path / "mock.tcl").write_text(mock)
    chain = tmp_path / "post_pdn_bays_chain.tcl"
    chain.write_text(chain.read_text().replace("/work/", f"{tmp_path}/"))
    env = dict(os.environ, RESULTS_DIR=str(tmp_path), MAX_ROUTING_LAYER="M9", POST_PDN_TCL=str(chain),
               DIE_BAYS_EXTRA=str(tmp_path / "relay.tsv"))
    r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    if not passes:          # skipped and listed for the die plan to re-seat, never reserved
        assert "relay_rects_skipped=1" in r.stdout and "BLK 50000" not in r.stdout
        assert "50.000\t59.940\t51.404\t60.210\ttap:u_tap" in (tmp_path / "die_bays_skipped.tsv").read_text()
        return
    assert "OT_DIE_BAYS_TAP_HALO clipped=1" in r.stdout
    assert "BLK 50000 59940 51512 60210" in r.stdout
    assert "50.000\t59.985\t51.404\t60.165\tM2\trelay" in (tmp_path / "die_bays.tsv").read_text()


@pytest.mark.parametrize("var", ["DIE_BAYS_EXTRA", "DIE_BAYS_SPOTS"])
def test_tap_halo_is_clipped_for_relay_rects_and_die_spots_alike(tmp_path, var):
    """R34 (HEAD-FIX DPL-0033): the die clock spot input (DIE_BAYS_SPOTS) clips its halo against abutting well taps like the relay input"""
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(tmp_path)
    (tmp_path / "list.tsv").write_text("50 59.94 51.404 60.21\n")
    mock = """
set ::mock_insts {tap}
proc tap {m} {return [dict get {isFixed 1 getMaster tapm getBBox tapb getName u_tap} $m]}
proc tapm {m} {return [dict get {isBlock 0 getName TAPCELL_TEST} $m]}
proc tapb {m} {return [dict get {xMin 49800 yMin 59940 xMax 50000 yMax 60210} $m]}
""" + MOCK.replace("source_env_var_if_exists POST_DETAIL_ROUTE_TCL\n", "")
    (tmp_path / "mock.tcl").write_text(mock)
    chain = tmp_path / "post_pdn_bays_chain.tcl"
    chain.write_text(chain.read_text().replace("/work/", f"{tmp_path}/"))
    env = dict(os.environ, RESULTS_DIR=str(tmp_path), MAX_ROUTING_LAYER="M9", POST_PDN_TCL=str(chain), **{var: str(tmp_path / "list.tsv")})
    r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    assert "OT_DIE_BAYS_TAP_HALO clipped=1" in r.stdout, r.stdout


WIN_LANDING = """puts "OT_CLAND face-window x"
set cland_groups {
  {u_cland_block {100.00000 0.00000 200.00000 90.00000} ring:block}
}
set cland_optional_groups {
}
set cland_status {
}
"""


def run_bays(tmp_path, landing=None, fill=None):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(tmp_path)
    if landing:
        (tmp_path / "landing_placement.tcl").write_text(landing)
    (tmp_path / "mock.tcl").write_text(MOCK.replace("source_env_var_if_exists POST_DETAIL_ROUTE_TCL\n", ""))
    chain = tmp_path / "post_pdn_bays_chain.tcl"
    chain.write_text(chain.read_text().replace("/work/", f"{tmp_path}/"))
    env = dict(os.environ, RESULTS_DIR=str(tmp_path), MAX_ROUTING_LAYER="M9", POST_PDN_TCL=str(chain))
    env.pop("DIE_BAYS_EXTRA", None)
    env.pop("DIE_BAYS_WINDOW_FILL", None)
    if fill is not None:
        env["DIE_BAYS_WINDOW_FILL"] = fill
    r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    return B.read_tsv(tmp_path / "die_bays.tsv"), r.stdout


def centres_in(bays, x0, y0, x1, y1):
    """bays are (x0, y0, x1, y1) in DBU (1000 per um); a window as the checker reads it: the bay CENTRE inside [x0, x1) x [y0, y1) um"""
    return [b for b in bays if x0 * 1000 <= (b[0] + b[2]) / 2 < x1 * 1000 and y0 * 1000 <= (b[1] + b[3]) / 2 < y1 * 1000]


def test_partial_edge_strip_gets_a_bay_row_and_column(tmp_path):
    off, _ = run_bays(tmp_path / "off", fill="0") if (tmp_path / "off").mkdir() is None else (None, None)
    on, out = run_bays(tmp_path / "on") if (tmp_path / "on").mkdir() is None else (None, None)
    # 216 x 216 um die: the last window row / column is the 16 um strip from 200; the 69.12 um lattice (34.56, 103.68, 172.8, 241.9) skips it
    assert not centres_in(off, 0, 200, 216, 216) and not centres_in(off, 200, 0, 216, 216)
    assert centres_in(on, 0, 200, 216, 216) and centres_in(on, 200, 0, 216, 216)
    assert "OT_DIE_BAYS_WINDOW_FILL" in out


def test_a_window_the_lattice_left_empty_gets_the_nearest_free_site(tmp_path):
    # a landing band covers the lattice points of window (100, 0)-(200, 100) up to y 90: the lattice search (+-32 um) cannot leave it
    off, _ = run_bays(tmp_path / "off", landing=WIN_LANDING, fill="0") if (tmp_path / "off").mkdir() is None else (None, None)
    on, out = run_bays(tmp_path / "on", landing=WIN_LANDING) if (tmp_path / "on").mkdir() is None else (None, None)
    assert not centres_in(off, 100, 0, 200, 100)
    got = centres_in(on, 100, 0, 200, 100)
    assert len(got) == 1 and got[0][1] >= 90000, got              # one fill bay, above the band (y >= 90 um)
    assert not any(overlaps(b, (100000, 0, 200000, 90000)) for b in on)
    assert len(on) == len(off) + 1 + len(centres_in(on, 0, 200, 216, 216)) + len(centres_in(on, 200, 0, 216, 200)) - len(centres_in(off, 0, 200, 216, 216)) - len(centres_in(off, 200, 0, 216, 200))


def test_spot_count_gate_fails_on_list_confusion(tmp_path):
    lst = tmp_path / "spots.tsv"
    lst.write_text("# x0 y0 x1 y1\n" + "".join("%d 0 %d 1\n" % (i, i + 1) for i in range(199)))
    exp, got, sha, ok = B.spot_count_gate(["die_clock"] * 199 + ["clock"] * 5, str(lst))
    assert (exp, got, ok) == (199, 199, True) and len(sha) == 12
    assert B.spot_count_gate(["die_clock"] * 163, str(lst))[3] is False      # wrong (older) list: 163 inspected, 199 expected
    assert B.spot_count_gate(["die_clock"] * 87, str(lst))[3] is False
    assert B.spot_count_gate([], str(lst))[3] is False                       # empty db / no spots
    assert B.spot_count_gate(["die_clock"] * 3) == (None, 3, None, True)     # no list, no --expect: unknown, not a false FAIL
    assert B.spot_count_gate(["die_clock"] * 3, expected=3)[3] is True


def test_decide_labels_vacuous_and_count_mismatch():
    ok = (3, 3, "abc", True)
    assert B.decide(3, 10, 5, ok, 0) == ("PASS", "")
    assert B.decide(0, 10, 5, ok, 0) == ("FAIL", "VACUOUS")              # no bays
    assert B.decide(3, 0, 5, ok, 0) == ("FAIL", "VACUOUS")               # empty db: no shapes
    assert B.decide(3, 10, 0, ok, 0) == ("FAIL", "VACUOUS")              # no cells
    assert B.decide(3, 10, 5, (199, 163, "abc", False), 0) == ("FAIL", "COUNT-MISMATCH")
    assert B.decide(3, 10, 5, ok, 2) == ("FAIL", "METAL")                # known wire on a spot


def test_strap_only_spot_strict_fails_relaxed_passes_wire_fails_both():
    spot = (0, 0, 1000, 400)
    kinds = ["die_clock"]
    strap = ("pg", "M5", (0, 0, 100, 400))                   # one strap at the edge: two 162 nm via columns still fit
    strict = B.judge([spot], kinds, [strap])
    assert strict and B.relaxed_bad([spot], kinds, [strap], strict) == {}
    wire = ("wire", "M3", (400, 100, 500, 120))
    bad = B.judge([spot], kinds, [wire])
    assert bad and B.relaxed_bad([spot], kinds, [wire], bad) == bad


def test_no_expected_count_does_not_fail_a_good_db(tmp_path):
    kinds = ["die_clock"] * 24                                                # hd_spn_eshim_rx: 24 spots, 0 hits
    assert B.spot_count_gate(kinds)[3] is True
    lst = tmp_path / "s.tsv"
    lst.write_text("".join("%d 0 %d 1\n" % (i, i + 1) for i in range(24)))
    exp, got, sha, ok = B.spot_count_gate(kinds, str(lst))                    # list given: expected = its rows
    assert (exp, got, ok) == (24, 24, True)
    assert B.decide(24, 10, 5, (None, 24, None, True), 0) == ("PASS", "")
    assert B.decide(24, 10, 5, B.spot_count_gate([], str(lst)), 0)[1] == "COUNT-MISMATCH"   # a list exists and nothing was inspected: never a pass
    assert B.sha_gate(sha, sha) and B.sha_gate(sha, None) and not B.sha_gate(sha, "0" * 12)


def test_spot_list_header_line_is_not_a_row(tmp_path):
    lst = tmp_path / "hd_spn_eshim_rx.tsv"                                     # real kit lists: "x0 y0 x1 y1" header + 24 rows
    lst.write_text("x0\ty0\tx1\ty1\n" + "".join("%d.0\t16.2\t%d.0\t16.5\n" % (i, i + 1) for i in range(24)))
    exp, got, sha, ok = B.spot_count_gate(["die_clock"] * 24, str(lst))
    assert (exp, got, ok) == (24, 24, True)


def test_row_parity_fails_an_odd_row_move_and_passes_an_even_one(tmp_path):
    ref = tmp_path / "ref.tsv"
    ref.write_text("x0\ty0\tx1\ty1\n340.740\t8.100\t342.360\t8.370\n350.000\t16.200\t351.620\t16.470\n360.000\t24.300\t361.620\t24.570\n")
    even = tmp_path / "even.tsv"          # v8h-like: boxes kept or moved by an even number of rows
    even.write_text("x0\ty0\tx1\ty1\n340.740\t8.100\t342.360\t8.370\n350.000\t16.740\t351.620\t17.010\n360.000\t24.300\t361.620\t24.570\n370.000\t30.000\t371.620\t30.270\n")
    odd = tmp_path / "odd.tsv"            # v8g-like: a box one row (0.27 um) away
    odd.write_text("x0\ty0\tx1\ty1\n340.740\t8.370\t342.360\t8.640\n350.000\t16.200\t351.620\t16.470\n360.000\t24.570\t361.620\t24.840\n")
    bad, m, u = B.row_parity(even, ref)
    assert bad == [] and m == 3 and u == 1                                # 2 rows (0.54) is fine; the new box is unmatched, not judged
    bad, m, u = B.row_parity(odd, ref)
    assert len(bad) == 2 and [b[2] for b in bad] == [1, 1] and m == 3
    assert B.row_parity(ref, ref)[0] == []


def test_no_spot_list_is_not_applicable_and_the_bay_result_stands_alone():       # EXPORT-GATE 12-11 (pv0c1de895: 299 bays, 0 with metal, no die-spot list)
    gate = B.spot_count_gate(["clock"] * 299)                                    # no list, no --expect, 0 die_clock spots
    assert gate == (None, 0, None, True) and B.spots_status(gate) == "NOT-APPLICABLE (no list)"
    assert B.decide(299, 10, 5, gate, 0) == ("PASS", "")                         # no metal in any bay: PASS, not COUNT-MISMATCH
    assert B.decide(299, 10, 5, gate, 2) == ("FAIL", "METAL")                    # real metal in a bay still fails without a list
    assert B.decide(0, 10, 5, gate, 0) == ("FAIL", "VACUOUS")                    # nothing inspected at all is still not a result


def test_an_existing_list_still_fails_a_count_mismatch(tmp_path):
    lst = tmp_path / "spots.tsv"
    lst.write_text("".join("%d 0 %d 1\n" % (i, i + 1) for i in range(199)))
    bad = B.spot_count_gate(["die_clock"] * 163, str(lst))
    assert bad[3] is False and B.spots_status(bad) == "MISMATCH" and B.decide(5, 10, 5, bad, 0) == ("FAIL", "COUNT-MISMATCH")
    good = B.spot_count_gate(["die_clock"] * 199, str(lst))
    assert B.spots_status(good) == "MATCH" and B.decide(5, 10, 5, good, 0) == ("PASS", "")
    assert B.spots_status(B.spot_count_gate(["die_clock"] * 3, expected=4)) == "MISMATCH"       # --expect counts as a list


PINS = r"""
# BAY-PIN 12-15: one interior pin (M7, 32 x 768 nm) and one edge pin, as io.tcl places them
# plus an interior POWER strap pin (PG metal, never a pin obstacle)
proc bt_in {m} { return [dict get [list getBPins bp_in getSigType SIGNAL getName $::pin_name] $m] }
proc bt_edge {m} { return [dict get {getBPins bp_edge getSigType SIGNAL getName edge_o} $m] }
proc bt_pg {m} { return [dict get {getBPins bp_pg getSigType POWER getName VDD} $m] }
proc bp_in {m} { return bx_in }
proc bp_edge {m} { return bx_edge }
proc bp_pg {m} { return bx_pg }
proc bx_in {m} { if {$m eq "getTechLayer"} { return M7 }; return [dict get [list xMin $::pin_x0 yMin $::pin_y0 xMax [expr {$::pin_x0 + 32}] yMax [expr {$::pin_y0 + 768}]] $m] }
proc bx_edge {m} { if {$m eq "getTechLayer"} { return M5 }; return [dict get {xMin 50000 yMin 215808 xMax 50032 yMax 216000} $m] }
proc bx_pg {m} { if {$m eq "getTechLayer"} { return M7 }; return [dict get {xMin 20000 yMin 1000 xMax 20288 yMax 215000} $m] }
proc M7 {m} { return M7 }
proc M5 {m} { return M5 }
"""


def _run_pins(d, pin, clear=None, spots=None, relays=None, fail=False, name="clk_in", io=None):
    d.mkdir()
    (d / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(d)
    mock = MOCK.replace("source_env_var_if_exists POST_DETAIL_ROUTE_TCL\n", "")
    if pin:
        mock = mock.replace("getInsts { return $::mock_insts }", "getInsts { return $::mock_insts } getBTerms { return {bt_in bt_edge bt_pg} }")
        mock = PINS + "set ::pin_x0 %d\nset ::pin_y0 %d\nset ::pin_name %s\n" % (pin + (name,)) + mock
    (d / "mock.tcl").write_text(mock)
    if io is not None:
        (d / "io.tcl").write_text(io)
    chain = d / "post_pdn_bays_chain.tcl"
    chain.write_text(chain.read_text().replace("/work/", f"{d}/"))
    env = dict(os.environ, RESULTS_DIR=str(d), MAX_ROUTING_LAYER="M9", POST_PDN_TCL=str(chain))
    for k in ("DIE_BAYS_EXTRA", "DIE_BAYS_SPOTS", "DIE_BAYS_PIN_CLEAR_UM"):
        env.pop(k, None)
    if clear is not None:
        env["DIE_BAYS_PIN_CLEAR_UM"] = clear
    for var, rects in (("DIE_BAYS_SPOTS", spots), ("DIE_BAYS_EXTRA", relays)):
        if rects:
            f = d / (var.lower() + ".tsv")
            f.write_text("".join("%g %g %g %g\n" % r for r in rects))
            env[var] = str(f)
    r = subprocess.run([shutil.which("tclsh"), str(d / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
    if fail:
        assert r.returncode != 0, r.stdout
        return r
    assert r.returncode == 0, r.stderr
    return B.read_tsv(d / "die_bays.tsv"), r.stdout


@pytest.mark.parametrize("clear", [None, "0"])
def test_bays_keep_clear_of_an_interior_block_pin(tmp_path, clear):
    """known bad (kv3_pc_v1__cl23f6a148 12-14): a bay's M1-M9 obstruction on the interior die-tap pin clk_t159 -> GRT-0183"""
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    free, _ = _run_pins(tmp_path / "free", None)
    b = free[len(free) // 2]                                   # a lattice bay of the pin-free run: put the pin in its middle
    pin = (int((b[0] + b[2]) // 2), int(b[1]))
    bays, out = _run_pins(tmp_path / "pin", pin, clear)
    near = [x for x in bays if x[0] - 1000 < pin[0] + 32 and pin[0] < x[2] + 1000 and x[1] - 1000 < pin[1] + 768 and pin[1] < x[3] + 1000]
    if clear == "0":                                           # old flow: the bay stays on the pin (the test bites)
        assert near and "interior_pin_shapes=0" in out
    else:
        assert not near, near
        assert "interior_pin_shapes=1 clear_um=1.0" in out     # neither the edge pin nor the POWER strap pin is an obstacle
        assert len(bays) == len(free)                           # the bay moved, it was not lost


def test_a_pg_strap_pin_does_not_move_a_bay(tmp_path):
    """PR #20 review (svc_hi rs__t6_rs: 154 of 470 'interior' shapes were POWER/GROUND M7 straps): PG terms are not pin obstacles"""
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    far = (200000, 200000)                                      # the signal pin far from every bay of the mock
    free, _ = _run_pins(tmp_path / "free", None)
    bays, out = _run_pins(tmp_path / "pg", far)
    assert "interior_pin_shapes=1 " in out
    on_strap = [b for b in free if b[0] < 20288 + 1000 and 20000 - 1000 < b[2]]
    assert on_strap and set(bays) >= set(on_strap)              # bays next to the strap stay where they were


def test_a_die_clock_spot_on_an_interior_pin_fails_loudly_and_a_relay_over_an_m7_pin_does_not(tmp_path):
    """PR #20 review r2: a DIE_BAYS_SPOTS spot (the die's via column, every layer) on a signal pin must not pass the kit: the stage
    fails, the spot is listed as pin:<name> and is NOT carried as a die_clock row (so a spot-count check would mismatch too)"""
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    pin = (100000, 100000)
    spot = (99.0, 99.9, 102.24, 100.71)                         # um, over the pin
    relay = (99.0, 100.2, 102.24, 100.47)
    r = _run_pins(tmp_path / "s", pin, spots=[spot], relays=[relay], fail=True)
    assert "OT_DIE_BAYS_SPOT_ON_PIN FAIL 1" in r.stdout and "die clock spot(s) on an interior signal pin" in r.stderr
    sk = (tmp_path / "s" / "die_bays_skipped.tsv").read_text().split("\n")
    assert any(l.startswith("die_clock\t") and l.endswith("pin:clk_in") for l in sk), sk
    assert not any(l.startswith("relay\t") for l in sk), sk     # a relay blocks M1/M2 only: over an M7 pin it stays
    rows = (tmp_path / "s" / "die_bays.tsv").read_text().split("\n")
    assert not any(l.endswith("\tdie_clock") for l in rows), rows
    _, out = _run_pins(tmp_path / "r", pin, relays=[relay])     # the relay alone passes
    assert "relay_rects=1 relay_rects_skipped=0" in out
    _, out0 = _run_pins(tmp_path / "s0", pin, clear="0", spots=[spot])  # old flow: the spot is reserved on the pin, no check
    assert "pin:" not in (tmp_path / "s0" / "die_bays_skipped.tsv").read_text()


@pytest.mark.parametrize("name,io,fails", [
    ("clk_t7", None, False),                                   # no io.tcl: the clock tap name fallback
    ("clk_in", "place_pin -pin_name clk_in -layer M7 -location {100.0160 100.3840} -pin_size {0.0320 0.7680}   ;# interior: die spine tap\n", False),
    ("clk_t7", "place_pin -pin_name {clk_t7} -layer M7 -location {1 1} -pin_size {0.0320 0.7680}   ;# interior: reset wavefront out\n", True),
    ("strap_row0[16]", None, True),                            # another signal pin (hd_tile's one genuine hit)
    ("fclk_in_0", "place_pin -pin_name fclk_in_0 -layer M7 -location {1 1} -pin_size {0.0320 0.7680}   ;# interior: die spine tap\n", False),
    # review r4: io.tcl tags the reset IN and start IN pins as die spine taps too; a die CLOCK spot on them is a real short
    ("arst_n", "place_pin -pin_name arst_n -layer M7 -location {1 1} -pin_size {0.0320 0.7680}   ;# interior: die spine tap\n", True),
    ("start_i", "place_pin -pin_name start_i -layer M7 -location {1 1} -pin_size {0.0320 0.7680}   ;# interior: die spine tap\n", True),
])
def test_a_die_clock_spot_on_the_kits_own_tap_pin_is_the_intended_landing(tmp_path, name, io, fails):
    """PR #20 review r3: 42 of 43 spot-on-pin hits on six signed HEAD kits were the die spine tap pins (the die tree's landing);
    only a spot on another signal pin fails.  io.tcl names the taps; without it clk / clk_t<N> are the taps"""
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    pin = (100000, 100000)
    spot = (99.0, 99.9, 102.24, 100.71)
    r = _run_pins(tmp_path / "s", pin, spots=[spot], fail=fails, name="{%s}" % name, io=io)
    if fails:
        assert "OT_DIE_BAYS_SPOT_ON_PIN FAIL 1" in r.stdout and ("pin:" + name) in r.stdout
    else:
        bays, out = r
        assert "die_tap_shapes=1" in out and "SPOT_ON_PIN" not in out
        rows = (tmp_path / "s" / "die_bays.tsv").read_text().split("\n")
        assert sum(l.endswith("\tdie_clock") for l in rows) == 1   # the spot is reserved, as on main


@pytest.mark.parametrize("io", [None, "place_pin -pin_name clk_t7 -layer M7 -location {1 1} -pin_size {0.0320 0.7680}   ;# interior: die spine tap\n"])
def test_a_clock_tap_pin_still_pushes_a_bay_away(tmp_path, io):
    """review r4: a tap pin is excluded from the SPOT check only; it must still be a bay obstacle (the clk_t159 GRT-0183 fix)"""
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    free, _ = _run_pins(tmp_path / "free", None)
    b = free[len(free) // 2]
    pin = (int((b[0] + b[2]) // 2), int(b[1]))
    bays, out = _run_pins(tmp_path / "tap", pin, name="clk_t7", io=io)
    assert "die_tap_shapes=1" in out
    near = [x for x in bays if x[0] - 1000 < pin[0] + 32 and pin[0] < x[2] + 1000 and x[1] - 1000 < pin[1] + 768 and pin[1] < x[3] + 1000]
    assert not near, near
    assert len(bays) == len(free)
