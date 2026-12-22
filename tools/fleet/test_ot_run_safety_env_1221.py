"""SAFETY-ENV 12-21 (COORD, REVIEW-R99): ot-run's remote env is an allow-list.  A safety variable set in the caller's shell (OT_AUTO_EXPORT, OT_EXPORT_*, OT_RIP_ALLOW_NETS)
never reached the job and nothing said so.  Default: nothing new is forwarded (OT_AUTO_EXPORT=1 only on the single enqueue command); the caller is told;
--forward-env NAME passes it on purpose, logged."""
import re
import subprocess
import sys

import pytest

from test_ot_run_export_env import load, remote_of

HEAD = lambda r: r[:r.index("/usr/local/bin/ot-heavy")]      # noqa: E731


@pytest.fixture
def m(monkeypatch):
    mod = load()
    for k in ("OT_AUTO_EXPORT", "OT_RIP_ALLOW_NETS", "OT_EXPORT_DIE", "OT_EXPORT_ELEMENT", "OT_EXPORT_KIND", "OT_EXPORT_KIT_BINDING"):
        monkeypatch.delenv(k, raising=False)
    return mod


def test_by_default_the_allow_list_is_unchanged_and_the_gap_is_named(m, monkeypatch, capsys):
    monkeypatch.setenv("OT_AUTO_EXPORT", "1")
    monkeypatch.setenv("OT_RIP_ALLOW_NETS", "n1,n2")
    monkeypatch.setenv("OT_EXPORT_KIT_BINDING", "1")
    r = remote_of(m, monkeypatch)
    head = HEAD(r)
    assert "OT_AUTO_EXPORT" not in head and "OT_RIP_ALLOW_NETS" not in head and "OT_EXPORT_KIT_BINDING" not in head
    err = capsys.readouterr().err
    for k, v in (("OT_AUTO_EXPORT", "1"), ("OT_RIP_ALLOW_NETS", "n1,n2"), ("OT_EXPORT_KIT_BINDING", "1")):
        assert f"WARNING {k}={v} is set in this shell but is NOT passed to the job" in err
    assert "--forward-env OT_AUTO_EXPORT" in err and "-- env OT_AUTO_EXPORT=<value> <cmd>" in err


def test_nothing_set_nothing_said(m, monkeypatch, capsys):
    r = remote_of(m, monkeypatch)
    assert "WARNING" not in capsys.readouterr().err and "OT_AUTO_EXPORT" not in r


def test_the_already_forwarded_export_hints_are_not_reported_as_missing(m, monkeypatch, capsys):
    monkeypatch.setenv("OT_EXPORT_DIE", "qwen_kvsys")
    remote_of(m, monkeypatch)
    err = capsys.readouterr().err
    assert "OT_EXPORT_DIE" not in err


def test_an_empty_value_is_not_a_gap(m, monkeypatch, capsys):
    monkeypatch.setenv("OT_AUTO_EXPORT", "")
    remote_of(m, monkeypatch)
    assert "WARNING" not in capsys.readouterr().err


def test_forward_env_passes_the_variable_and_logs_it(m, monkeypatch, capsys):
    monkeypatch.setenv("OT_AUTO_EXPORT", "1")
    monkeypatch.setattr(m, "FORWARD_ENV", ["OT_AUTO_EXPORT"])
    r = remote_of(m, monkeypatch)
    assert re.search(r"\bOT_AUTO_EXPORT=1\b", HEAD(r))
    err = capsys.readouterr().err
    assert "--forward-env: passing OT_AUTO_EXPORT=1 to the job" in err and "WARNING OT_AUTO_EXPORT" not in err
    out = subprocess.run(["bash", "-c", "OT_AUTO_EXPORT=1 bash -c 'echo $OT_AUTO_EXPORT'"], capture_output=True, text=True).stdout.strip()
    assert out == "1"


def test_only_the_named_variable_is_forwarded(m, monkeypatch, capsys):
    monkeypatch.setenv("OT_AUTO_EXPORT", "1")
    monkeypatch.setenv("OT_RIP_ALLOW_NETS", "a,b")
    monkeypatch.setattr(m, "FORWARD_ENV", ["OT_RIP_ALLOW_NETS"])
    r = remote_of(m, monkeypatch)
    head = HEAD(r)
    assert "OT_RIP_ALLOW_NETS=a,b" in head and "OT_AUTO_EXPORT" not in head
    assert "WARNING OT_AUTO_EXPORT=1" in capsys.readouterr().err


@pytest.mark.parametrize("name,value", [("OT_AUTO_EXPORT", "2"), ("OT_AUTO_EXPORT", "1; rm -rf /"), ("OT_RIP_ALLOW_NETS", "a b"), ("OT_RIP_ALLOW_NETS", "$(x)"),
                                        ("OT_AUTO_EXPORT", ""), ("PATH", "/x"), ("OT_FOO_BAR", "/x")])
def test_unsafe_values_and_other_names_are_refused_loudly(m, monkeypatch, capsys, name, value):
    monkeypatch.setenv(name, value)
    monkeypatch.setattr(m, "FORWARD_ENV", [name])
    r = remote_of(m, monkeypatch)
    assert f"{name}={value}" not in HEAD(r) and f"{name}='{value}'" not in HEAD(r)
    assert f"--forward-env {name}: NOT passed" in capsys.readouterr().err


def test_the_flag_is_parsed_and_rejects_other_names():
    src = open(load.__globals__["HERE"].joinpath("ot-run")).read()
    assert 'elif o == "--forward-env":' in src and "FORWARD_ENV.append(x)" in src
    m = load()
    assert m.SAFETY_ENV_RE.fullmatch("OT_AUTO_EXPORT") and m.SAFETY_ENV_RE.fullmatch("OT_EXPORT_KIT_BINDING") and m.SAFETY_ENV_RE.fullmatch("OT_RIP_ALLOW_NETS")
    assert not m.SAFETY_ENV_RE.fullmatch("OT_AUTO_EXPORTS") and not m.SAFETY_ENV_RE.fullmatch("OT_TOOLSTALE_RT") and not m.SAFETY_ENV_RE.fullmatch("PATH")


def test_a_gap_is_said_once_per_variable_and_value(m, monkeypatch, capsys):
    monkeypatch.setenv("OT_AUTO_EXPORT", "1")
    remote_of(m, monkeypatch)
    remote_of(m, monkeypatch)
    assert capsys.readouterr().err.count("WARNING OT_AUTO_EXPORT=1") == 1
    monkeypatch.setenv("OT_AUTO_EXPORT", "0")
    remote_of(m, monkeypatch)
    assert capsys.readouterr().err.count("WARNING OT_AUTO_EXPORT=0") == 1


def test_the_cli_refuses_an_unknown_forward_env_name():
    here = load.__globals__["HERE"]
    r = subprocess.run([sys.executable, str(here / "ot-run"), "--hosts", "h", "--mem", "1", "--forward-env", "PATH", "--", "true"], capture_output=True, text=True, timeout=60)
    assert r.returncode != 0 and "--forward-env takes OT_AUTO_EXPORT" in (r.stderr + r.stdout)
