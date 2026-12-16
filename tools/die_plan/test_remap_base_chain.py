"""REMAP-BASE-CHAIN-1216: a plan with a tap_rebind receipt chain takes the chain's root as the default remap base, not bind_of_record."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plan_gate_pre as G  # noqa: E402
import test_tap_rebind as T  # noqa: E402


def _tree(tmp_path):
    """C5 (renumbered taps) derived plan P7 in a dir whose bind_of_record names the older plan_c (original taps)"""
    d = tmp_path / "por"
    (d / "bind_of_record").mkdir(parents=True)
    plan_c = T._write(tmp_path / "plan_c.json", T._plan(T.BASE_TAPS))
    (d / "bind_of_record" / "provenance_bind.json").write_text(json.dumps({"provenance": {"plan": str(plan_c)}}))
    c5 = T._write(tmp_path / "plan_row_C5.json", T._plan(T.RENUM_TAPS))
    p7 = T._write(d / "p7.json", dict(T._plan(T.RENUM_TAPS), note_p7=1))
    T._receipt(p7, c5)
    return d, plan_c, c5, p7


def _clean_env(monkeypatch):
    monkeypatch.delenv("OT_PLAN_REMAP_BASE", raising=False)


def test_chain_root_beats_bind_of_record_and_no_false_rebinds(tmp_path, monkeypatch):
    _clean_env(monkeypatch)
    d, plan_c, c5, p7 = _tree(tmp_path)
    base, how = G.remap_base(str(p7))
    assert base == str(c5) and "receipt chain root" in how and "verified" in how
    assert T._fails(T._gate(tmp_path, p7, base, monkeypatch)) == []
    # what the old default did: judged against plan_c, the C5-vs-plan_c difference is reported as rebinds
    assert len(T._fails(T._gate(tmp_path, p7, plan_c, monkeypatch))) >= 1


def test_explicit_flag_and_env_override_the_chain(tmp_path, monkeypatch):
    _clean_env(monkeypatch)
    d, plan_c, c5, p7 = _tree(tmp_path)
    assert G.remap_base(str(p7), explicit=str(plan_c)) == (str(plan_c), "--remap-base")
    assert G.remap_base(str(p7), baseline=str(plan_c)) == (str(plan_c), "--baseline-plan")
    monkeypatch.setenv("OT_PLAN_REMAP_BASE", str(plan_c))
    assert G.remap_base(str(p7)) == (str(plan_c), "$OT_PLAN_REMAP_BASE")


def test_missing_chain_root_fails_closed(tmp_path, monkeypatch):
    _clean_env(monkeypatch)
    d, plan_c, c5, p7 = _tree(tmp_path)
    c5.unlink()
    base, how = G.remap_base(str(p7))
    assert base is None and how.startswith("FAIL REMAP-BASE-CHAIN") and "missing" in how    # not bind_of_record's plan_c
    assert G.remap_base(str(p7), explicit=str(plan_c))[0] == str(plan_c)                     # an explicit base still wins


def test_root_sha_mismatch_fails_closed(tmp_path, monkeypatch):
    _clean_env(monkeypatch)
    d, plan_c, c5, p7 = _tree(tmp_path)
    T._write(c5, dict(T._plan(T.RENUM_TAPS), edited_after_receipt=1))
    base, how = G.remap_base(str(p7))
    assert base is None and how.startswith("FAIL REMAP-BASE-CHAIN") and "sha256" in how


def test_plan_without_receipt_keeps_bind_of_record(tmp_path, monkeypatch):
    _clean_env(monkeypatch)
    d, plan_c, c5, p7 = _tree(tmp_path)
    Path(str(p7) + ".receipt.json").unlink()
    assert G.remap_base(str(p7)) == (str(plan_c), "bind_of_record/provenance_bind.json")


def test_bind_resolver_uses_the_chain(tmp_path, monkeypatch):
    _clean_env(monkeypatch)
    import bind
    d, plan_c, c5, p7 = _tree(tmp_path)
    a = type("A", (), {"plan": str(p7), "out": str(tmp_path / "out")})()
    assert bind._prev_bind_plan(a) == str(c5)
    assert not any(x.startswith("FAIL REMAP-BASE-CHAIN") for x in bind._landremap_prev(a, G))
    c5.unlink()
    assert bind._landremap_prev(a, G)[0].startswith("FAIL REMAP-BASE-CHAIN")
