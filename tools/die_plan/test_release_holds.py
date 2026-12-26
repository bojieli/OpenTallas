"""RELEASE-HOLD 12-25: types a release holds back can't be bound for counting; a trial goes on."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind as B
import bind_release as R


@pytest.fixture
def plan(tmp_path, monkeypatch):
    """a released kv plan with two types, one held"""
    for v in ("OT_BIND_TRIAL", "OT_BIND_ONLY_TYPES", "OT_PLAN_GATE_PRE", "OT_TREE_PRECHECK"):
        monkeypatch.delenv(v, raising=False)
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    (tmp_path / "tools/die_plan").mkdir(parents=True)
    (tmp_path / "tools/die_plan/schema.py").write_text("x\n")
    p = tmp_path / "k.json"
    p.write_text(json.dumps({"die": {"name": "kv3"}, "partition_types": {"kv3_a": {}, "kv3_b": {}}}))
    (tmp_path / "ab.json").write_text("{}")
    r = p.with_suffix(".release.json")
    r.write_text(json.dumps(dict(schema_py=sha(tmp_path / "tools/die_plan/schema.py"), plan=sha(p))))
    table = tmp_path / "holds.json"
    table.write_text(json.dumps({"plans": {sha(p): {"plan": "k", "types": {"kv3_b": "tap census"}}}}))
    monkeypatch.setattr(R, "HOLDS", str(table))
    monkeypatch.setattr(B.E, "REPO", tmp_path)
    return argparse.Namespace(plan=str(p), asbuilt=str(tmp_path / "ab.json"), out=str(tmp_path / "out"), trial=False, release_sha=sha(r))


@pytest.mark.parametrize("types,rc", [("kv3_a", 0), ("kv3_b", 2), ("kv3_a,kv3_b", 2), ("kv3_*", 2), ("^kv3_b$", 2), ("kv3_a,made_at_bind", 0), ("kv3_b,made_at_bind", 2), ("", 2)])
def test_a_counting_bind_stops_on_a_held_type(plan, monkeypatch, capsys, types, rc):
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", types)
    assert B._bind_release(plan) == rc
    assert ("STOP RELEASE-HOLD kv3_b: tap census" in capsys.readouterr().out) == (rc == 2)
    assert json.loads((Path(plan.out) / R.RECORD).read_text())["verdict"] == ("STOP" if rc else "RELEASED")


def test_a_trial_is_told_and_goes_on(plan, monkeypatch, capsys):
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", "kv3_b")
    plan.trial = True
    assert B._bind_release(plan) == 0
    assert "LIST RELEASE-HOLD kv3_b: tap census" in capsys.readouterr().out


def test_another_plan_is_not_held(plan, monkeypatch):
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", "kv3_b")
    Path(R.HOLDS).write_text(json.dumps({"plans": {"0" * 64: {"types": {"kv3_b": "x"}}}}))
    assert B._bind_release(plan) == 0


def test_a_broken_table_stops(plan, monkeypatch, capsys):
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", "kv3_a")
    Path(R.HOLDS).write_text("{")
    assert B._bind_release(plan) == 2 and "can't be read" in capsys.readouterr().out


def test_the_table_in_the_tree():
    d = json.loads((Path(__file__).resolve().parent / "release_holds.json").read_text())
    for sha, x in d["plans"].items():
        assert re.fullmatch(r"[0-9a-f]{64}", sha) and x["plan"]
        assert x["types"] and all(isinstance(v, str) and v.strip() for v in x["types"].values())
