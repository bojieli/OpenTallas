"""DIE-BAYS-HALO: the plan key clock.die_bays_macro_halo_um reaches the kit's config.mk (default absent: nothing written)."""
import json
from pathlib import Path

import pytest

import die_bays as B


def test_add_macro_halo_writes_one_line_and_replaces(tmp_path):
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    B.add_macro_halo(tmp_path, 4.0)
    B.add_macro_halo(tmp_path, 3.5)
    cfg = (tmp_path / "config.mk").read_text()
    assert cfg.count("DIE_BAYS_MACRO_HALO_UM") == 1 and "export DIE_BAYS_MACRO_HALO_UM = 3.5" in cfg and "DESIGN_NAME" in cfg


@pytest.mark.parametrize("bad", [0, -1.0])
def test_add_macro_halo_refuses_non_positive(tmp_path, bad):
    (tmp_path / "config.mk").write_text("x\n")
    with pytest.raises(ValueError):
        B.add_macro_halo(tmp_path, bad)


@pytest.mark.parametrize("key", [None, 4.0])
def test_kit_gets_the_halo_only_when_the_plan_asks(tmp_path, monkeypatch, key):
    import gen_phys
    import schema

    monkeypatch.setenv("OT_GEN_DIE_BAYS", "1")
    raw = json.loads((Path(__file__).parent / "examples" / "tiny_plan.json").read_text())
    if key:
        raw["partition_types"]["mid"].setdefault("clock", {})["die_bays_macro_halo_um"] = key
    kit = gen_phys.write_type_kit(schema.Plan(raw), "mid", str(tmp_path), [])
    cfg = (Path(kit) / "config.mk").read_text()
    assert ("export DIE_BAYS_MACRO_HALO_UM = 4.0" in cfg) == bool(key)
    assert "die_bays_macro_halo_um" not in cfg


def test_key_is_in_the_schema():
    import schema

    raw = json.loads((Path(__file__).parent / "examples" / "tiny_plan.json").read_text())
    raw["partition_types"]["mid"].setdefault("clock", {})["die_bays_macro_halo_um"] = 4.0
    assert schema.validate(raw) == []
    raw["partition_types"]["mid"]["clock"]["die_bays_macro_halo_um"] = -1
    assert schema.validate(raw)


MOCKTCL = r"""
set ::mock_insts {mac}
proc mac {m} {return [dict get {isFixed 1 getMaster macm getBBox macb getName u_mac} $m]}
proc macm {m} {return [dict get {isBlock 1 getName MACRO_TEST} $m]}
proc macb {m} {return [dict get {xMin 23520 yMin 0 xMax 80000 yMax 216000} $m]}
"""


def _run_bays(tmp_path, halo):
    import os
    import shutil
    import subprocess

    import test_die_bays as TB

    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(tmp_path)
    mock = MOCKTCL + TB.MOCK.replace("source_env_var_if_exists POST_DETAIL_ROUTE_TCL\n", "").replace(
        "proc odb::dbBlockage_create {args} { incr ::blockages }",
        'proc odb::dbBlockage_create {args} { incr ::blockages; puts "BLK [lrange $args 1 end]" }')
    (tmp_path / "mock.tcl").write_text(mock)
    chain = tmp_path / "post_pdn_bays_chain.tcl"
    chain.write_text(chain.read_text().replace("/work/", f"{tmp_path}/"))
    env = dict(os.environ, RESULTS_DIR=str(tmp_path), MAX_ROUTING_LAYER="M9", POST_PDN_TCL=str(chain))
    env.pop("DIE_BAYS_EXTRA", None)
    env.pop("DIE_BAYS_MACRO_HALO_UM", None)
    if halo is not None:
        env["DIE_BAYS_MACRO_HALO_UM"] = halo
    r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
    return r


def _gaps(r):
    blk = [[int(v) for v in l.split()[1:5]] for l in r.stdout.split("\n") if l.startswith("BLK ")]
    return blk, [23520 - b[2] for b in blk if b[2] <= 23520 and b[1] < 216000]


