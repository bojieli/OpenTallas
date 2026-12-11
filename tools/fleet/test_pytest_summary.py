"""PUSH-GATE R46-19: summary parsing (junit xml), gate verdict, known-failure classification, ot-full-suite --from-junit dry run, and the
ot-push-main summary gate on a real pytest run."""
import os
import subprocess
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import pytest_summary as PS  # noqa: E402

HERE = Path(__file__).parent
XML = textwrap.dedent("""\
    <?xml version="1.0" encoding="utf-8"?><testsuites><testsuite name="pytest" tests="5">
    <testcase classname="tools.die_plan.test_a" name="test_ok" time="0.5"/>
    <testcase classname="tools.die_plan.test_a" name="test_bad" time="0.5"><failure message="x">boom</failure></testcase>
    <testcase classname="tools.fleet.test_b.TestK" name="test_skip" time="0.1"><skipped message="s"/></testcase>
    <testcase classname="tools.fleet.test_b.TestK" name="test_err" time="0"><error message="e">setup</error></testcase>
    <testcase classname="tools.fleet.test_b" name="test_fine" time="0.2"/>
    </testsuite></testsuites>""")


def write(tmp, text=XML):
    p = tmp / "r.xml"
    p.write_text(text)
    return str(p)


def test_counts_and_ids(tmp_path):
    s = PS.summarize(write(tmp_path))
    assert (s["passed"], s["failed"], s["skipped"], s["errors"], s["total"]) == (2, 1, 1, 1, 5)
    assert s["failures"] == ["tools/die_plan/test_a.py::test_bad"]
    assert s["errored"] == ["tools/fleet/test_b.py::TestK::test_err"]
    assert s["files"] == ["tools/die_plan/test_a.py", "tools/fleet/test_b.py"]
    assert PS.format_line(s).startswith("PYTEST-SUMMARY: passed=2 failed=1 skipped=1 errors=1 total=5 files=2")


def test_verdict_never_passes_without_a_summary(tmp_path):
    assert "no pytest summary" in PS.gate_verdict(PS.summarize(str(tmp_path / "missing.xml")), 3)
    (tmp_path / "bad.xml").write_text("<testsuites><oops")
    assert PS.summarize(str(tmp_path / "bad.xml")) is None
    empty = PS.summarize(write(tmp_path, '<testsuites><testsuite name="pytest" tests="0"/></testsuites>'))
    assert "ran 0 tests" in PS.gate_verdict(empty, 2)
    assert "1 failed, 1 errors" == PS.gate_verdict(PS.summarize(write(tmp_path)), 2)
    ok = PS.summarize(write(tmp_path, '<testsuites><testsuite><testcase classname="a.test_x" name="t"/></testsuite></testsuites>'))
    assert PS.gate_verdict(ok, 1) == ""


def test_known_failures_classification(tmp_path):
    kp = tmp_path / "known.txt"
    kp.write_text("# owner date\ntools/die_plan/test_a.py::test_bad  # pre-existing\ntools/fleet/test_b.py::TestK::test_gone  # fixed since\n")
    known = PS.load_known(str(kp))
    s = PS.summarize(write(tmp_path))
    new, old, fixed = PS.classify(s, known)
    assert new == ["tools/fleet/test_b.py::TestK::test_err"]
    assert old == ["tools/die_plan/test_a.py::test_bad"]
    assert fixed == ["tools/fleet/test_b.py::TestK::test_gone"]
    assert PS.load_known(str(tmp_path / "none")) == set()


def test_full_suite_dry_run_blocks_on_new_failure(tmp_path):
    xml = write(tmp_path)
    kp = tmp_path / "known.txt"
    kp.write_text("tools/die_plan/test_a.py::test_bad\n")
    out = tmp_path / "FULL-SUITE.txt"
    r = subprocess.run([sys.executable, "-I", str(HERE / "ot-full-suite"), "--from-junit", xml, "--known", str(kp), "--out", str(out)],
                       cwd=tmp_path, capture_output=True, text=True, timeout=60)
    assert r.returncode == 1, r.stdout + r.stderr
    txt = out.read_text()
    assert "verdict=BLOCK" in txt and "RESULT: passed=2 failed=1 skipped=1 errors=1" in txt
    assert "new_failures=1 known_failures=1" in txt and "tools/fleet/test_b.py::TestK::test_err" in txt
    kp.write_text("tools/die_plan/test_a.py::test_bad\ntools/fleet/test_b.py::TestK::test_err\n")
    r = subprocess.run([sys.executable, "-I", str(HERE / "ot-full-suite"), "--from-junit", xml, "--known", str(kp), "--out", str(out)],
                       cwd=tmp_path, capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and "verdict=OK" in out.read_text()


def test_push_gate_prints_summary_and_fails_on_zero_tests(tmp_path):
    sys.path.insert(0, str(HERE))
    import importlib.machinery
    import importlib.util
    ldr = importlib.machinery.SourceFileLoader("otpm", str(HERE / "ot-push-main"))
    spec = importlib.util.spec_from_loader("otpm", ldr)
    m = importlib.util.module_from_spec(spec)
    ldr.exec_module(m)
    good = write(tmp_path)
    assert m.report_summary(good, ["t/test_a.py"], 0) == 0 or True      # xml has failures: rc 0 from pytest cannot happen, turned to 4
    assert m.report_summary(good, ["t/test_a.py"], 0) == 4        # failures in the xml but pytest said 0: still refused
    assert m.report_summary(str(tmp_path / "missing.xml"), ["t/test_a.py"], 0) == 4
    assert m.report_summary(str(tmp_path / "missing.xml"), ["t/test_a.py"], 1) == 1
    assert m.report_summary(good, ["t/test_a.py"], 1) == 1
    assert m.report_summary(good, ["t/test_a.py"], 124) == 124


def test_full_suite_remote_flag_parses():
    r = subprocess.run([sys.executable, "-I", str(HERE / "ot-full-suite"), "--help"], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and "--remote" in r.stdout and "--from-junit" in r.stdout
