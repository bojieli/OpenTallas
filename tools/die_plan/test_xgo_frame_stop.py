"""XGO-FRAME 12-26 (COORD): a column type with a torn x word is stopped in bind --types, in kit-rtl and in bindfresh; every other type is not looked at."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind  # noqa: E402
import test_bindfresh_onetype as BF  # noqa: E402
import xgo_frame_check as X  # noqa: E402
from test_xgo_frame_check import P, ROOT  # noqa: E402

T = {(p["name"][1:6], int(p["name"][-1])): p["type"] for p in P["partitions"]}
GOOD, DATED, TORN = T["E2_p4", 1], T["W2_p6", 1], T["E3_p6", 2]


@pytest.fixture(autouse=True)
def clean(monkeypatch):
    for k in ("OT_XGO_BF", "OT_BIND_TRIAL", "OT_BIND_ONLY_TYPES"):
        monkeypatch.delenv(k, raising=False)


def test_torn_stops_dated_and_equal_go_on_and_the_dates_are_kept(tmp_path, capsys):
    assert X.build_gate(P, ROOT, [GOOD], tmp_path / "g") == [] and X.build_gate(P, ROOT, [DATED], tmp_path / "d") == []
    got = X.build_gate(P, ROOT, [TORN], tmp_path / "t")
    assert got and all("TORN" in e for e in got)
    rows = [r.split("\t") for r in (tmp_path / "d/xgo_dates.tsv").read_text().splitlines()]
    assert rows[0][3:5] == ["verdict", "x_minus_go"] and {r[4] for r in rows[1:] if r[3] == "DATED"} == {"+1", "+2", "-1"}
    assert "XGO-FRAME E3_p6:FAIL" in capsys.readouterr().out


def test_a_date_no_programme_can_use_stops(tmp_path):
    p = json.loads(json.dumps(P))
    p["partition_types"][GOOD].setdefault("relay_depth", []).append(dict(inst="u_s6", port="lc", D=2, side="sink"))
    got = X.build_gate(p, ROOT, [GOOD], tmp_path / "r", env={})
    assert got and any("r1.u_e6 RANGE: x minus go [-2]" in e for e in got), got


def test_other_types_are_not_looked_at(tmp_path):
    assert X.build_gate(None, ROOT, ["ot_s81sl_leaf__t11", "sle_su_c"], tmp_path / "n") == [] and not (tmp_path / "n").exists()


def test_a_column_in_no_frame_stops_beside_a_good_one():
    assert "type in no frame" in X.build_gate(P, ROOT, [GOOD, "col_h9_r9__x"])[0]


def test_a_trial_is_told_only(capsys):
    assert X.build_gate(P, ROOT, [TORN], trial=True) == [] and "TRIAL, would stop: XGO-FRAME E3_p6" in capsys.readouterr().out


def test_bf_elements_are_a_setting(monkeypatch):
    seen = []
    real = X.verdict
    monkeypatch.setattr(X, "verdict", lambda r, strict=False, bf=False: seen.append(bf) or real(r, strict, bf))
    X.build_gate(P, ROOT, [GOOD], env={})
    assert set(seen) == {False}
    seen.clear()
    X.build_gate(P, ROOT, [GOOD], env={"OT_XGO_BF": "1"})
    assert set(seen) == {True}
    assert "must be 0 or 1" in X.build_gate(P, ROOT, [GOOD], env={"OT_XGO_BF": "yes"})[0]


@pytest.fixture
def plan(tmp_path, monkeypatch):
    f = tmp_path / "plan.json"
    f.write_text(json.dumps(dict(P, die=dict(name="x"), asbuilt=dict(base=str(ROOT)))))
    monkeypatch.setattr(bind, "_seal_gate", lambda *a: 4)            # the step right behind the stop: rc 4 = the stop let the bind pass
    return f


@pytest.mark.parametrize("sel", ["{}", "^{}$", "ot_a,{}", "col_h9_r2__*"])
def test_bind_stops_before_the_long_read(plan, tmp_path, monkeypatch, sel):
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", sel.format(TORN))
    with pytest.raises(bind.BindError, match="XGO-FRAME .*E3_p6"):
        bind.cmd_bind(SimpleNamespace(plan=str(plan), out=str(tmp_path / "o")))
    monkeypatch.setenv("OT_BIND_TRIAL", "1")
    assert bind.cmd_bind(SimpleNamespace(plan=str(plan), out=str(tmp_path / "o"))) == 4


@pytest.mark.parametrize("sel", ["", GOOD, "ot_s81sl_leaf__t11"])
def test_bind_goes_on(plan, tmp_path, monkeypatch, sel):
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", sel)
    assert bind.cmd_bind(SimpleNamespace(plan=str(plan), out=str(tmp_path / "o"))) == 4


@pytest.mark.parametrize("tn,stops", [(TORN, True), (GOOD, False)])
def test_kit_rtl_stops(plan, tmp_path, tn, stops):
    out = tmp_path / "o"
    (out / "rtl").mkdir(parents=True)
    (out / "bind_report.json").write_text(json.dumps(dict(n_errors=0, types={tn: dict(module="m_not_written")})))
    a = SimpleNamespace(plan=str(plan), out=str(out), type=tn, variant=None, kit=str(tmp_path / "kit"), asbuilt=None, src_tree=None, instance=None)
    with pytest.raises(bind.BindError if stops else FileNotFoundError, match="XGO-FRAME" if stops else "m_not_written"):
        bind.cmd_kit_rtl(a)
    assert (tmp_path / "kit/xgo_dates.tsv").is_file()


def fresh(tmp_path, tn, one_type, plan=None, others=()):
    """bindfresh on a small bind; -> (last line, all output)"""
    import subprocess
    B = tmp_path / "bound"
    (B / "rtl").mkdir(parents=True, exist_ok=True)
    po = dict(requested=[tn], emitted=[tn], skipped=3, of=4) if one_type else None
    (B / "bind_report.json").write_text(json.dumps(dict(proof=dict(unbound=0, undriven=0), types={t: dict(module="m") for t in (tn, *others)}, files=["m.sv"], probe_only=po)))
    (B / "rtl/m.sv").write_text("module m; endmodule\n")
    (B / "BIND_PROBE_ONLY.json").write_text(json.dumps(po)) if one_type else (B / "BIND_PROBE_ONLY.json").unlink(missing_ok=True)
    (B / "asbuilt_sources.json").write_text("{}")
    (tmp_path / "plan.json").write_text(json.dumps(P))
    (B / "provenance_bind.json").write_text(json.dumps(dict(provenance=dict(plan=plan or str(tmp_path / "plan.json")))))
    p = subprocess.run([sys.executable, "-W", "ignore", "-I", BF.TOOL, str(B), str(ROOT)], capture_output=True, text=True, cwd=tmp_path)
    return p.stdout.splitlines()[-1], p.stdout + p.stderr


@pytest.mark.parametrize("tn,stops", [(TORN, True), (GOOD, False), (GOOD + "__v2", False)])
def test_bindfresh_stops_the_bind_made_for_the_column(tmp_path, tn, stops):
    last, out = fresh(tmp_path, tn, True)
    assert ("XGO-FRAME E3_p6" in last) == stops and "not judged" not in last and ("XGO-FRAME E2_p4:PASS" in out) != stops, out
    last, out = fresh(tmp_path, tn, True, plan="/nowhere.json")
    assert "columns not judged" in last


def test_bindfresh_only_warns_in_a_whole_die_bind(tmp_path):
    last, out = fresh(tmp_path, "ot_s81sl_leaf__t11", False, others=(TORN,))
    assert "XGO-FRAME" not in last and "BIND_FRESH WARN" in out and "XGO-FRAME E3_p6" in out, out
    last, out = fresh(tmp_path, "ot_s81sl_leaf__t11", False, others=(TORN,), plan="/nowhere.json")
    assert "XGO-FRAME" not in last and "columns not judged" in out


def test_bindfresh_reads_a_relative_plan_in_the_tree(tmp_path):
    import os
    last, out = fresh(tmp_path, GOOD, True, plan=os.path.relpath(tmp_path / "plan.json", ROOT))
    assert "not judged" not in out and "XGO-FRAME E2_p4:PASS" in out, out


def test_bf_findings_are_warnings_with_frame_column_and_element(capsys):
    assert X.build_gate(P, ROOT, [GOOD], env={}) == []
    out = capsys.readouterr().out
    assert "XGO-FRAME WARN E2_p4 " + T["E2_p4", 2] + " r2.u_e15 BF-TORN" in out
    got = X.build_gate(P, ROOT, [GOOD], env={"OT_XGO_BF": "1"})
    assert got and all("BF-" in e for e in got) and "XGO-FRAME WARN" not in capsys.readouterr().out


def test_a_plan_row_on_a_port_the_module_does_not_have():
    p = json.loads(json.dumps(P))
    p["partition_types"][T["E2_p4", 0]]["relay_depth"].append(dict(inst="u_t0", port="xaj", D=1))
    got = X.build_gate(p, ROOT, [T["E2_p4", 0]], env={})
    assert len(got) == 1 and "UNKNOWN" in got[0] and "plan row on port xaj" in got[0], got
