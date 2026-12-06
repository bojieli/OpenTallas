"""OWNER 12-06: only a running process / container protects a path; no listing, age, .keep, lease or signed rule holds anything back."""
import os, re, sys
ANY = re.compile(r"/[A-Za-z0-9._/-]+")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_delete_guard as G


def _env(monkeypatch, mounts=""):
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=8: mounts)


def _dir(tmp_path):
    d = tmp_path / "a" / "b" / "kit-wave" / "s81" / "items" / "x"
    d.mkdir(parents=True)
    return d


def test_idle_dirs_with_every_old_keep_marker_are_allowed(monkeypatch, tmp_path):
    _env(monkeypatch)
    d = _dir(tmp_path)
    (d / ".keep").write_text("")
    (d / "signoff.json").write_text('{"verdict": "SIGNED"}')
    assert G.refuse(str(d), ptext="") is None


def test_running_process_and_container_protect(monkeypatch, tmp_path):
    d = _dir(tmp_path)
    _env(monkeypatch)
    assert G.refuse(str(d), ptext="python run.py %s/out" % d)
    _env(monkeypatch, mounts=str(d) + "\n")
    assert G.refuse(str(d), ptext="")


def test_symlink_and_shallow_refused(monkeypatch, tmp_path):
    _env(monkeypatch)
    assert G.refuse("/srv/x", ptext="")
    real = tmp_path / "a" / "b" / "c" / "d" / "real"; real.mkdir(parents=True)
    ln = tmp_path / "a" / "b" / "c" / "d" / "ln"; ln.symlink_to(real)
    assert G.refuse(str(ln), ptext="")


def test_ancestor_mount_and_alias_forms_protect(monkeypatch, tmp_path):
    """12-06 P3-OVERFLOW: job mounted / ran from an ancestor, target given through the other scratch alias"""
    _env(monkeypatch)
    base = tmp_path / "srv" / "opentallas-scratch2" / "claude" / "LANE" / "v1"
    run = base / "run"; run.mkdir(parents=True)
    t = str(run)
    # ancestor of the target is the live mount source
    assert G.live_dir_above(str(base) + "\n", t, min_comps=3, rx=ANY)
    # the lane-root level is too broad to protect everything
    assert G.live_dir_above(str(tmp_path / "srv" / "opentallas-scratch2" / "claude") + "\n", t, min_comps=99, rx=ANY) is None
    # alias: live text names the scratch form, canon_text folds it
    assert G.canon_text("/srv/opentallas-scratch/claude/L/x /srv/opentallas-scratch3/claude/L/y") == "/srv/opentallas-scratch2/claude/L/x /srv/opentallas-scratch2/claude/L/y"
    assert G.refuse(t, ptext="") is None
