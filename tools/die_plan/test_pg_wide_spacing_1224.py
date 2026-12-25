"""M6-WIDE-SPACING 12-24: the obstruction pg_track_truth.tcl writes beside a PG stripe keeps the layer's WIDE-metal spacing, read from the technology file.
slw_fe_v2 / fe_v1: M6 stripe 288 nm wide, min spacing 32 nm used, track grid 32 mod 64: obstruction +16 nm below / +48 nm above, the first free wire 48 nm
from the stripe (needs 72)."""
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402
import pg_wide_spacing as P  # noqa: E402

STACK13 = HERE.parent.parent / "physical" / "common_flow" / "stack13" / "stack13.lef"


@pytest.fixture(scope="module")
def tech():
    return P.read_tech(STACK13.read_text())


def test_needed_spacing_is_read_from_the_lef_table(tech):
    assert P.needed_spacing(tech, "M6", 0.288, 0.6) == 0.072 and P.needed_spacing(tech, "M6", 0.032, 0.6) == 0.032
    assert P.needed_spacing(tech, "M5", 0.120, 0.6) == 0.072 and P.needed_spacing(tech, "M7", 0.288, 0.6) == 0.072
    assert P.needed_spacing(tech, "M4", 0.120, 0.6) == 0.072
    assert P.needed_spacing(tech, "M8", 0.040, 0.6) == 0.040 and P.needed_spacing(tech, "M9", 0.040, 2.0) == 0.040
    # the run-length columns of a table are honoured
    t = P.read_tech("LAYER MX\n TYPE ROUTING ;\n SPACING 0.01 ;\n SPACINGTABLE\n PARALLELRUNLENGTH 0.0 1.0\n WIDTH 0.0 0.01 0.01\n WIDTH 0.5 0.01 0.30 ;\nEND MX\n")
    assert P.needed_spacing(t, "MX", 0.6, 0.5) == 0.01 and P.needed_spacing(t, "MX", 0.6, 1.5) == 0.30 and P.needed_spacing(t, "MX", 0.1, 5) == 0.01


def test_the_measured_fe_v2_obstruction_and_its_clearance(tech):
    row = dict(layer="M6", width=288, length=600000, lo=1825248, hi=1825536, grid_offset=32, grid_pitch=64, hw=16)
    old = P.audit(tech, [dict(row, sp_used=32)])[0]
    assert old["needed"] == 72 and old["written"] == (16, 48) and old["clearance"] == (48, 80) and not old["ok"]     # the 45 M6 Metal Spacing markers
    new = P.audit(tech, [row])[0]
    assert new["written"] == (80, 48) and new["clearance"][0] >= 72 and new["clearance"][1] >= 72 and new["ok"]


@pytest.mark.parametrize("off", range(0, 64, 4))
@pytest.mark.parametrize("width", [24, 120, 288, 576])
def test_with_the_needed_spacing_both_faces_always_clear(tech, off, width):
    row = dict(layer="M6", width=width, length=600000, lo=1825248, hi=1825248 + width, grid_offset=off, grid_pitch=64, hw=16)
    r = P.audit(tech, [row])[0]
    assert r["clearance"][0] >= r["needed"] and r["clearance"][1] >= r["needed"] and r["ok"]


def test_min_spacing_is_short_on_a_wide_stripe_for_some_grid_offset(tech):
    bad = [off for off in range(0, 64) if not P.audit(tech, [dict(layer="M6", width=288, length=6e5, lo=1825248, hi=1825536, grid_offset=off, grid_pitch=64, hw=16, sp_used=32)])[0]["ok"]]
    assert bad, "a 32 nm obstruction beside a 288 nm stripe must be short on some track phase"


def test_track_obstruction_snaps_to_the_tracks_that_would_violate():
    grid = list(range(32, 2000, 64))
    for sp in (32, 72):
        lo, hi = P.track_obstruction(1000, 1288, grid, 16, sp)
        inside = [t for t in grid if 1000 - 16 - sp < t < 1288 + 16 + sp]
        assert (lo, hi) == (inside[0] - 16, inside[-1] + 16)
    assert P.track_obstruction(1000, 1288, [], 16, 72) is None


