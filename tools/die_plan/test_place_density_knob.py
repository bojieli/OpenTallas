"""OT_PLACE_DENSITY: explicit density-only generator knob (gen_phys.place_density_override)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as G  # noqa: E402


def cfg():
    return ["export MAX_ROUTING_LAYER = M11", "export PLACE_DENSITY = 0.5", "export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl"]


def test_unset_leaves_config_byte_identical():
    for env in ({}, {"OT_PLACE_DENSITY": ""}, {"OT_PLACE_DENSITY": "  "}):
        c = cfg()
        assert G.place_density_override(c, env) is None
        assert c == cfg()


def test_set_writes_exactly_one_line():
    c = cfg()
    assert G.place_density_override(c, {"OT_PLACE_DENSITY": "0.35"}) == 0.35
    assert c == ["export MAX_ROUTING_LAYER = M11", "export PLACE_DENSITY = 0.35", "export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl"]


def test_edge_values_accepted_and_formatted():
    for raw, want in (("0.2", "0.2"), ("0.7", "0.7"), ("0.30", "0.3")):
        c = cfg()
        G.place_density_override(c, {"OT_PLACE_DENSITY": raw})
        assert c[1] == f"export PLACE_DENSITY = {want}"


@pytest.mark.parametrize("raw", ["0.19", "0.71", "0", "1", "-0.3", "abc", "0.35x"])
def test_out_of_range_or_garbage_refused_and_config_untouched(raw):
    c = cfg()
    with pytest.raises(ValueError):
        G.place_density_override(c, {"OT_PLACE_DENSITY": raw})
    assert c == cfg()


@pytest.mark.parametrize("lines", [[], ["export PLACE_DENSITY = 0.5", "export PLACE_DENSITY = 0.6"]])
def test_config_without_exactly_one_density_line_refused(lines):
    with pytest.raises(ValueError):
        G.place_density_override(list(lines), {"OT_PLACE_DENSITY": "0.35"})


def test_reads_process_environment_by_default(monkeypatch):
    monkeypatch.setenv("OT_PLACE_DENSITY", "0.4")
    c = cfg()
    assert G.place_density_override(c) == 0.4 and c[1] == "export PLACE_DENSITY = 0.4"
    monkeypatch.delenv("OT_PLACE_DENSITY")
    c = cfg()
    assert G.place_density_override(c) is None and c == cfg()


@pytest.mark.parametrize("raw", ["nan", "NaN", "inf", "-inf", "Infinity"])
def test_nan_and_inf_refused(raw):
    c = cfg()
    with pytest.raises(ValueError):
        G.place_density_override(c, {"OT_PLACE_DENSITY": raw})
    assert c == cfg()


def test_override_runs_after_cons_kit_in_the_generator():
    """order pinned: OT_PLACE_DENSITY is applied after the OT_CONS_KIT block, so an explicit value wins (source order check; the
    cons block itself needs a full kit dir)"""
    import inspect
    src = inspect.getsource(G)
    i_cons = src.index("cons_kit_apply(cfg, kd, cons, io_text, top, mlef, cap_top=")
    i_pd = src.index("place_density_override(cfg)   # OT_PLACE_DENSITY")
    assert i_cons < i_pd
    assert src.count("place_density_override(cfg)") == 1


def test_explicit_value_wins_over_cons_kit_min():
    """what cons_kit_apply leaves behind (min(kit, util)) is overwritten, even upward"""
    c = ["export PLACE_DENSITY = 0.35"]                      # as written by OT_CONS_KIT=1, OT_CONS_UTIL=0.35
    G.place_density_override(c, {"OT_PLACE_DENSITY": "0.5"})
    assert c == ["export PLACE_DENSITY = 0.5"]


def test_env_config_form_registered_and_normalised():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
    import env_provenance as EP
    f = G.ENV_CONFIG_FORMS["OT_PLACE_DENSITY"]
    assert f.get("norm") == "g"
    forms = {"OT_PLACE_DENSITY": f}
    assert EP.translated("OT_PLACE_DENSITY", "0.30", "export PLACE_DENSITY = 0.3\n", forms) is True     # 0.30 must not false-fail
    assert EP.translated("OT_PLACE_DENSITY", "0.6999999", "export PLACE_DENSITY = 0.7\n", forms) is True
    assert EP.translated("OT_PLACE_DENSITY", "0.35", "export PLACE_DENSITY = 0.5\n", forms) is False     # dropped override is flagged
    assert EP.translated("OT_PLACE_DENSITY", "abc", "export PLACE_DENSITY = 0.5\n", forms) is False
