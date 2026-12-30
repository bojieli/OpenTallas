"""VIEWSHA-SCOPE (COORD 12-30, option C): an unscoped bind of a release judges VIEWSHA on its bind_types.  Planted controls: a stale view on
a listed type still FAILS; one outside is listed, not passed as signed; kit-rtl refuses every type outside the list."""
import argparse
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind as B  # noqa: E402
import plan_gate_pre as PG  # noqa: E402
import signed_view_gate as G  # noqa: E402
from test_signed_view_gate import GOOD, SIGNED, TABLE, _env, _world  # noqa: E402,F401


def _two(tmp_path):
    """type t_in on the signed view of module m, type t_out on a stale view of module n"""
    views = dict(GOOD, **{"n.lef": b"old n", "n_tt.lib": b"lib signed"})
    plan, pp = _world(tmp_path, views, {"m": SIGNED["m"], "n": SIGNED["m"]}, types=("t_in",))
    plan["partition_types"]["t_out"] = {"hard_cores": [{"inst": "u", "module": "n", "lef": "v/n.lef", "lib": "v/n_tt.lib"}]}
    pp.write_text(json.dumps(plan))
    return plan, pp


def _run(tmp_path, plan, listed):
    return PG.viewsha_release_scope(G.findings, plan, str(tmp_path), tmp_path / "plan.json", listed)


def _f(lines):
    return [x for x in lines if x.startswith("FAIL ")]


def test_out_of_scope_stale_is_listed_not_failed(tmp_path):
    plan, _ = _two(tmp_path)
    out = _run(tmp_path, plan, ["t_in"])
    assert not _f(out)
    w = [x for x in out if x.startswith("WARN VIEWSHA-OUT-OF-SCOPE ")]
    assert len(w) == 1 and "VIEWSHA-STALE .lef of core module n" in w[0] and "t_out" in w[0]
    assert any(x.startswith("LIST VIEWSHA-SCOPE judged 1 of 2 types") and "VIEWSHA-STALE 1" in x for x in out)


def test_in_scope_mismatch_still_fails(tmp_path):
    plan, _ = _two(tmp_path)
    f = _f(_run(tmp_path, plan, ["t_out"]))
    assert len(f) == 1 and f[0].startswith("FAIL VIEWSHA-STALE .lef of core module n")
    (tmp_path / "v" / "m.lef").write_bytes(b"old build")
    assert any("core module m" in x for x in _f(_run(tmp_path, plan, ["t_in"])))


def test_unknown_listed_name_scopes_nothing_out(tmp_path):
    plan, _ = _two(tmp_path)
    f = _f(_run(tmp_path, plan, ["t_in", "nope"]))
    assert f[0].startswith("FAIL VIEWSHA-SCOPE") and any("core module n" in x for x in f)


def test_missing_table_still_fails(tmp_path):
    plan, _ = _two(tmp_path)
    (tmp_path / TABLE).unlink()
    assert _f(_run(tmp_path, plan, ["t_in"]))[0].startswith("FAIL VIEWSHA-NOSIGNED")


def test_check_viewsha_uses_scope_only_when_set(tmp_path, monkeypatch):
    plan, pp = _two(tmp_path)
    monkeypatch.setattr(PG, "_SCOPE", None)
    monkeypatch.setattr(PG, "_VIEWSHA_SCOPE", None)
    assert _f(PG.check_viewsha(str(tmp_path), str(pp)))
    monkeypatch.setattr(PG, "_VIEWSHA_SCOPE", ["t_in"])
    assert not _f(PG.check_viewsha(str(tmp_path), str(pp)))


def _args(tmp_path, pp):
    return argparse.Namespace(plan=str(pp), out=str(tmp_path / "out"))


def test_bind_scope_needs_release_list_and_full_bind(tmp_path, monkeypatch):
    _, pp = _two(tmp_path)
    monkeypatch.delenv("OT_BIND_ONLY_TYPES", raising=False)
    a = _args(tmp_path, pp)
    (tmp_path / "plan.bind_types.txt").write_text("# header\nt_in\n")
    assert B._viewsha_release_scope(a) is None                      # not a release
    (tmp_path / "plan.release.json").write_text("{}")
    assert B._viewsha_release_scope(a)[0] == ["t_in"]
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", "t_in")
    assert B._viewsha_release_scope(a) is None                      # a probe keeps its own scope
    monkeypatch.delenv("OT_BIND_ONLY_TYPES")
    (tmp_path / "plan.bind_types.txt").write_text("# nothing\n")
    assert B._viewsha_release_scope(a) is None


def test_note_records_scope_and_kit_refuses_outside(tmp_path, monkeypatch):
    plan, pp = _two(tmp_path)
    monkeypatch.delenv("OT_BIND_ONLY_TYPES", raising=False)
    a = _args(tmp_path, pp)
    (tmp_path / "plan.release.json").write_text("{}")
    (tmp_path / "plan.bind_types.txt").write_text("t_in\n")
    B._viewsha_scope_note(a)
    doc = json.loads((tmp_path / "out" / B.VIEWSHA_SCOPE_NOTE).read_text())
    assert doc["types"] == ["t_in"] and doc["state"] == "pending"
    B._viewsha_scope_note(a, _run(tmp_path, plan, ["t_in"]))
    doc = json.loads((tmp_path / "out" / B.VIEWSHA_SCOPE_NOTE).read_text())
    assert doc["state"] == "judged" and doc["out_of_scope_count"] == 1
    assert B._viewsha_scope_refusal(tmp_path / "out", "t_in") is None
    assert "outside the release bind_types" in B._viewsha_scope_refusal(tmp_path / "out", "t_out")
    # split variants follow their type; a key that is not a variant of tn is judged by its own name
    assert B._viewsha_scope_refusal(tmp_path / "out", "t_in", "t_in__v3") is None
    assert "outside" in B._viewsha_scope_refusal(tmp_path / "out", "t_out", "t_out__v0")
    assert "outside" in B._viewsha_scope_refusal(tmp_path / "out", "t_in", "t_out")
    assert "outside" in B._viewsha_scope_refusal(tmp_path / "out", "t_in", "t_in__vx")
    (tmp_path / "out" / B.VIEWSHA_SCOPE_NOTE).write_text("{")
    assert "unreadable" in B._viewsha_scope_refusal(tmp_path / "out", "t_in")
    (tmp_path / "plan.bind_types.txt").unlink()
    B._viewsha_scope_note(a)                                        # a bind that judges every type removes the note
    assert B._viewsha_scope_refusal(tmp_path / "out", "t_out") is None
