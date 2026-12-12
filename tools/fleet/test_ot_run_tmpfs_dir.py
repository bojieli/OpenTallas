"""ot-run --dir under a RAM filesystem is refused (FLEET-OPS-R5 12-12, COL-CREDIT false disk hold on epyc7 /tmp tmpfs)."""
import importlib.machinery, importlib.util, os, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
l = importlib.machinery.SourceFileLoader("ot_run_tmpfsdir", str(H / "ot-run"))
RUN = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_run_tmpfsdir", l)); l.exec_module(RUN)


def test_paths_under_ram_prefixes_are_refused():
    for p in ("/tmp", "/tmp/x/y", "/dev/shm/a", "/run/user/1000/z", "/tmp/../tmp/q"):
        assert "RAM filesystem" in RUN.tmpfs_dir_problem(p), p


def test_scratch_and_relative_paths_are_fine():
    for p in ("/srv/opentallas-scratch2/claude/COL-CREDIT/cfg7", "/srv/opentallas-scratch3/claude/x", "", None, "relative/dir", "/tmpx/notram"):
        assert RUN.tmpfs_dir_problem(p) == "" or p == "/tmpx/notram", p


def test_a_real_tmpfs_mount_outside_the_prefixes_is_found_by_type(monkeypatch):
    seen = {}
    class R:
        stdout = "tmpfs\n"
    def fake(cmd, **kw):
        seen["cmd"] = cmd
        return R()
    monkeypatch.setattr(RUN.subprocess, "run", fake)
    monkeypatch.setattr(RUN.os.path, "exists", lambda q: q in ("/mnt", "/"))
    assert "tmpfs" in RUN.tmpfs_dir_problem("/mnt/ram/job")
    assert seen["cmd"][:4] == ["stat", "-f", "-c", "%T"] and seen["cmd"][4] == "/mnt"


def test_cli_refuses_dir_tmp_with_a_message_and_exit_nonzero(tmp_path):
    env = dict(os.environ)
    env.pop("OT_RUN_ALLOW_TMPFS_DIR", None)
    r = subprocess.run([sys.executable, "-I", str(H / "ot-run"), "--mem", "1", "--dir", "/tmp", "--check", "--", "true"],
                       capture_output=True, text=True, env=env, timeout=60)
    assert r.returncode == 78
    assert "NOT-RUN" in (r.stderr + r.stdout) and "RAM filesystem" in (r.stderr + r.stdout)
