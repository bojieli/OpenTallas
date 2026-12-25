"""GRT-ABORT-PASS 12-18 (COORD): ot-run forwards the stage-local GRT knobs (grt_env_pass.GRT_PASS_ENV, the same list the kit
drivers pass into the container) to the remote unit when set non-empty.  The remote env is an allow-list of words, so before
this an OT_GRT_ABORT=0 in the shell that called ot-run never reached run_kit.sh.  Unset adds nothing; an unsafe value
('0 --privileged') is dropped and named, never split into extra words."""
import re
import subprocess

import grt_env_pass as GEP
from test_ot_run_export_env import load, remote_of


def _head(m, monkeypatch):
    r = remote_of(m, monkeypatch)
    return re.sub(r"otrun-[\w.-]+?-\d+-\d+", "TAG", r[:r.index("/usr/local/bin/ot-heavy")])   # the tag is per call


def _clear(monkeypatch):
    for k in GEP.GRT_PASS_ENV:
        monkeypatch.delenv(k, raising=False)


def test_unset_or_empty_adds_nothing(monkeypatch, capsys):
    m = load()
    _clear(monkeypatch)
    base = _head(m, monkeypatch)
    assert "OT_GRT_" not in base
    for k in GEP.GRT_PASS_ENV:
        monkeypatch.setenv(k, "")
    assert _head(m, monkeypatch) == base
    assert "GRT knob" not in capsys.readouterr().err          # empty = not set, not refused


def test_each_knob_alone_reaches_the_job_shell(monkeypatch):
    m = load()
    _clear(monkeypatch)
    base = _head(m, monkeypatch)
    for k in GEP.GRT_PASS_ENV:
        monkeypatch.setenv(k, "0")
        head = _head(m, monkeypatch)
        assert f" {k}=0 " in head and head.replace(f"{k}=0 ", "", 1) == base, k
        out = subprocess.run(["bash", "-c", f"{k}=0 bash -c 'echo \"${k}\"'"], capture_output=True, text=True).stdout.strip()
        assert out == "0"
        monkeypatch.delenv(k)
    for k in GEP.GRT_PASS_ENV:
        monkeypatch.setenv(k, "3")
    words = re.findall(r"\bOT_GRT_\w+=\S+", _head(m, monkeypatch))
    assert sorted(words) == sorted(f"{k}=3" for k in GEP.GRT_PASS_ENV)


def test_unsafe_value_is_dropped_and_named(monkeypatch, capsys):
    m = load()
    _clear(monkeypatch)
    base = _head(m, monkeypatch)
    capsys.readouterr()
    for bad in ("0 --privileged", "$(id)", "1;true", "*"):
        monkeypatch.setenv("OT_GRT_ABORT", bad)
        head = _head(m, monkeypatch)
        assert head == base and "--privileged" not in head
        assert "NOT passed to the job" in capsys.readouterr().err


def test_resid_max_reaches_the_driver_but_is_not_a_container_knob(monkeypatch, capsys):
    """KV-WIDE 12-23: OT_GRT_RESID_MAX=15000 in the caller's shell must reach the remote unit (the driver's own -e default is 999); it stays out of GRT_PASS_ENV (SHELL_LINE)"""
    m = load()
    _clear(monkeypatch)
    monkeypatch.delenv("OT_GRT_RESID_MAX", raising=False)
    base = _head(m, monkeypatch)
    assert "RESID_MAX" not in GEP.GRT_PASS_ENV and "OT_GRT_RESID_MAX" in GEP.OT_RUN_ENV and "OT_GRT_RESID_MAX" not in GEP.SHELL_LINE
    monkeypatch.setenv("OT_GRT_RESID_MAX", "15000")
    head = _head(m, monkeypatch)
    assert " OT_GRT_RESID_MAX=15000 " in head and head.replace("OT_GRT_RESID_MAX=15000 ", "", 1) == base
    monkeypatch.setenv("OT_GRT_RESID_MAX", "")
    assert _head(m, monkeypatch) == base                       # empty = not set


def test_resid_max_unsafe_or_non_numeric_is_dropped_and_named(monkeypatch, capsys):
    m = load()
    _clear(monkeypatch)
    base = _head(m, monkeypatch)
    capsys.readouterr()
    for bad in ("0 --privileged", "$(id)", "1;true", "abc", "-5", "1.5", "1234567"):
        monkeypatch.setenv("OT_GRT_RESID_MAX", bad)
        assert _head(m, monkeypatch) == base, bad
        assert "NOT passed to the job" in capsys.readouterr().err
