"""ROOT-SETTLE 12-25: a missing START root settle count is an error on S81 in every tool that used to fall back to a constant
(landing generator, bind annotator, stage emitter, tree resolver); the other dies keep their constant.  2530 is only an
example value here: the number in force always comes from the plan / sidecar or from the option."""
import json
import sys
from pathlib import Path

import pytest

import count_align_bind as CAB
import root_settle as RS
import start_stage_emit as E
import start_tree_resolve as R
from clock_landings import LandingError, Landings
from test_clock_landings import A_BODY, ca_vehicle
from test_start_stage_emit import _bind, _meta, _tree
from test_start_tree_resolve_run import env  # noqa: F401  (fixture)

EXAMPLE = 2530
OTHERS = ["head", "qc", "kv", None]


def _named(plan, die):
    if die:
        plan.setdefault("die", {})["name"] = die
    return plan


def test_resolve_rule():
    for die in ("s81", "S81"):
        with pytest.raises(RS.RootSettleMissing, match="rows_start_settle"):
            RS.resolve(None, die, 64, "t")
        assert RS.resolve(EXAMPLE, die, 64, "t") == EXAMPLE
        assert RS.resolve(0, die, 64, "t") == 0            # an explicit 0 is a value; the emitter's own range check refuses it
    for die in OTHERS:
        assert RS.resolve(None, die, 64, "t") == 64 and RS.resolve(None, die, 88, "t") == 88


def _root_line(die, settle):
    p, t = ca_vehicle()
    _named(p, die)
    if settle is None:
        del t["count_aligned"]["root_settle_cycles"]
    else:
        t["count_aligned"]["root_settle_cycles"] = settle
    return [x for x in Landings(p, t).type_rtl("A", A_BODY).splitlines() if "ot_dp_landing_root" in x][0]


def test_landing_generator():
    with pytest.raises(LandingError, match="no root_settle_cycles"):
        _root_line("s81", None)
    assert f".SETTLE({EXAMPLE})" in _root_line("s81", EXAMPLE)
    for die in OTHERS:
        assert ".SETTLE(64)" in _root_line(die, None)


def test_landing_generator_has_no_other_fallback():
    """the strap and role-strap forms go through the same method"""
    src = Path(sys.modules["clock_landings"].__file__).read_text()
    assert 'get("root_settle_cycles", ' not in src and src.count("self._root_settle(") == 3


def test_stage_emitter():
    v, t = _tree()
    with pytest.raises(E.StageError, match="no root_settle_cycles"):
        E.emit(_bind(), _meta(), v, t, die="s81")
    doc, sv, _, _ = E.emit(dict(_bind(), root_settle_cycles=EXAMPLE), _meta(), v, t, die="s81")
    root = [s for s in doc["stages"] if s["root"]][0]
    assert doc["root_settle"] == EXAMPLE and f"#(.SETTLE({EXAMPLE}))" in sv and E.stage_flops(None, EXAMPLE) == 13
    assert root["settle"] == EXAMPLE
    for die in OTHERS:
        assert E.emit(_bind(), _meta(), v, t, die=die)[0]["root_settle"] == 64


def _emit_cli(tmp_path, monkeypatch, die, extra=()):
    import die_trial
    import schema
    v, t = _tree()
    (tmp_path / "bind.json").write_text(json.dumps(_bind()))
    (tmp_path / "tap_arrivals_TT.json").write_text(json.dumps(_meta()))
    (tmp_path / "ctree.v").write_text(v)
    (tmp_path / "ctree.tcl").write_text(t)
    monkeypatch.setattr(schema, "load", lambda path: _named({}, die))
    monkeypatch.setattr(schema, "Plan", lambda raw, path=None: type("P", (), dict(W=None, H=None))())
    monkeypatch.setattr(die_trial, "SiteMap", lambda P: None)
    E.main(["emit", str(tmp_path / "bind.json"), str(tmp_path), "--ctree", str(tmp_path), "--plan", "plan.json", "--out", str(tmp_path / "o"), *extra])
    return json.loads((tmp_path / "o" / "start_stages.json").read_text())["root_settle"]


def test_stage_emitter_cli_takes_the_die_from_the_plan(tmp_path, monkeypatch):
    with pytest.raises(E.StageError, match="no root_settle_cycles"):
        _emit_cli(tmp_path, monkeypatch, "s81")
    assert _emit_cli(tmp_path, monkeypatch, "s81", ["--root-settle", str(EXAMPLE)]) == EXAMPLE
    assert _emit_cli(tmp_path, monkeypatch, "head") == 64


def test_bind_annotator_cli(tmp_path, capsys):
    """past the settle check main() opens the (absent) plan JSON: that error proves the check let the call through"""
    def run(die, *extra):
        (tmp_path / "plan.json").write_text(json.dumps(_named({}, die)))
        return CAB.main([str(tmp_path / "absent.json"), "--table", "t.json", "--plan-die", str(tmp_path / "plan.json"), "--out", str(tmp_path / "o"), *extra])
    with pytest.raises(SystemExit):
        run("s81")
    assert "no root_settle_cycles" in capsys.readouterr().err
    for die, extra in [("s81", ["--root-settle", str(EXAMPLE)])] + [(d, []) for d in OTHERS]:
        with pytest.raises(FileNotFoundError, match="absent.json"):
            run(die, *extra)


def test_tree_resolver(env, monkeypatch):  # noqa: F811
    import schema
    plain = schema.load
    monkeypatch.setattr(schema, "load", lambda path: _named(plain(path), "s81"))
    with pytest.raises(R.ResolveError, match="no root_settle_cycles"):
        env(root_settle=None)
    rc, rep, doc = env(root_settle=str(EXAMPLE))
    assert rc == 0 and rep["root_settle"] == doc["root_settle"] == EXAMPLE
    monkeypatch.setattr(schema, "load", plain)
    monkeypatch.setattr(R, "SETTLE", 88)
    assert env(root_settle=None)[2]["root_settle"] == 88
