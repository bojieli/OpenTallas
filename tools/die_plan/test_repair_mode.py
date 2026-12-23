"""REPAIR-MODE 12-23: plan type key partition_types.<t>.repair_mode ('none' | 'stage1' | absent).
Schema accept / reject, the four nr_patch.sh items byte-exact, config.mk replace / already-present cases, absent key = byte-identical kit."""
import copy

import pytest

import gen_phys as G
import schema as S
from test_pad_keepout import _gen, _tree

NOREPAIR = ('source /work/gp_noconverge_gate.tcl\n'
            'proc repair_design_helper {} { puts "OT_NOREPAIR repair_design skipped (stage 1, not timing-ready)" }\n')
MARK = "stage 1 only: 3_4 repair_design skipped, SKIP_INCREMENTAL_REPAIR=1; NOT TIMING-READY (stage 2 needs repair)\n"


def _errs(**keys):
    from test_g2 import PAIR
    d = copy.deepcopy(PAIR)
    d["partition_types"]["fa"].update(keys)
    return S.validate_structure(d)


def test_schema_accepts_none_and_stage1():
    assert _errs(repair_mode="none") == [] and _errs(repair_mode="stage1") == []


@pytest.mark.parametrize("bad", ["full", "", "STAGE1", True, 1, None, ["stage1"]])
def test_schema_rejects_others(bad):
    assert _errs(repair_mode=bad)


def test_unit_stage1_appends_when_no_pre_resize(tmp_path):
    (tmp_path / "config.mk").write_text("export X = 1\n")
    assert G.install_repair_mode(tmp_path, "t", {"repair_mode": "stage1"}) == "norepair.tcl"
    assert (tmp_path / "norepair.tcl").read_text() == NOREPAIR
    assert (tmp_path / "NOT_TIMING_READY").read_text() == MARK
    assert (tmp_path / "config.mk").read_text() == ("export X = 1\nexport PRE_RESIZE_TCL = /work/norepair.tcl\n"
                                                    "export SKIP_INCREMENTAL_REPAIR = 1\n")


def test_unit_stage1_replaces_pre_resize_line(tmp_path):
    (tmp_path / "config.mk").write_text("export A = 1\nexport PRE_RESIZE_TCL = /work/h4_meta_reflow.tcl\nexport B = 2\n")
    G.install_repair_mode(tmp_path, "t", {"repair_mode": "stage1"})
    assert (tmp_path / "config.mk").read_text() == ("export A = 1\nexport PRE_RESIZE_TCL = /work/norepair.tcl\nexport B = 2\n"
                                                    "export SKIP_INCREMENTAL_REPAIR = 1\n")


def test_unit_stage1_keeps_existing_skip_incremental(tmp_path):
    mk = "export SKIP_INCREMENTAL_REPAIR = 1   # proof kit\nexport A = 1\n"
    (tmp_path / "config.mk").write_text(mk)
    G.install_repair_mode(tmp_path, "t", {"repair_mode": "stage1"})
    out = (tmp_path / "config.mk").read_text()
    assert out == mk + "export PRE_RESIZE_TCL = /work/norepair.tcl\n"
    assert out.count("SKIP_INCREMENTAL_REPAIR") == 1


def test_unit_stage1_config_without_trailing_newline(tmp_path):
    (tmp_path / "config.mk").write_text("export A = 1")
    G.install_repair_mode(tmp_path, "t", {"repair_mode": "stage1"})
    assert (tmp_path / "config.mk").read_text().splitlines() == [
        "export A = 1", "export PRE_RESIZE_TCL = /work/norepair.tcl", "export SKIP_INCREMENTAL_REPAIR = 1"]


@pytest.mark.parametrize("t", [{}, None, {"repair_mode": "none"}])
def test_unit_absent_or_none_writes_nothing(tmp_path, t):
    (tmp_path / "config.mk").write_text("export PRE_RESIZE_TCL = /work/x.tcl\n")
    before = {p.name: p.read_bytes() for p in tmp_path.iterdir()}
    assert G.install_repair_mode(tmp_path, "t", t) is None
    assert {p.name: p.read_bytes() for p in tmp_path.iterdir()} == before


def test_unit_bad_value_raises(tmp_path):
    (tmp_path / "config.mk").write_text("")
    with pytest.raises(ValueError, match="repair_mode"):
        G.install_repair_mode(tmp_path, "t", {"repair_mode": "full"})


def test_generated_kit_stage1(tmp_path):
    kd = _gen(tmp_path, "fa", {"repair_mode": "stage1"})
    assert (kd / "norepair.tcl").read_text() == NOREPAIR
    assert (kd / "NOT_TIMING_READY").read_text() == MARK
    assert (kd / "gp_noconverge_gate.tcl").is_file()          # what norepair.tcl sources must be in the kit
    mk = (kd / "config.mk").read_text().splitlines()
    assert [l for l in mk if l.startswith("export PRE_RESIZE_TCL")] == ["export PRE_RESIZE_TCL = /work/norepair.tcl"]
    assert [l for l in mk if "SKIP_INCREMENTAL_REPAIR" in l and not l.lstrip().startswith("#")].count("export SKIP_INCREMENTAL_REPAIR = 1") == 1


def test_generated_kit_without_key_or_none_is_byte_identical(tmp_path, monkeypatch):
    real = _tree(_gen(tmp_path / "real", "fa", {}))
    none = _tree(_gen(tmp_path / "none", "fa", {"repair_mode": "none"}))
    monkeypatch.setattr(G, "install_repair_mode", lambda *a, **k: None)
    off = _tree(_gen(tmp_path / "off", "fa", {}))
    assert len(real) > 50 and "norepair.tcl" not in real and "NOT_TIMING_READY" not in real
    assert real == off == none


def test_schema_json_on_disk_in_step():
    import json
    from pathlib import Path
    on_disk = json.loads((Path(S.__file__).with_name("die_plan.schema.json")).read_text())
    assert on_disk == json.loads(json.dumps(S.SCHEMA)) and on_disk["properties"]["partition_types"]["additionalProperties"]["properties"]["repair_mode"] == {"enum": ["none", "stage1"]}


def test_call_site_is_in_write_type_kit():
    from pathlib import Path
    src = Path(G.__file__).read_text()
    call = "\n    install_repair_mode(kd, tn, t)"
    assert src.count(call) == 1
    assert src.index("\n    install_place_blockages(kd, tn, t)") < src.index(call) < src.index("write_partition_freeze(P, tn, kd, planned_pins")


def test_unit_replaced_last_line_without_trailing_newline(tmp_path):
    (tmp_path / "config.mk").write_text("export A = 1\nexport PRE_RESIZE_TCL = /work/old.tcl")
    G.install_repair_mode(tmp_path, "t", {"repair_mode": "stage1"})
    assert (tmp_path / "config.mk").read_text().splitlines() == [
        "export A = 1", "export PRE_RESIZE_TCL = /work/norepair.tcl", "export SKIP_INCREMENTAL_REPAIR = 1"]
