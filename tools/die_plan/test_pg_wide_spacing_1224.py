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
