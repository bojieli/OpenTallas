"""GATE-WARN 12-25 (COORD): a kit made with OT_PLAN_GATE_PRE=warn is always marked and never exported: bind OUT -> kit_rtl.json -> kit -> export scan"""
import json
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "autopilot"))
import auto_export as A  # noqa: E402
import bind  # noqa: E402
import schema as S  # noqa: E402
import signoff as SO  # noqa: E402
import svc_arrival_check as C  # noqa: E402
from test_bind_plan_gate_pre import NS, fake  # noqa: E402,F401
from test_kit_library_wire import bound, kit, needs_yosys  # noqa: E402,F401
from test_torn_word_kit_marker import _phys  # noqa: E402

SHA = "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"          # of the plan file "{}"
LINE = C.gate_warn_line(SHA)


@pytest.fixture
def gate(fake, monkeypatch):  # noqa: F811
    """bind's own start of the gate (the pytest guard is out of the way), with a finding in the plan"""
    mod, _calls, plan, out = fake
    mod.findings = ["FAIL ROWS-X something"]
    monkeypatch.setenv("OT_PLAN_GATE_PRE_SERIAL", "1")

    def go(mode, cmd="bind", findings=None):
        mod.findings = ["FAIL ROWS-X something"] if findings is None else findings
        with monkeypatch.context() as m:
            m.delenv("PYTEST_CURRENT_TEST", raising=False)
            m.setenv("OT_PLAN_GATE_PRE", mode) if mode else m.delenv("OT_PLAN_GATE_PRE", raising=False)
            return bind._pg_run(NS(plan, out, cmd=cmd))
    go.out = out
    return go


def test_a_warn_bind_leaves_its_record_even_without_a_finding(gate):
    for findings in (None, []):
        assert gate("warn", findings=findings) == 0
        d = C.bind_do_not_count(gate.out)
        assert d["do_not_count"] is True and d["flag"] == "OT_PLAN_GATE_PRE=warn" and d["findings"] == [LINE]
        assert d["plan_sha256"] == SHA and "only warned" in LINE and "never export" in LINE


def test_the_record_is_there_before_the_gate_runs(gate, monkeypatch):
    """kits can be made while the bind and its gate still run"""
    seen = []
    monkeypatch.setattr(bind, "_plan_gate_pre", lambda a: seen.append(C.bind_do_not_count(a.out)) or 0)
    gate("warn")
    assert seen[0]["findings"] == [LINE]


def test_only_a_refusing_bind_takes_the_record_away(gate):
    assert gate(None, findings=[]) == 0 and not C.bind_do_not_count(gate.out)
    gate("warn", cmd="elab")
    (gate.out / "plan_gate_pre.json").unlink()                                      # the passing stamp of the line above
    assert gate(None) == 2 and not C.bind_do_not_count(gate.out)                   # refused: these outputs are no bind at all
    gate("warn", cmd="elab")
    for mode, cmd in ((None, "elab"), ("off", "bind"), ("off", "all")):
        gate(mode, cmd=cmd, findings=[])
        assert C.bind_do_not_count(gate.out), (mode, cmd)
    assert gate(None, cmd="all", findings=[]) == 0 and not C.bind_do_not_count(gate.out)


@needs_yosys
def test_kit_rtl_reads_it_without_the_variable(bound, tmp_path, monkeypatch):  # noqa: F811
    monkeypatch.delenv("OT_PLAN_GATE_PRE", raising=False)
    plan = tmp_path / "p.json"
    plan.write_text("{}")
    try:
        C.note_gate_mode(bound[1], plan, "bind", "warn")
        assert kit(bound, tmp_path / "k") == 0
        assert json.loads((tmp_path / "k" / "kit_rtl.json").read_text())["do_not_count"]["findings"] == [LINE]
    finally:
        (bound[1] / C.GATE_WARN_MARKER).unlink(missing_ok=True)


def record(kit, so):
    so.parent.mkdir(parents=True, exist_ok=True)
    good = dict(name="x", generated="2026-12-25T10:00:00+00:00", host=None, inputs=dict(odb=None, kit=str(kit)), profile="minimal", verdict="SIGNED",
                checks=dict(setup_tt=dict(wns_ps=-1.0), hold_ff=dict(wns_ps=0.0)))
    so.write_text(json.dumps(good))
    return good