def test_the_tcl_still_reads_the_wide_rule_from_the_tech_by_the_stripes_own_size():
    t = (HERE / "pg_track_truth.tcl").read_text()
    assert "OT_PG_TRACK_TRUTH_WIDE_SPACING" in t and "$L getSpacing [expr {$hi - $lo}] [expr {$a1 - $a0}]" in t
    assert not re.search(r"set sp (0\.0\d+|\d+)\s*$", t, re.M)          # no typed-in spacing value


def test_new_kits_carry_the_wide_spacing_default_and_an_explicit_zero_still_wins(monkeypatch):
    assert gen_phys.RFLOW["pg_track_truth_wide"] == 1
    for die in gen_phys.RFLOW_DIES:
        cfg = gen_phys.rflow_cfg(die=die)
        assert "export OT_PG_TRACK_TRUTH_WIDE_SPACING = 1" in cfg and cfg.index("export OT_PG_TRACK_TRUTH = 1") < cfg.index("export OT_PG_TRACK_TRUTH_WIDE_SPACING = 1")
    monkeypatch.setenv("OT_RFLOW", "0")
    assert not any("WIDE_SPACING" in l for l in gen_phys.rflow_cfg(die="s81"))                # R-FLOW off = the old kit
    monkeypatch.delenv("OT_RFLOW")
    monkeypatch.setenv("OT_PG_TRACK_TRUTH_WIDE_SPACING", "0")
    assert gen_phys.explicit_pg_cfg(gen_phys.rflow_cfg(die="s81")) == ["# Explicit PG gen intent (independent of R-FLOW/CONS defaults).",
                                                                       "export OT_PG_TRACK_TRUTH_WIDE_SPACING = 0"]


def test_audit_cli_exits_1_on_a_short_face(tmp_path, tech):
    dump = tmp_path / "d.json"
    rows = [dict(layer="M6", width=288, length=600000, lo=1825248, hi=1825536, grid_offset=32, grid_pitch=64, hw=16, sp_used=32)]
    dump.write_text(json.dumps({"audit_rows": rows}))
    r = subprocess.run([sys.executable, "-I", str(HERE / "pg_wide_spacing.py"), "audit", "--tech", str(STACK13), "--dump", str(dump)], capture_output=True, text=True)
    assert r.returncode == 1 and "SHORT" in r.stdout and "72" in r.stdout
    rows[0].pop("sp_used")
    dump.write_text(json.dumps({"audit_rows": rows}))
    r = subprocess.run([sys.executable, "-I", str(HERE / "pg_wide_spacing.py"), "audit", "--tech", str(STACK13), "--dump", str(dump)], capture_output=True, text=True)
    assert r.returncode == 0 and "ok" in r.stdout


# ---- follow-up to #1008 (PR-REVIEW: 4 of 10 mutants stayed green; the Tcl was never run) ---------------------------------------------------------------
def test_a_row_width_equal_to_the_stripe_width_is_that_row():
    t = P.read_tech("LAYER MX\n TYPE ROUTING ;\n SPACING 0.01 ;\n SPACINGTABLE\n PARALLELRUNLENGTH 0.0\n WIDTH 0.0 0.01\n WIDTH 0.5 0.30 ;\nEND MX\n")
    assert P.needed_spacing(t, "MX", 0.5, 0.0) == 0.30                      # a stripe exactly as wide as a row takes that row (LEF: width >= row)
    t2 = P.read_tech("LAYER MX\n TYPE ROUTING ;\n SPACING 0.01 ;\n SPACINGTABLE\n PARALLELRUNLENGTH 0.0 1.0\n WIDTH 0.0 0.01 0.01\n WIDTH 0.5 0.01 0.30 ;\nEND MX\n")
    assert P.needed_spacing(t2, "MX", 0.6, 1.0) == 0.30 and P.needed_spacing(t2, "MX", 0.6, 0.9999) == 0.01      # a run length equal to a column is that column
    assert P.needed_spacing(t, "MX", 0.4999, 0.0) == 0.01 and P.needed_spacing(t, "MX", 0.5001, 0.0) == 0.30


