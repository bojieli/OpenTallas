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
    assert m.report_summary(good, ["t/test_a.py"], 0) == 4
    assert m.report_summary(str(tmp_path / "missing.xml"), ["t/test_a.py"], 0) == 4
    assert m.report_summary(str(tmp_path / "missing.xml"), ["t/test_a.py"], 1) == 1
    assert m.report_summary(good, ["t/test_a.py"], 1) == 1
    assert m.report_summary(good, ["t/test_a.py"], 124) == 124


def test_full_suite_remote_flag_parses():
    r = subprocess.run([sys.executable, "-I", str(HERE / "ot-full-suite"), "--help"], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and "--remote" in r.stdout and "--from-junit" in r.stdout


def test_collection_error_name_is_a_path_and_incomplete_run_blocks(tmp_path):
    x = tmp_path / "c.xml"
    x.write_text('<testsuites><testsuite><testcase classname="" name="tools.explorer.test_record_meta"><error message="e"/></testcase></testsuite></testsuites>')
    s = PS.summarize(str(x))
    assert s["errored"] == ["tools/explorer/test_record_meta.py"]
    import importlib.machinery
    import importlib.util
    ldr = importlib.machinery.SourceFileLoader("otfs", str(HERE / "ot-full-suite"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("otfs", ldr))
    ldr.exec_module(m)
    ok = PS.summarize(write(tmp_path, '<testsuites><testsuite><testcase classname="a.test_x" name="t"/></testsuite></testsuites>'))
    assert m.render(ok, set(), dict(rc=1))[1] == "OK"
    txt, verdict = m.render(ok, set(), dict(rc=3))
    assert verdict == "BLOCK" and "INCOMPLETE-RUN pytest rc=3" in txt


def test_collect_guard_turns_import_time_sys_exit_into_one_collection_error(tmp_path):
    (tmp_path / "test_script_style.py").write_text("import sys\nprint('x')\nsys.exit(0)\n")
    (tmp_path / "test_fine.py").write_text("def test_ok():\n    assert True\n")
    env = dict(os.environ, PYTHONPATH=str(HERE))
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-p", "ot_collect_guard", "--continue-on-collection-errors",
                        str(tmp_path)], capture_output=True, text=True, env=env, cwd=tmp_path, timeout=120)
    assert "1 passed" in r.stdout and "1 error" in r.stdout and "INTERNALERROR" not in r.stdout + r.stderr, r.stdout


def test_memory_check_and_worker_cap(tmp_path):
    import importlib.machinery
    import importlib.util
    ldr = importlib.machinery.SourceFileLoader("otfs2", str(HERE / "ot-full-suite"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("otfs2", ldr))
    ldr.exec_module(m)
    mi = tmp_path / "meminfo"
    mi.write_text("MemTotal: 999 kB\nMemAvailable:   20971520 kB\n")
    assert abs(m.mem_available_gb(str(mi)) - 20.0) < 0.01
    assert m.mem_available_gb(str(tmp_path / "nope")) is None
    assert m.MIN_MEM_GB == 40