# where sign-off reports of real kits lie (epyc8, 12-25): one, two or three folders below the kit, or outside it
PLACES = ("kit_TA/signoff.json", "kit_TA/so/signoff.json", "kit_TA/signoff/r1/signoff.json", "kit_TA/run/so/r1/signoff.json", "elsewhere/so/signoff.json")


@pytest.mark.parametrize("place", PLACES)
@pytest.mark.parametrize("how", ["bind record", "kit variable", None])
def test_the_kit_is_marked_and_the_export_refuses_wherever_the_report_lies(monkeypatch, tmp_path, how, place):
    monkeypatch.delenv("OT_PLAN_GATE_PRE", raising=False)
    monkeypatch.setenv("OT_AUTO_EXPORT_SPOOL", str(tmp_path / "sp"))
    if how == "kit variable":
        monkeypatch.setenv("OT_PLAN_GATE_PRE", "warn")
    meta = dict(do_not_count=dict(flag="OT_PLAN_GATE_PRE=warn", findings=[LINE])) if how == "bind record" else {}
    k = _phys(monkeypatch, tmp_path, meta).parent
    for name in ("DO_NOT_COUNT", S.PLAN_ERRORS_MARKER):
        assert (k / name).is_file() is bool(how)
        if how:
            t = (k / name).read_text()
            assert "OT_PLAN_GATE_PRE=warn" in t and "only warned" in t and "never export" in t and "PLAN-GATE-WARN" in t
    so = tmp_path / place
    good = record(k, so)
    assert (SO.auto_export_enqueue(so, good) is None) is bool(how)
    assert bool(A.marker_defect(str(so), lift=[], rec=good)) is bool(how)
    assert (A.enqueue(str(so), die="s81") is None) or not how
    rec = dict(corners={}, inputs=dict(kit=str(k)))
    SO.evaluate(rec)
    assert ("plan_errors" in rec["checks"]) is bool(how)


def test_the_kit_names_the_plan_it_was_generated_from(monkeypatch, tmp_path):
    monkeypatch.setenv("OT_PLAN_GATE_PRE", "warn")
    k = _phys(monkeypatch, tmp_path, {}).parent
    import gen_phys
    assert gen_phys._plan_sha(dict(partition_types={"TA": {}}, partitions=[], ports=[], die={})) in (k / "DO_NOT_COUNT").read_text()


@pytest.mark.parametrize("old", ["old reason", "old reason\n", ""])
def test_a_marker_that_is_there_keeps_its_text(tmp_path, old):
    for name in ("DO_NOT_COUNT", S.PLAN_ERRORS_MARKER):
        (tmp_path / name).write_text(old)
    for _ in range(2):
        S.mark_do_not_count(tmp_path, "why", [LINE])
    for name in ("DO_NOT_COUNT", S.PLAN_ERRORS_MARKER):
        t = (tmp_path / name).read_text()
        assert t.startswith(old) and t.count(LINE) == 1 and len(t.splitlines()) == 2 + bool(old)


# ---- what a refusing bind says (COORD 12-25) ------------------------------------------------------------------------------
def test_the_stop_names_every_finding_of_the_bound_types_with_its_fix(gate, capsys):
    assert gate(None, findings=["FAIL TAPOFF-MISSING ta: 3 tap port(s)", "FAIL NEWCLASS-X something", "FAIL RESETPUB-UNCHECKED ta: no tree", "WARN Z ta"]) == 2
    t = capsys.readouterr().out
    t = t[t.index("REFUSED by plan_gate_pre: 3 finding(s)"):]
    for want in ("- TAPOFF-MISSING ta: 3", "tap_offset_cover.py fill", "- NEWCLASS-X", "no fix is noted", "check itself did not run", "marked DO_NOT_COUNT for good"):
        assert want in t, want
    assert "Z ta" not in t and "not stopping" not in t