def test_a_layer_with_no_table_needs_its_min_spacing_not_zero():
    t = P.read_tech("LAYER MX\n TYPE ROUTING ;\n SPACING 0.045 ;\nEND MX\nLAYER MY\n TYPE ROUTING ;\n SPACING 0.02 ;\n SPACINGTABLE\n PARALLELRUNLENGTH 0.0\n WIDTH 0.3 0.09 ;\nEND MY\n")
    assert t["MX"]["spacing"] == 0.045 and P.needed_spacing(t, "MX", 0.288, 1.0) == 0.045
    assert P.needed_spacing(t, "MY", 0.1, 1.0) == 0.02                      # narrower than every table row: the layer's own SPACING, never 0
    z = P.read_tech("LAYER MZ\n TYPE ROUTING ;\n WIDTH 0.02 ;\nEND MZ\n")
    assert z["MZ"]["spacing"] == 0.0 and P.needed_spacing(z, "MZ", 0.1, 1.0) == 0.0      # no SPACING statement at all: 0, nothing invented
    row = dict(layer="MX", width=100, length=10 ** 6, lo=1000, hi=1100, grid_offset=0, grid_pitch=64, hw=16)
    assert P.audit(t, [row])[0]["needed"] == 45


def test_a_track_exactly_at_the_spacing_limit_is_legal_and_one_dbu_inside_is_not():
    grid = [0, 100, 200, 300, 400, 500, 600]
    # stripe [250, 300], hw 10, sp 40: the limit below is 250 - 10 - 40 = 200
    assert P.track_obstruction(250, 300, grid, 10, 40) == (300 - 10, 300 + 10)           # track 200 sits exactly on the limit: legal (strict <), not blocked
    assert P.track_obstruction(249, 300, grid, 10, 40) == (200 - 10, 300 + 10)           # one dbu inside: 200 is illegal now


def _aud(tech, off, sp_used):
    return P.audit(tech, [dict(layer="M6", width=288, length=6 * 10 ** 5, lo=1825248, hi=1825536, grid_offset=off, grid_pitch=64, hw=16, sp_used=sp_used)])[0]


def test_the_audit_fails_a_stripe_whose_only_short_face_is_one_face(tech):
    above = [o for o in range(64) if _aud(tech, o, 32)["clearance"][0] >= 72 > _aud(tech, o, 32)["clearance"][1]]
    below = [o for o in range(64) if _aud(tech, o, 32)["clearance"][1] >= 72 > _aud(tech, o, 32)["clearance"][0]]
    assert above and below, "a track phase must exist for each single short face"
    assert _aud(tech, above[0], 32)["ok"] is False and _aud(tech, below[0], 32)["ok"] is False


# real Tcl: pg_track_truth.tcl run in OpenROAD on the real stack13 LEF and a small DEF with one PG stripe per layer (M5 120 nm, M6 288, M7 288)
def _openroad():
    import shutil
    return shutil.which("openroad")


