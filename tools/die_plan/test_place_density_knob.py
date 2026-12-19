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
