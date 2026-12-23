"""PLACE-BLOCKAGE / GPL-ROUTABILITY 12-23: plan type keys partition_types.<t>.place_blockages and gpl_routability.
Schema accept / reject, the kit hooks + config.mk lines from the real write_type_kit, absent key = byte-identical kit."""
import copy

import pytest

import gen_phys as G
import schema as S
from test_pad_keepout import _gen, _tree

ROW = {"rect_um": [300, 2500, 420, 2545], "max_density_pct": 15, "until": "global"}


def _errs(**keys):
    from test_g2 import PAIR
    d = copy.deepcopy(PAIR)
    d["partition_types"]["fa"].update(keys)
    return S.validate_structure(d)


def test_schema_accepts_good_rows():
    assert _errs(place_blockages=[ROW]) == []
    assert _errs(place_blockages=[dict(ROW, max_density_pct=100, note="x")]) == []
    assert _errs(gpl_routability="on") == [] and _errs(gpl_routability="off") == []


@pytest.mark.parametrize("bad", [
    dict(ROW, rect_um=[1, 2, 3]), dict(ROW, rect_um=[1, 2, 3, "a"]),
    dict(ROW, max_density_pct=0), dict(ROW, max_density_pct=-5), dict(ROW, max_density_pct=100.5),
    dict(ROW, until="detail"), {k: v for k, v in ROW.items() if k != "until"},
    {k: v for k, v in ROW.items() if k != "rect_um"}, dict(ROW, extra=1)])
def test_schema_rejects_bad_rows(bad):
    assert _errs(place_blockages=[bad])


def test_schema_rejects_empty_list_and_bad_enum():
    assert _errs(place_blockages=[])
    assert _errs(gpl_routability="maybe") and _errs(gpl_routability=True)


@pytest.mark.parametrize("rect", [[10, 0, 5, 9], [0, 5, 9, 5]])
def test_generator_refuses_an_inverted_rect(tmp_path, rect):
    (tmp_path / "config.mk").write_text("export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl\n")
    with pytest.raises(ValueError, match="empty or inverted"):
        G.install_place_blockages(tmp_path, "t", {"place_blockages": [dict(ROW, rect_um=rect)]})


def test_unit_hooks_chain_the_kit_hooks(tmp_path):
    (tmp_path / "config.mk").write_text("export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl\nexport PRE_DETAIL_PLACE_TCL = /work/dpl_unstick_chain.tcl\n")
    assert G.install_place_blockages(tmp_path, "t", {"place_blockages": [ROW]}) == ("place_blockage_gpl_pre.tcl", "place_blockage_dpl_pre.tcl")
    pre = (tmp_path / "place_blockage_gpl_pre.tcl").read_text()
    dpre = (tmp_path / "place_blockage_dpl_pre.tcl").read_text()
    assert "source /work/face_flops.tcl" in pre and pre.index("source /work/face_flops.tcl") < pre.index("dbBlockage_create")
    assert "int(300*$dbu)" in pre and "int(2545*$dbu)" in pre and "$b setMaxDensity 15" in pre
    assert "getMaxDensity] > 0" in dpre and "dbBlockage_destroy" in dpre
    assert dpre.index("dbBlockage_destroy") < dpre.index("source /work/dpl_unstick_chain.tcl")   # destroy BEFORE the kit's chain
    assert dpre.rstrip().endswith("source /work/dpl_unstick_chain.tcl")
    assert (tmp_path / "config.mk").read_text().splitlines()[-2:] == [
        "override export PRE_GLOBAL_PLACE_TCL = /work/place_blockage_gpl_pre.tcl",
        "override export PRE_DETAIL_PLACE_TCL = /work/place_blockage_dpl_pre.tcl"]


@pytest.mark.parametrize("mk,var", [("export PRE_DETAIL_PLACE_TCL = /work/d.tcl\n", "PRE_GLOBAL_PLACE_TCL"),
                                    ("export PRE_GLOBAL_PLACE_TCL = /work/g.tcl\n", "PRE_DETAIL_PLACE_TCL")])
def test_kit_without_a_hook_to_chain_stops(tmp_path, mk, var):
    (tmp_path / "config.mk").write_text(mk)
    with pytest.raises(SystemExit, match=var):
        G.install_place_blockages(tmp_path, "t", {"place_blockages": [ROW]})
    assert not (tmp_path / "place_blockage_gpl_pre.tcl").exists() and (tmp_path / "config.mk").read_text() == mk