def _run_pgtt(tmp_path, modes=(0, 1)):
    out = ['VERSION 5.8 ;', 'DIVIDERCHAR "/" ;', 'BUSBITCHARS "[]" ;', 'DESIGN pgt ;', 'UNITS DISTANCE MICRONS 1000 ;', 'DIEAREA ( 0 0 ) ( 200000 200000 ) ;',
           'TRACKS Y 32 DO 3125 STEP 64 LAYER M6 ;', 'TRACKS X 24 DO 4166 STEP 48 LAYER M5 ;', 'TRACKS X 32 DO 3125 STEP 64 LAYER M7 ;', 'SPECIALNETS 3 ;']
    for name, layer, w, kind, c in (("VM5", "M5", 120, "V", 50040), ("VM6", "M6", 288, "H", 50128), ("VM7", "M7", 288, "V", 50128)):
        geo = "( 10000 %d ) ( 190000 * )" % c if kind == "H" else "( %d 10000 ) ( * 190000 )" % c
        out.append("- %s ( * %s ) + USE POWER + ROUTED %s %d + SHAPE STRIPE %s ;" % (name, name, layer, w, geo))
    out += ['END SPECIALNETS', 'END DESIGN']
    (tmp_path / "pgt.def").write_text("\n".join(out) + "\n")
    (tmp_path / "run.tcl").write_text("""read_lef %s
read_def %s
source %s
set ::env(OT_PG_TRACK_TRUTH) 1
foreach mode {%s} {
  set ::env(OT_PG_TRACK_TRUTH_WIDE_SPACING) $mode
  set ::ot_pgtt_obs {}
  ot_pgtt_add
  foreach o $::ot_pgtt_obs { set b [$o getBBox]; puts "MODE $mode OBS [[$b getTechLayer] getName] [$b xMin] [$b yMin] [$b xMax] [$b yMax]" }
  ot_pgtt_remove
}
""" % (STACK13, tmp_path / "pgt.def", HERE / "pg_track_truth.tcl", " ".join(map(str, modes))))
    p = subprocess.run(["openroad", "-no_init", "-exit", str(tmp_path / "run.tcl")], capture_output=True, text=True, timeout=120, cwd=tmp_path)
    assert p.returncode == 0, p.stdout[-800:] + p.stderr[-800:]
    got = {}
    for ln in p.stdout.splitlines():
        m = re.match(r"MODE (\d) OBS (M\d) (\d+) (\d+) (\d+) (\d+)$", ln)
        if m:
            got[(int(m.group(1)), m.group(2))] = tuple(int(x) for x in m.groups()[2:])
    return got


@pytest.mark.skipif(not _openroad(), reason="no openroad binary on this host")
def test_the_real_tcl_writes_the_wide_spacing_obstruction_in_wide_mode_and_the_min_one_otherwise(tmp_path, tech):
    got = _run_pgtt(tmp_path)
    assert len(got) == 6, got
    assert got[(0, "M6")] == (10000, 49936, 190000, 50288) and got[(1, "M6")] == (10000, 49936, 190000, 50352)
    assert got[(0, "M7")] == (49936, 10000, 50288, 190000) and got[(1, "M7")] == (49936, 10000, 50352, 190000)
    assert got[(0, "M5")] == (49980, 10000, 50100, 190000) and got[(1, "M5")] == (49932, 10000, 50148, 190000)
    # the Tcl agrees with the python model for every layer and both modes, and the wide obstruction leaves the free wire its full needed spacing
    for layer, lo, hi, off, pitch, hw in (("M5", 49980, 50100, 24, 48, 12), ("M6", 49984, 50272, 32, 64, 16), ("M7", 49984, 50272, 32, 64, 16)):
        need = round(P.needed_spacing(tech, layer, (hi - lo) / 1000.0, 180.0) * 1000)
        grid = list(range(off, 200000, pitch))
        for mode, sp in ((0, round(tech[layer]["spacing"] * 1000)), (1, need)):
            ob = P.track_obstruction(lo, hi, grid, hw, sp)
            x = got[(mode, layer)]
            assert ((x[1], x[3]) if layer == "M6" else (x[0], x[2])) == ob, (layer, mode, x, ob)
        row = dict(layer=layer, width=hi - lo, length=180000, lo=lo, hi=hi, grid_offset=off, grid_pitch=pitch, hw=hw)
        assert P.audit(tech, [row])[0]["ok"] and not P.audit(tech, [dict(row, sp_used=round(tech[layer]["spacing"] * 1000))])[0]["ok"]