def test_default_halo_keeps_bays_two_um_off_a_macro_and_the_key_widens_it(tmp_path):
    (tmp_path / "a").mkdir()
    r0 = _run_bays(tmp_path / "a", None)
    assert r0.returncode == 0, r0.stderr
    blk0, gaps0 = _gaps(r0)
    assert gaps0 and min(gaps0) < 4000            # default: a lattice bay stands 3 um in front of the macro face
    (tmp_path / "b").mkdir()
    r1 = _run_bays(tmp_path / "b", "4.0")
    assert r1.returncode == 0, r1.stderr
    blk1, gaps1 = _gaps(r1)
    assert blk1 and (not gaps1 or min(gaps1) >= 4000)
    assert len(blk1) < len(blk0)                  # the lattice slots in front of the face are lost


def test_default_output_is_unchanged_without_the_variable_and_with_2_0(tmp_path):
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    a = _run_bays(tmp_path / "a", None)
    b = _run_bays(tmp_path / "b", "2.0")
    assert a.stdout == b.stdout and a.returncode == 0


@pytest.mark.parametrize("bad", ["0", "-1", "abc"])
def test_a_bad_halo_value_is_loud(tmp_path, bad):
    r = _run_bays(tmp_path, bad)
    assert r.returncode != 0 and "DIE_BAYS_MACRO_HALO_UM" in r.stderr


def _near_line(r):
    line = next(l for l in r.stdout.split("\n") if l.startswith("OT_DIE_BAYS_HALO "))
    return dict(kv.split("=") for kv in line.split()[1:])


def test_kit_records_the_bays_within_4um_of_a_macro(tmp_path):
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    r0 = _run_bays(tmp_path / "a", None)
    r1 = _run_bays(tmp_path / "b", "4.0")
    assert r0.returncode == 0 and r1.returncode == 0, (r0.stderr, r1.stderr)
    d0, d1 = _near_line(r0), _near_line(r1)
    assert d0["macro_halo_um"] == "2.0" and int(d0["bays_within_4um_of_macro"]) >= 1
    assert d1["macro_halo_um"] == "4.0" and d1["bays_within_4um_of_macro"] == "0"
    rows = (tmp_path / "a" / "die_bays_halo.tsv").read_text().strip().split("\n")
    assert rows[0].startswith("x0\ty0") and len(rows) - 1 == int(d0["bays_within_4um_of_macro"]) and "macro:u_mac" in rows[1]
    assert (tmp_path / "b" / "die_bays_halo.tsv").read_text().strip().split("\n") == [rows[0]]


def test_halo_is_written_without_spot_list_or_die_bays_env(tmp_path, monkeypatch):
    """PLACE-S81-LEAF 12-10: a leaf type with the plan key but no spot list and no OT_GEN_DIE_BAYS got no config line"""
    import gen_phys
    import schema

    monkeypatch.delenv("OT_GEN_DIE_BAYS", raising=False)
    raw = json.loads((Path(__file__).parent / "examples" / "tiny_plan.json").read_text())
    raw["partition_types"]["mid"].setdefault("clock", {})["die_bays_macro_halo_um"] = 4.0
    kit = gen_phys.write_type_kit(schema.Plan(raw), "mid", str(tmp_path), [])
    cfg = (Path(kit) / "config.mk").read_text()
    assert "export DIE_BAYS_MACRO_HALO_UM = 4.0" in cfg and cfg.count("DIE_BAYS_MACRO_HALO_UM") == 1
    assert json.loads((Path(kit) / "die_bays_halo.json").read_text())["die_bays_macro_halo_um"] == 4.0


def test_run_kit_names_a_make_error_241_when_no_tool_error_line_exists():
    src = (Path(__file__).parent / "gen_phys.py").read_text()
    assert "stopped by signal 15 (make Error 241" in src and "no make error line" in src