def test_unit_absent_or_empty_writes_nothing(tmp_path):
    (tmp_path / "config.mk").write_text("export X = 1\n")
    before = {p.name: p.read_bytes() for p in tmp_path.iterdir()}
    assert G.install_place_blockages(tmp_path, "t", {}) is None
    assert G.install_place_blockages(tmp_path, "t", {"place_blockages": []}) is None
    assert {p.name: p.read_bytes() for p in tmp_path.iterdir()} == before


def test_generated_kit_has_hooks_and_last_assignments(tmp_path):
    kd = _gen(tmp_path, "fa", {"place_blockages": [ROW]})
    mk = (kd / "config.mk").read_text().splitlines()
    assert G._last_hook(mk, "PRE_GLOBAL_PLACE_TCL") == "/work/place_blockage_gpl_pre.tcl"
    assert G._last_hook(mk, "PRE_DETAIL_PLACE_TCL") == "/work/place_blockage_dpl_pre.tcl"
    assert "source /work/face_flops.tcl" in (kd / "place_blockage_gpl_pre.tcl").read_text()
    assert "source /work/face_flops_release.tcl" in (kd / "place_blockage_dpl_pre.tcl").read_text()
    assert (kd / "face_flops.tcl").is_file() and (kd / "face_flops_release.tcl").is_file()


def test_generated_kit_without_keys_is_byte_identical(tmp_path, monkeypatch):
    real = _tree(_gen(tmp_path / "real", "fa", {}))
    monkeypatch.setattr(G, "install_place_blockages", lambda *a, **k: None)
    off = _tree(_gen(tmp_path / "off", "fa", {}))
    assert len(real) > 50 and "place_blockage_gpl_pre.tcl" not in real
    assert real == off
    cfg = real["config.mk"].decode()
    assert "GPL_ROUTABILITY_DRIVEN" not in cfg and "place_blockage" not in cfg


def _cfg(tmp_path, t_extra, monkeypatch, plain_env):
    if plain_env:
        monkeypatch.setenv("OT_GPL_PLAIN_OPTIN", "1")
    else:
        monkeypatch.delenv("OT_GPL_PLAIN_OPTIN", raising=False)
    return (_gen(tmp_path, "fa", t_extra) / "config.mk").read_text().splitlines()


@pytest.mark.parametrize("key,plain,want,timing", [
    (None, False, [], False),
    (None, True, ["export GPL_ROUTABILITY_DRIVEN = 0"], True),
    ("on", False, ["export GPL_ROUTABILITY_DRIVEN = 1"], False),
    ("off", False, ["export GPL_ROUTABILITY_DRIVEN = 0"], False),
    ("on", True, ["export GPL_ROUTABILITY_DRIVEN = 1"], True),      # per-type key beats the run-wide plain opt-in
    ("off", True, ["export GPL_ROUTABILITY_DRIVEN = 0"], True)])
def test_gpl_routability_config_lines(tmp_path, monkeypatch, key, plain, want, timing):
    cfg = _cfg(tmp_path, {} if key is None else {"gpl_routability": key}, monkeypatch, plain)
    assert [c for c in cfg if c.startswith("export GPL_ROUTABILITY_DRIVEN")] == want
    assert ("export GPL_TIMING_DRIVEN = 0" in cfg) is timing


def test_gpl_routability_bad_value_raises():
    with pytest.raises(ValueError):
        G.gpl_routability_lines({"gpl_routability": "yes"}, False)


def test_absent_gpl_routability_plain_run_is_byte_identical_to_before(tmp_path, monkeypatch):
    """the pre-change generator emitted exactly the two lines under gpl_plain, in this order"""
    cfg = _cfg(tmp_path, {}, monkeypatch, True)
    i = cfg.index("export GPL_ROUTABILITY_DRIVEN = 0")
    assert cfg[i + 1] == "export GPL_TIMING_DRIVEN = 0"


def test_schema_json_on_disk_in_step():
    import json
    from pathlib import Path
    on_disk = json.loads((Path(S.__file__).with_name("die_plan.schema.json")).read_text())
    assert on_disk == json.loads(json.dumps(S.SCHEMA))


def test_call_site_is_in_write_type_kit():
    from pathlib import Path
    src = Path(G.__file__).read_text()
    call = "\n    install_place_blockages(kd, tn, t)"
    assert src.count(call) == 1
    assert src.index("\n    install_pad_keepout(kd, tn, t)") < src.index(call) < src.index("write_partition_freeze(P, tn, kd, planned_pins")
