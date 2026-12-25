import os, subprocess, pathlib
H = pathlib.Path(__file__).resolve().parent


def test_path_sh_puts_the_shim_first_once(tmp_path):
    d = tmp_path / "shim-bin"
    d.mkdir()
    (d / "docker").write_text("#!/bin/sh\n"); (d / "docker").chmod(0o755)
    src = (H / "shim-bin" / "path.sh").read_text().replace("/srv/opentallas-scratch2/claude/rt/current/tools/fleet/shim-bin", str(d))
    f = tmp_path / "p.sh"; f.write_text(src)
    r = subprocess.run(["bash", "-c", 'source %s; source %s; echo $PATH' % (f, f)], capture_output=True, text=True, env=dict(os.environ, PATH="/usr/bin:/bin"))
    assert r.stdout.strip() == "%s:/usr/bin:/bin" % d


def test_ot_run_sets_bash_env_unless_the_caller_did():
    s = (H / "ot-run").read_text()
    assert 'BASH_ENV=/srv/opentallas-scratch2/claude/rt/current/tools/fleet/shim-bin/path.sh' in s and 'OT_RUN_SHIM_BASH_ENV' in s
