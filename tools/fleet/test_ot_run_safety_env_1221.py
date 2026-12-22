"""SAFETY-ENV 12-21 (COORD, REVIEW-R99; #613 review N1-N4): ot-run's remote env is an allow-list.  OT_AUTO_EXPORT set in the caller's shell never reached the job and nothing said so.
Default: nothing new is forwarded (OT_AUTO_EXPORT=1 only on the single enqueue command); the caller is told; --forward-env OT_AUTO_EXPORT passes it on purpose (checked at parse time, logged)."""
import re
import subprocess
import sys

import pytest

from test_ot_run_export_env import load, remote_of, HERE

HEAD = lambda r: r[:r.index("/usr/local/bin/ot-heavy")]      # noqa: E731


@pytest.fixture
def m(monkeypatch):
    mod = load()
    for k in ("OT_AUTO_EXPORT", "OT_AUTO_EXPORT_SPOOL", "OT_RIP_ALLOW_NETS", "OT_EXPORT_DIE", "OT_EXPORT_ELEMENT", "OT_EXPORT_KIND", "OT_EXPORT_KIT_BINDING", "OT_EXPORT_HOLD"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setattr(mod, "_SAFETY_SAID", set())
    monkeypatch.setattr(mod, "FORWARD_ENV", [])
    return mod


def test_by_default_the_allow_list_is_unchanged_and_the_gap_is_named(m, monkeypatch, capsys):
    monkeypatch.setenv("OT_AUTO_EXPORT", "1")
    r = remote_of(m, monkeypatch)
    assert "OT_AUTO_EXPORT" not in HEAD(r)
    err = capsys.readouterr().err
    assert "WARNING OT_AUTO_EXPORT=1 is set in this shell but is NOT passed to the job" in err
    assert "--forward-env OT_AUTO_EXPORT" in err and "-- env OT_AUTO_EXPORT=<value> <cmd>" in err


def test_variables_no_job_reads_are_not_warned_about(m, monkeypatch, capsys):
    for k in ("OT_RIP_ALLOW_NETS", "OT_EXPORT_KIT_BINDING"):         # N2: no reader at head / hub-only
        monkeypatch.setenv(k, "1")
    remote_of(m, monkeypatch)
    assert "WARNING" not in capsys.readouterr().err
    assert not m.SAFETY_ENV_RE.fullmatch("OT_RIP_ALLOW_NETS") and not m.SAFETY_ENV_RE.fullmatch("OT_EXPORT_KIT_BINDING") and m.SAFETY_ENV_RE.fullmatch("OT_AUTO_EXPORT") and m.SAFETY_ENV_RE.fullmatch("OT_EXPORT_HOLD") and m.SAFETY_ENV_RE.fullmatch("OT_AUTO_EXPORT_SPOOL")


def test_nothing_set_nothing_said(m, monkeypatch, capsys):
    r = remote_of(m, monkeypatch)
    assert "WARNING" not in capsys.readouterr().err and "OT_AUTO_EXPORT" not in r


def test_the_already_forwarded_export_hints_are_not_reported_as_missing(m, monkeypatch, capsys):
    monkeypatch.setenv("OT_EXPORT_DIE", "qwen_kvsys")
    remote_of(m, monkeypatch)
    assert "OT_EXPORT_DIE" not in capsys.readouterr().err


def test_an_empty_value_is_not_a_gap(m, monkeypatch, capsys):
    monkeypatch.setenv("OT_AUTO_EXPORT", "")
    remote_of(m, monkeypatch)
    assert "WARNING" not in capsys.readouterr().err


def test_forward_env_passes_the_variable_and_logs_it(m, monkeypatch, capsys):
    monkeypatch.setenv("OT_AUTO_EXPORT", "1")
    monkeypatch.setattr(m, "FORWARD_ENV", ["OT_AUTO_EXPORT"])
    r = remote_of(m, monkeypatch)
    assert re.search(r"(?:^|\s)OT_AUTO_EXPORT=1 ", HEAD(r))
    err = capsys.readouterr().err
    assert "--forward-env: passing OT_AUTO_EXPORT=1 to the job" in err and "WARNING OT_AUTO_EXPORT" not in err
    out = subprocess.run(["bash", "-c", "OT_AUTO_EXPORT=1 bash -c 'echo $OT_AUTO_EXPORT'"], capture_output=True, text=True).stdout.strip()
    assert out == "1"


def test_zero_is_forwarded_too(m, monkeypatch):
    monkeypatch.setenv("OT_AUTO_EXPORT", "0")
    monkeypatch.setattr(m, "FORWARD_ENV", ["OT_AUTO_EXPORT"])
    assert re.search(r"(?:^|\s)OT_AUTO_EXPORT=0 ", HEAD(remote_of(m, monkeypatch)))


def test_the_word_is_shell_quoted_and_not_added_twice(m):
    env = m.forward_safety_env({"OT_AUTO_EXPORT": "1"}, "", ["OT_AUTO_EXPORT"])
    assert env == "OT_AUTO_EXPORT=1 "
    again = m.forward_safety_env({"OT_AUTO_EXPORT": "1"}, env, ["OT_AUTO_EXPORT"])
    assert again.count("OT_AUTO_EXPORT=") == 1                                          # N4: the duplicate guard
    with_event = m.forward_safety_env({"OT_AUTO_EXPORT": "1"}, "OT_AUTO_EXPORT=0 OT_X=1 ", ["OT_AUTO_EXPORT"])
    assert with_event == "OT_AUTO_EXPORT=0 OT_X=1 "                                     # N3: the event env's word stays, nothing is prepended
    quoted = m.forward_safety_env({"OT_AUTO_EXPORT": "1"}, "", ["OT_AUTO_EXPORT"])
    assert quoted == "OT_AUTO_EXPORT=1 "


def test_the_value_is_quoted_even_when_the_pattern_is_widened(m, monkeypatch):
    monkeypatch.setattr(m, "SAFETY_VALUE_RE", re.compile(r"[0-9\[\]# ]+"))
    monkeypatch.setattr(m, "SAFETY_ENV_RE", re.compile(r"OT_AUTO_EXPORT"))
    out = m.forward_safety_env({"OT_AUTO_EXPORT": "1 #[2]"}, "", ["OT_AUTO_EXPORT"])
    assert out == "OT_AUTO_EXPORT='1 #[2]' "                                            # a value with a space, #, [ ] reaches the shell as ONE quoted word


def test_a_gap_is_found_by_word_not_by_substring(m, capsys):
    env = "MY_OT_AUTO_EXPORT=1 OT_AUTO_EXPORT_NOT=1 "
    out = m.forward_safety_env({"OT_AUTO_EXPORT": "1"}, env, [], cmd=["env", "XOT_AUTO_EXPORT=1", "c"])
    assert out == env and "WARNING OT_AUTO_EXPORT=1" in capsys.readouterr().err        # no word named exactly OT_AUTO_EXPORT: still a gap


def test_a_variable_the_command_sets_itself_or_the_event_env_carries_is_not_a_gap(m, monkeypatch, capsys):
    monkeypatch.setenv("OT_AUTO_EXPORT", "1")
    m.forward_safety_env({"OT_AUTO_EXPORT": "1"}, "", [], cmd=["env", "OT_AUTO_EXPORT=0", "signoff.py"])     # N3: `-- env NAME=... cmd`
    m.forward_safety_env({"OT_AUTO_EXPORT": "1"}, "OT_AUTO_EXPORT=0 ", [])                                   # N3: carried by the event env
    assert "WARNING" not in capsys.readouterr().err


def test_the_gap_check_runs_after_the_event_env_is_appended(m, monkeypatch, capsys):
    class EV:
        @staticmethod
        def env_prefix(e):
            return "OT_AUTO_EXPORT=0 "
    monkeypatch.setattr(m, "EVM", EV, raising=False)
    monkeypatch.setattr(m, "EVENT", ["ev.env"])
    monkeypatch.setenv("OT_AUTO_EXPORT", "1")
    seen = {}
    real = m.forward_safety_env
    monkeypatch.setattr(m, "forward_safety_env", lambda environ, env, forward, cmd=(): seen.setdefault("env", env) and real(environ, env, forward, cmd))
    try:
        remote_of(m, monkeypatch)
    except Exception:
        pass
    assert "OT_AUTO_EXPORT=0" in seen.get("env", "") and "WARNING" not in capsys.readouterr().err


def test_a_gap_is_said_once_per_variable_and_value(m, monkeypatch, capsys):
    monkeypatch.setenv("OT_AUTO_EXPORT", "1")
    remote_of(m, monkeypatch)
    remote_of(m, monkeypatch)
    assert capsys.readouterr().err.count("WARNING OT_AUTO_EXPORT=1") == 1
    monkeypatch.setenv("OT_AUTO_EXPORT", "0")
    remote_of(m, monkeypatch)
    assert capsys.readouterr().err.count("WARNING OT_AUTO_EXPORT=0") == 1


# ---- N1: an unset or refused --forward-env exits at PARSE time (the job is never started without the variable)
@pytest.mark.parametrize("name,value,msg", [("OT_AUTO_EXPORT", None, "is not set in this shell"), ("OT_AUTO_EXPORT", "", "is not set in this shell"),
                                            ("OT_AUTO_EXPORT", "2", "refused (only 0 or 1)"), ("OT_AUTO_EXPORT", "1; rm -rf /", "refused (only 0 or 1)"),
                                            ("PATH", "/x", "takes OT_AUTO_EXPORT"), ("OT_RIP_ALLOW_NETS", "a", "takes OT_AUTO_EXPORT"), ("OT_EXPORT_DIE", "x", "takes OT_AUTO_EXPORT")])
def test_forward_env_errors_exit_at_parse_time(m, monkeypatch, name, value, msg):
    env = {} if value is None else {name: value}
    err = m.forward_env_error(name, env)
    assert msg in err
    with pytest.raises(SystemExit) as e:
        m.parse_forward_env(name, env)
    assert msg in str(e.value) and str(e.value).startswith("ot-run: ")


def test_forward_env_accepts_the_name_with_a_safe_value(m):
    assert m.parse_forward_env("OT_AUTO_EXPORT", {"OT_AUTO_EXPORT": "1"}) == ["OT_AUTO_EXPORT"]
    assert m.parse_forward_env("OT_AUTO_EXPORT,OT_AUTO_EXPORT", {"OT_AUTO_EXPORT": "0"}) == ["OT_AUTO_EXPORT"] * 2
    for bad in ("", ",", "OT_AUTO_EXPORT,"):
        with pytest.raises(SystemExit):
            m.parse_forward_env(bad, {"OT_AUTO_EXPORT": "1"})


def _cli(*args, env=None):
    import os
    e = dict(os.environ)
    e.pop("OT_AUTO_EXPORT", None)
    e.update(env or {})
    return subprocess.run([sys.executable, str(HERE / "ot-run"), "--hosts", "h", "--mem", "1", *args, "--", "true"], capture_output=True, text=True, timeout=60, env=e)


def test_the_cli_exits_before_any_launch_on_an_unset_refused_or_foreign_forward_env():
    for args, env, msg in ((("--forward-env", "OT_AUTO_EXPORT"), {}, "is not set in this shell"),
                           (("--forward-env", "OT_AUTO_EXPORT"), {"OT_AUTO_EXPORT": "7"}, "refused (only 0 or 1)"),
                           (("--forward-env", "PATH"), {}, "takes OT_AUTO_EXPORT")):
        r = _cli(*args, env=env)
        assert r.returncode != 0 and msg in (r.stderr + r.stdout), (args, env, r.stderr[-200:])


def test_the_flag_branch_feeds_the_module_list_through_the_parser():
    src = (HERE / "ot-run").read_text()
    assert 'FORWARD_ENV.extend(parse_forward_env(a.pop(0) if a else "", os.environ))' in src


def test_a_name_that_only_starts_like_the_family_is_refused(m):
    for bad in ("OT_AUTO_EXPORTS", "XOT_AUTO_EXPORT", "OT_AUTO_EXPORT_X"):
        assert "takes OT_AUTO_EXPORT" in m.forward_env_error(bad, {bad: "1"}), bad


# ---- REVIEW-PR621 F1-F3
def run_line(m, monkeypatch, cmd):
    seen = {}

    class P:
        def __init__(self, argv, **kw):
            if "--tag " not in argv[-1]:
                self.stderr = iter([])
                return
            seen["remote"] = argv[-1]
            self.stderr = iter([])

        def wait(self):
            return 255

        def kill(self):
            pass
    with monkeypatch.context() as mp:
        mp.setattr(m.subprocess, "Popen", P)
        mp.setattr(m, "_OTS", None)
        m.run("h", 1, cmd, quiet=True)
    return seen["remote"]


def test_f1_the_job_side_hold_and_spool_variables_warn_and_forward(m, monkeypatch, capsys):
    monkeypatch.setenv("OT_EXPORT_HOLD", "/x/hold.tsv")
    monkeypatch.setenv("OT_AUTO_EXPORT_SPOOL", "/x/spool")
    r = remote_of(m, monkeypatch)
    err = capsys.readouterr().err
    assert "WARNING OT_EXPORT_HOLD=/x/hold.tsv is set in this shell but is NOT passed" in err and "WARNING OT_AUTO_EXPORT_SPOOL=/x/spool" in err
    assert "OT_EXPORT_HOLD" not in HEAD(r) and "OT_AUTO_EXPORT_SPOOL" not in HEAD(r)
    monkeypatch.setattr(m, "FORWARD_ENV", ["OT_EXPORT_HOLD", "OT_AUTO_EXPORT_SPOOL"])
    head = HEAD(remote_of(m, monkeypatch))
    assert re.search(r"(?:^|\s)OT_EXPORT_HOLD=/x/hold.tsv ", head) and re.search(r"(?:^|\s)OT_AUTO_EXPORT_SPOOL=/x/spool ", head)


@pytest.mark.parametrize("name,value,ok", [("OT_EXPORT_HOLD", "/a/b-c_d.tsv", True), ("OT_EXPORT_HOLD", "relative.tsv", False), ("OT_EXPORT_HOLD", "/a b", False),
                                            ("OT_AUTO_EXPORT_SPOOL", "/a;rm", False), ("OT_AUTO_EXPORT_SPOOL", "/a$(x)", False), ("OT_AUTO_EXPORT_SPOOL", "/ok/spool", True),
                                            ("OT_AUTO_EXPORT", "/a", False), ("OT_AUTO_EXPORT", "1", True)])
def test_f1_path_variables_take_a_safe_absolute_path_and_the_export_flag_only_0_or_1(m, name, value, ok):
    assert (m.forward_env_error(name, {name: value}) == "") is ok, (name, value)


def test_f2_a_conflicting_event_env_value_is_named(m, capsys):
    out = m.forward_safety_env({"OT_AUTO_EXPORT": "1"}, "OT_AUTO_EXPORT=0 ", ["OT_AUTO_EXPORT"])
    assert out == "OT_AUTO_EXPORT=0 "
    err = capsys.readouterr().err
    assert "the job gets THAT value" in err and "as 0" in err and "not this shell's 1" in err
    m.forward_safety_env({"OT_AUTO_EXPORT": "1"}, "OT_AUTO_EXPORT=1 ", ["OT_AUTO_EXPORT"])
    err = capsys.readouterr().err
    assert "as 1" in err and "not this shell's" not in err                                 # the same value: no conflict named


def test_f3_the_env_command_exemption_holds_through_run(m, monkeypatch, capsys):
    monkeypatch.setenv("OT_AUTO_EXPORT", "1")
    line = run_line(m, monkeypatch, ["env", "OT_AUTO_EXPORT=0", "signoff.py"])
    assert "WARNING" not in capsys.readouterr().err and "OT_AUTO_EXPORT=1" not in HEAD(line)
    run_line(m, monkeypatch, ["signoff.py"])
    assert "WARNING OT_AUTO_EXPORT=1" in capsys.readouterr().err


def test_f3_the_duplicate_guard_is_by_word_not_by_substring(m):
    env = "MY_OT_AUTO_EXPORT=1 "
    out = m.forward_safety_env({"OT_AUTO_EXPORT": "1"}, env, ["OT_AUTO_EXPORT"])
    assert out == "OT_AUTO_EXPORT=1 " + env                                                 # another word that merely ENDS with the name is not the variable