def test_findings_on_other_types_are_only_a_number():
    import bind_gate_scope as G
    from test_bind_gate_scope import RAW as raw
    sc = G.Scope(raw, {"ta"})
    near = next(t for t in sc.why)
    t = "\n".join(G.stop_message(["FAIL SCHEMA-INVALID x", f"FAIL RESETID {near}: n", "FAIL RESETID ta: m"], sc, {"far": ["FAIL RESETID far: secret", "FAIL TAPNAME far: q"]}, "P.json"))
    assert t.startswith("REFUSED by plan_gate_pre: 3 finding(s) stop this bind of ta") and "not stopping: 2 finding(s) on 1 other type(s)" in t and "secret" not in t
    assert t.index("on the bound types: 1") < t.index("- RESETID ta: m") < t.index("on direct neighbours or the whole plan: 2") < t.index("- SCHEMA-INVALID x")
    assert t.count("--republish-reset") == 2


def test_every_blocking_class_of_the_gate_has_a_fix():
    import bind_gate_scope as G
    import gate_policy as GPOL
    import plan_gate_pre as P
    said = {"STARTSETTLE": "START-SETTLE", "VIEWOBS": "VIEW-NOOBS", "ASBUILT": "INPUT-NO-ASBUILT"}           # the class, and the word its lines carry
    missing = [c for c in P.CLASSES if c not in GPOL.REPORT_ONLY and G.fix(f"FAIL {said.get(c, c)} x") == G.NO_FIX
               and G.fix(f"FAIL ADV-{c} x") == G.NO_FIX and G.fix(f"FAIL {c}-MISSING x") == G.NO_FIX]
    assert missing == []
    assert G.fix("FAIL SCHEMA-UNKNOWN-KEY 'x' x3") == G.FIX["SCHEMA"] and G.fix("FAIL LANDREMAP-NOREMAP ta: 1") == G.FIX["LANDREMAP-NOREMAP"]


# ---- kv_rebind_head.py: strict unless asked ---------------------------------------------------------------------------------
@pytest.mark.parametrize("args,reused,gate_env,marked", [
    ([], None, "refuse", False), (["--plan-gate", "warn"], None, "warn", True),
    ([], {"plan_gate": "refuse"}, "refuse", False), ([], {}, "refuse", True), ([], {"plan_gate": "warn"}, "refuse", True)])
def test_kv_rebind_head_is_strict_unless_asked(tmp_path, monkeypatch, args, reused, gate_env, marked):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "diecomp"))
    import kv_rebind_head as K
    monkeypatch.setenv("OT_PLAN_GATE_PRE", "warn")                            # a variable left over in the shell is no choice
    r8 = json.dumps(dict(r8_table="t", changed=0, added=0, removed=0))
    seen = []

    def run(cmd, env=None, **_k):
        d = Path(cmd[cmd.index("--inside") + 1])
        seen.append(env["OT_PLAN_GATE_PRE"])
        (d / "r8-prepass.log").write_text(r8)
        (d / "plan.json").write_text("{}")
        (d / "bind/bus_groups.json").write_text("{}")
        return type("R", (), dict(returncode=0))()
    monkeypatch.setattr(K.subprocess, "run", run)
    (tmp_path / "bb").mkdir()
    (tmp_path / "bb/bus_groups.json").write_text("{}")
    a = ["--src", str(tmp_path), "--tools", str(tmp_path), "--base", "p.json", "--asbuilt", "a", "--base-bind", str(tmp_path / "bb"), "--out", str(tmp_path / "o"), *args]
    if reused is not None:
        (tmp_path / "old/pass1/bind").mkdir(parents=True)
        (tmp_path / "old/pass1/r8.log").write_text(r8)
        (tmp_path / "old/rebind.json").write_text(json.dumps(reused))
        a += ["--reuse", str(tmp_path / "old")]
    assert K.main(a) == 0 and seen == [gate_env]
    d = C.bind_do_not_count(tmp_path / "o/bind")
    assert bool(d) is marked and (not marked or d["findings"] == [LINE])
    assert json.loads((tmp_path / "o/rebind.json").read_text())["plan_gate"] == ("warn" if marked else "refuse")
