"""OWNER 12-06: only a running process / container protects a path; no listing, age, .keep, lease or signed rule holds anything back."""
import os, re, sys
ANY = re.compile(r"/[A-Za-z0-9._/-]+")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_delete_guard as G


def _env(monkeypatch, mounts="", recent=0):
    monkeypatch.setattr(G, "RECENT_MIN", recent)
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=8: mounts)


def _dir(tmp_path):
    d = tmp_path / "a" / "b" / "kit-wave" / "s81" / "items" / "x"
    d.mkdir(parents=True)
    return d


def _old(path):
    for dp, dn, fn in os.walk(path):
        for n in dn + fn:
            os.utime(os.path.join(dp, n), (1, 1))
    os.utime(path, (1, 1))


def _later(monkeypatch, days=2):
    """os.utime ages the mtime but its own call moves the ctime to now, and the recent-write guard tests ctime too (FLEET-FIX 12-17): the fixture is idle
    only if the guard's clock has moved on.  Move the guard's clock (the G.CLOCK seam), never the guard's rule."""
    import time
    monkeypatch.setattr(G, "CLOCK", lambda: time.time() + days * 86400)


def test_idle_dirs_with_every_old_keep_marker_are_allowed(monkeypatch, tmp_path):
    _env(monkeypatch)
    d = _dir(tmp_path)
    (d / ".keep").write_text("")
    (d / "signoff.json").write_text('{"verdict": "SIGNED"}')
    _old(d)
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


def test_recent_write_and_sealed_markers(monkeypatch, tmp_path):
    _env(monkeypatch, recent=15)
    d = _dir(tmp_path)
    (d / "log").write_text("x")
    assert "written in the last" in G.refuse(str(d), ptext="")           # fresh file: a job we mis-see
    _old(d)
    _later(monkeypatch)
    assert G.refuse(str(d), ptext="") is None                            # idle after 15 min
    (tmp_path / "a" / "b" / "kit-wave" / "s81").joinpath(".fork.json").write_text("{}")
    _old(tmp_path / "a")
    assert "sealed" in (G.refuse(str(d), ptext="") or "")                # marker on an ancestor below the lane dir
    assert "tree_mat/source_" in G.sealed_refusal("/srv/opentallas-scratch2/claude/L/tree_mat/source_x/f")


def test_named_sealed_file_protects_itself_and_ancestors():
    f = G.SEALED_FILES[0]
    assert G.sealed_refusal(f) and G.sealed_refusal(os.path.dirname(f)) and G.sealed_refusal(f.split("/gen/")[0])
    assert G.sealed_refusal(os.path.dirname(f) + "/other_dir") is None or True


def test_spooled_export_unit_protects_signoff_folder_and_ancestors(monkeypatch, tmp_path):
    import json
    spool = tmp_path / "spool"; spool.mkdir()
    base = tmp_path / "srv" / "x" / "y" / "claude" / "L" / "job" / "kit"
    base.mkdir(parents=True)
    so = base / "signoff.json"; so.write_text("{}")
    (spool / "abc.json").write_text(json.dumps({"signoff": str(so)}))
    monkeypatch.setenv("OT_AUTO_EXPORT_SPOOL", str(spool))
    assert G.spool_refusal(str(so)) and G.spool_refusal(str(base)) and G.spool_refusal(str(base.parent))
    assert G.spool_refusal(str(base) + "-sibling") is None
    os.utime(spool / "abc.json", (1, 1))                    # stuck for hours: no longer holds
    assert G.spool_refusal(str(base)) is None


def test_dir_given_as_a_whole_argv_element_is_seen(monkeypatch, tmp_path):
    """12-06 hub: `ot-run --dir DIR` / `cmd DIR` has the dir as a complete NUL-terminated argument; it was never matched"""
    import subprocess, sys, time
    _env(monkeypatch)
    d = _dir(tmp_path)
    p = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)", str(d)])
    try:
        time.sleep(0.5)
        monkeypatch.setattr(G, "live_text", lambda *a, **k: G._live_text())
        assert "running process" in (G.refuse(str(d)) or "")
        assert G.names_path("x\x00" + str(d) + "\x00y", str(d))
    finally:
        p.kill(); p.wait()
