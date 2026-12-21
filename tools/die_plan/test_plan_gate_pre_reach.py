import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adv_c2_reach as A
import plan_gate_pre as G


def fixture(distance, rev=0, name="branch"):
    stages = [{"xy_um": [0, 0]}, {"xy_um": [200, distance - 200]}]
    return {"rev": rev, "clock": {"landing_reader_start": {"branches": {name: {"stages": stages}}}}}


@pytest.mark.parametrize("old,new,status", [
    (None, 470, "FAIL"), (470, 470, "LISTED"), (470, 480, "FAIL"), (470, 454, "LISTED"),
    (None, 405, "clean"), (None, 405.1, "FAIL"), (405.1, 405.11, "FAIL")])
def test_gate(tmp_path, monkeypatch, capsys, old, new, status):
    monkeypatch.setenv("OT_PRE_RECORD", "off")
    monkeypatch.setenv("OT_PRE_RESET_PREWARM", "0")
    args = ["check", "--tree", str(tmp_path), "--tier", "block"]
    for c in G.CLASSES:
        args.extend(["--skip", c])
    for option, value, rev in [("--baseline-plan", old, 0), ("--plan", new, 1)]:
        path = tmp_path / option
        types = {"unchanged": fixture(800)}
        if value is not None:
            types["changed"] = fixture(value, rev)
        path.write_text(json.dumps({"partition_types": types}))
        args.extend([option, str(path)])
    rc = G.main(args)
    log = capsys.readouterr().out
    assert "LIST ADV-C2-REACH checked 1 changed types" in log, log
    assert "unchanged " not in log
    assert ("FAIL ADV-C2-REACH changed branch 0->1" in log) == (status == "FAIL")
    assert ("LIST ADV-C2-REACH LISTED changed" in log) == (status == "LISTED")
    assert rc == int(status == "FAIL"), log


def test_identity_and_scope():
    new = {"partition_types": {"a": fixture(480), "b": fixture(900)}}
    old = {"partition_types": {"a": fixture(500, name="other")}}
    result = A.reader_gate(new, old, {"a"})
    assert len(result) == 2 and result[0].startswith("FAIL ADV-C2-REACH a branch")
    assert "base=new" in result[0]


def test_tx_hop_and_nonfinite():
    t = {"clock": {"landing_reader_start": {"origin_rect_um": [0, 0, 2, 2]}},
         "relay_sites": {"u_cland_rstart_tx_p2/q": [201, 301]},
         "pins": [{"name": "cland_rstart_out", "xy_um": [201, 601]}]}
    assert list(A.reader_hops(t)) == [(("cland_rstart_tx", "origin", "p2"), 500),
                                      (("cland_rstart_tx", "p2", "out"), 300)]
    with pytest.raises(ValueError):
        A.reader_gate({"partition_types": {"x": fixture(float("nan"))}})


def test_incremental_remap_base(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("OT_PRE_RECORD", "off")
    monkeypatch.setenv("OT_PRE_RESET_PREWARM", "0")
    plan = tmp_path / "plan.json"
    base = tmp_path / "base.json"
    for path, distance in ((plan, 470), (base, 460)):
        path.write_text(json.dumps({"partition_types": {"changed": fixture(distance)}}))
    args = ["check", "--tree", str(tmp_path), "--plan", str(plan), "--tier", "block"]
    for c in G.CLASSES:
        args.extend(["--skip", c])
    monkeypatch.setenv("OT_PLAN_REMAP_BASE", str(base))
    assert G.main(args + ["--remap-base", str(plan)]) == 0
    assert "ADV-C2-REACH checked 0 changed types" in capsys.readouterr().out
    assert G.main(args) == 1
    assert "base=460.000000000" in capsys.readouterr().out
    assert G.main(args + ["--remap-base", str(plan), "--baseline-plan", str(base)]) == 1
    assert "base=460.000000000" in capsys.readouterr().out


def test_implicit_identical_bind_base(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("OT_PLAN_REMAP_BASE", raising=False)
    monkeypatch.setenv("OT_PRE_RECORD", "off")
    monkeypatch.setenv("OT_PRE_RESET_PREWARM", "0")
    plan = tmp_path / "plan.json"
    base = tmp_path / "old.json"
    plan.write_text(json.dumps({"partition_types": {"a": fixture(470)}}))
    base.write_bytes(plan.read_bytes())
    bind = tmp_path / "bind_of_record"
    bind.mkdir()
    (bind / "provenance_bind.json").write_text(json.dumps({"provenance": {"plan": str(base)}}))
    args = ["check", "--tree", str(tmp_path), "--plan", str(plan), "--tier", "block"]
    for c in G.CLASSES:
        args.extend(["--skip", c])
    assert G.remap_base(plan)[0] is None
    assert G.main(args) == 0
    assert "ADV-C2-REACH checked 0 changed types" in capsys.readouterr().out
    base.write_text(json.dumps({"partition_types": {"a": fixture(460)}}))
    assert G.main(args) == 1
    assert "base=460.000000000" in capsys.readouterr().out


# ---- #414 plan_gate_pre: a crash of the reader gate must not let the plan through (the fail-closed `except Exception` was inert)
def _check_args(tmp_path, plan_value, baseline_value=None):
    args = ["check", "--tree", str(tmp_path), "--tier", "block"]
    for c in G.CLASSES:
        args.extend(["--skip", c])
    for option, value in (("--baseline-plan", 460 if baseline_value is None else baseline_value), ("--plan", plan_value)):
        path = tmp_path / option.strip("-")
        path.write_text(json.dumps({"partition_types": {"t": fixture(value)}}))
        args.extend([option, str(path)])
    return args


def test_a_crashing_reader_gate_fails_closed(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("OT_PRE_RECORD", "off")
    monkeypatch.setenv("OT_PRE_RESET_PREWARM", "0")
    args = _check_args(tmp_path, 470)

    def boom(*a, **k):
        raise RuntimeError("gate exploded")

    monkeypatch.setattr(A, "reader_gate", boom)
    rc = G.main(args)
    log = capsys.readouterr().out
    assert "FAIL ADV-C2-REACH-UNCHECKED RuntimeError: gate exploded" in log, log
    assert rc == 1, log


def test_non_finite_hop_in_the_plan_is_unchecked_fail_not_a_pass(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("OT_PRE_RECORD", "off")
    monkeypatch.setenv("OT_PRE_RESET_PREWARM", "0")
    rc = G.main(_check_args(tmp_path, float("nan")))
    log = capsys.readouterr().out
    assert "FAIL ADV-C2-REACH-UNCHECKED" in log and rc == 1, log


def test_non_finite_hop_in_the_baseline_is_unchecked_fail_not_a_pass(tmp_path, monkeypatch, capsys):
    """adv_c2_reach: a NaN baseline hop makes `distance > was` False, which would read as LISTED (no FAIL); it must raise and fail closed"""
    monkeypatch.setenv("OT_PRE_RECORD", "off")
    monkeypatch.setenv("OT_PRE_RESET_PREWARM", "0")
    rc = G.main(_check_args(tmp_path, 470, baseline_value=float("nan")))
    log = capsys.readouterr().out
    assert "FAIL ADV-C2-REACH-UNCHECKED ValueError" in log and "non-finite reader-start hop" in log and rc == 1, log
