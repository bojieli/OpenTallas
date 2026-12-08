"""TERMINATED-HOSTS 11-29 (P-TERMINATED-HOST-STILL-PROBED): ot-run never probes epyc11 / epyc12, whatever env var, --hosts pin or caller names them; epyc13 stays live."""
import importlib.machinery, importlib.util, os, subprocess, sys
from pathlib import Path

P = str(Path(__file__).with_name("ot-run"))
_l = importlib.machinery.SourceFileLoader("ot_run_terminated", P)
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_run_terminated", _l))
_l.exec_module(R)


def test_terminated_list_matches_host_caps():
    sys.path.insert(0, str(Path(__file__).parent))
    import host_caps
    assert R.TERMINATED_HOSTS == host_caps.TERMINATED_HOSTS == ("epyc1", "epyc2", "epyc3", "epyc4", "epyc5", "epyc6", "epyc11", "epyc12", "intel1")


def test_default_die_prefer_is_live_hosts_only():
    assert R.DIE_PREFER == ["epyc14", "epyc13", "epyc10", "epyc9", "intel3"] and not set(R.DIE_PREFER) & set(R.TERMINATED_HOSTS)
    assert not set(R.HOSTS) & set(R.TERMINATED_HOSTS) and "epyc13" in R.HOSTS


def test_stale_die_prefer_env_is_filtered_with_one_line():
    env = dict(os.environ, OT_RUN_DIE_PREFER="epyc12,epyc13,epyc11,epyc10", PYTHONDONTWRITEBYTECODE="1")
    code = "import importlib.machinery as m,importlib.util as u,sys;l=m.SourceFileLoader('x',sys.argv[1]);mod=u.module_from_spec(u.spec_from_loader('x',l));l.exec_module(mod);print(mod.DIE_PREFER)"
    r = subprocess.run([sys.executable, "-c", code, P], capture_output=True, text=True, env=env)
    assert r.stdout.strip() == "['epyc13', 'epyc10']", r.stderr
    assert "ot-run: dropped terminated host epyc12 from OT_RUN_DIE_PREFER" in r.stderr
    assert "ot-run: dropped terminated host epyc11 from OT_RUN_DIE_PREFER" in r.stderr


def test_hosts_pin_is_filtered(capsys):
    a = ["--mem", "8", "--hosts", "epyc12,epyc13", "--", "true"]
    assert R.strip_terminated_args(a) == ["--mem", "8", "--hosts", "epyc13", "--", "true"]
    assert "dropped terminated host epyc12 from --hosts" in capsys.readouterr().err
    assert R.strip_terminated_args(["--hosts", "epyc12", "--", "x"]) == ["--", "x"]      # nothing live: the normal choice applies
    ok = ["--hosts", "epyc13,epyc10", "--", "echo", "--hosts", "epyc12"]
    assert R.strip_terminated_args(ok) is ok                                             # the command's own words are untouched
    assert R.strip_terminated_args(["--mem", "1", "--", "x"]) == ["--mem", "1", "--", "x"]


def test_probe_never_sshes_a_terminated_host(monkeypatch):
    def boom(*a, **k):
        raise AssertionError("ssh to a terminated host")
    monkeypatch.setattr(R.subprocess, "run", boom)
    for h in ("epyc11", "epyc12"):
        host, row = R.probe(h, "/srv/x")
        assert host == h and "terminated" in row["error"]


def test_drop_terminated_quiet_and_epyc13_kept(capsys):
    assert R.drop_terminated(["epyc12", "epyc13", "epyc11"], "x", say=False) == ["epyc13"]
    assert capsys.readouterr().err == ""
