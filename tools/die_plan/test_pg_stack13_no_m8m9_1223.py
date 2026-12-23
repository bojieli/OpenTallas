#!/usr/bin/env python3
"""DIE-HEAD 12-23: a stack-13 die (layer_budget.die_layers M12/M13) has no die M8/M9 power straps (die_stack13_grt.py deletes
every die M8/M9 obstruction, die_pg_stack13.py writes only M12/M13 + the supply pins' pad stacks).  The PG model must not draw
them: die_infra.pg_grid / pg_rects, die_trial.pg_stripes / die_m8_stripes / psm_pdn_tcl, pg_regions.regions / pdn_tcl /
core_stripes_tcl.  Every other die is byte-identical.

  python3 -m pytest tools/die_plan/test_pg_stack13_no_m8m9_1223.py"""
import copy
import gzip
import json
import pytest
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_infra as DI  # noqa: E402
import die_trial as DT  # noqa: E402
import pg_regions as PR  # noqa: E402
import test_pg_domains as TPD  # noqa: E402

STACK13 = {"die_layers": ["M12", "M13"]}
PADS = [{"inst": "lk_EN0", "master": "ot_s81hd_serdes", "net": "VDD", "layer": L, "um": [100.0, 100.0, 100.2, 100.5]} for L in ("M8", "M9", "M10", "M11")]


def plan(stack13, domains):
    P = TPD.synth()
    P.layers = dict(P.layers, M7={"dir": "V", "pitch_um": 0.064})
    if not domains:
        P.die["pg"].pop("domains")
    if stack13:
        P.die["layer_budget"] = copy.deepcopy(STACK13)
    return P


def snap(P):
    g = DI.pg_grid(P)
    return json.dumps([g, DI.pg_rects(P, g), DT.pg_stripes(P), DT.die_m8_stripes(P), DT.psm_pdn_tcl(P),
                       PR.core_stripes_tcl(dict(P.die, outline_um=[P.W, P.H]), "{top}")], sort_keys=True)


def test_kit_switch_fires_on_a_plan_whose_die_layers_say_m8_m9(tmp_path, monkeypatch):
    """the HEAD plan: layer_budget.die_layers [M8, M9] (is_stack13_die False) but the flow is stack-13: $OT_DIE_PG_MODEL=stack13 does only the PG part"""
    P = plan(False, True)
    P.die["layer_budget"] = {"die_layers": ["M8", "M9"]}
    before = snap(P)
    assert any(r["layer"] == "M8" for r in DI.pg_grid(P))
    monkeypatch.setenv(PR.PG_MODEL_ENV, "stack13")
    assert DI.pg_grid(P) == [] and DT.die_m8_stripes(P) == [] and DT.pg_stripes(P) == []
    with pytest.raises(FileNotFoundError):                       # switch on, no pads file: an error, not silence
        DI.pg_rects(P, DI.pg_grid(P))
    monkeypatch.setenv(DI.PG_PADS_ENV, str(tmp_path / "missing.json"))
    with pytest.raises(FileNotFoundError):
        DI.pg_rects(P, DI.pg_grid(P))
    f = tmp_path / "pads.json"
    f.write_text(json.dumps(PADS))
    monkeypatch.setenv(DI.PG_PADS_ENV, str(f))
    assert len(DI.pg_rects(P, DI.pg_grid(P))) == 4
    monkeypatch.setenv(PR.PG_MODEL_ENV, "")
    monkeypatch.delenv(DI.PG_PADS_ENV)
    assert snap(P) == before                                      # switch off again: byte-equal to today


def test_other_dies_are_unchanged(monkeypatch):
    monkeypatch.setenv(DI.PG_PADS_ENV, "/nonexistent/never-read")        # a pads file is ignored for a non stack-13 die
    for dom in (False, True):
        P = plan(False, dom)
        g = DI.pg_grid(P)
        assert any(r["layer"] == "M8" for r in g) and any(r[1] == "M8" for r in DI.pg_rects(P, g))
        assert DT.die_m8_stripes(P) and "add_pdn_stripe -grid" in DT.psm_pdn_tcl(P)
        assert snap(P) == snap(plan(False, dom))


def test_stack13_has_no_m8_m9_stripes_and_empty_grid_does_not_fall_back():
    for dom in (False, True):
        P = plan(True, dom)
        g = DI.pg_grid(P)
        assert g == [] and DI.pg_rects(P, g, pads=[]) == []        # (pads=[] given: no file read)                  # empty stays empty (no default grid)
        assert DT.pg_stripes(P) == [] and DT.die_m8_stripes(P) == []
        t = DT.psm_pdn_tcl(P)
        assert "-layer M8" not in t and "-layer M9" not in t and "add_pdn_stripe" not in t and "M8" not in t and "M9" not in t
        assert PR.core_stripes_tcl(dict(P.die, outline_um=[P.W, P.H]), "{top}") == []


def test_stack13_pad_stacks_are_returned_as_rects(tmp_path, monkeypatch):
    f = tmp_path / "pads.json.gz"
    f.write_bytes(gzip.compress(json.dumps(PADS).encode()))
    P = plan(True, False)
    want = [("VDD", L, 100.0, 100.0, 100.2, 100.5) for L in ("M8", "M9", "M10", "M11")]
    assert DI.pg_rects(P, DI.pg_grid(P), pads=DI.pg_pads(P, str(f))) == want
    monkeypatch.setenv(DI.PG_PADS_ENV, str(f))
    assert DI.pg_rects(P, DI.pg_grid(P)) == want                           # every consumer that calls pg_rects(P, grid)
    monkeypatch.delenv(DI.PG_PADS_ENV)
    with pytest.raises(FileNotFoundError):
        DI.pg_rects(P, DI.pg_grid(P))                                      # stack-13 die, no file: an error
    g = tmp_path / "pads.json"
    g.write_text(json.dumps(PADS))                                         # plain json too
    assert DI.pg_pads(P, str(g)) == want
