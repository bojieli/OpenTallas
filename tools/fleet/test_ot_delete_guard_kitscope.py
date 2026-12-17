"""KIT-SCOPE 12-17 (DISK-EPYC10, epyc9 02:45:27Z): ot-delete removed KV-PV-STRAP/relay/kv3_pv_v8/run while the kit's sibling s2close/ chain (queued
signoff.py / hold_eco_internal_run.py --base .../run/results/...) was live and written that hour.  A target inside a kit is now refused while any
other part of the kit is live or was written in the last 48 h."""
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ot_delete_guard as G  # noqa: E402

OLD = time.time() - 72 * 3600
NOBODY = G.LiveText("", (), ())          # a process scan that saw nothing


def _env(monkeypatch, mounts=""):
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    monkeypatch.delenv("OT_GUARD_FLEET_LIVE", raising=False)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=None: mounts)
    monkeypatch.setattr(G, "counted_db_refusal", lambda t, *a, **k: None)      # fail-closed on a missing list; the rule has its own tests


def _age(root, t=OLD):
    for dp, dn, fn in os.walk(root):
        for n in dn + fn:
            os.utime(os.path.join(dp, n), (t, t))
    os.utime(root, (t, t))


def kit(tmp_path):
    """the incident layout: <lane>/relay/kv3_pv_v8/{config.mk, s2close/, run/results/asap7/dp_kv3_pv_v8/base/}, everything 72 h old"""
    k = tmp_path / "srv" / "scratch2" / "claude" / "KV-PV-STRAP" / "relay" / "kv3_pv_v8"
    base = k / "run" / "results" / "asap7" / "dp_kv3_pv_v8" / "base"
    base.mkdir(parents=True)
    (base / "5_route.odb").write_text("odb")
    (k / "config.mk").write_text("export DESIGN_NAME = dp_kv3_pv_v8\n")
    (k / "s2close").mkdir()
    (k / "s2close" / "steps.txt").write_text("signoff.py --base %s\nhold_eco_internal_run.py --base %s\n" % (base, base))
    _age(k)
    return k, k / "run"


def _fresh_cache():
    G._CACHE["t"] = 0


# 1. POSITIVE: a sibling written now -> refused, named kit-scope, through the guard and ot-delete itself
def test_recent_sibling_refuses_the_target(tmp_path, monkeypatch, capsys):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    (k / "s2close" / "signoff.log").write_text("running\n")
    why = G.kit_scope_refusal(str(run), NOBODY, mounts="")
    assert why and why.startswith("kit-scope:") and "s2close/signoff.log" in why
    assert G.EVID["kit_scope"]["result"] == "recent" and G.EVID["kit_scope"]["kit"] == str(k)
    why = G.refuse(str(run))
    assert why and why.startswith(G.KIT_SCOPE + ":")
    assert G.EVID["why"] == why
    import importlib.util
    sp = importlib.util.spec_from_loader("ot_delete", importlib.machinery.SourceFileLoader("ot_delete", str(Path(G.__file__).with_name("ot-delete"))))
    od = importlib.util.module_from_spec(sp); sp.loader.exec_module(od)
    removed = []
    assert od.main([str(run)], guard=G, rmtree=removed.append) == 0
    assert removed == [] and run.is_dir()
    assert "SKIP %s: kit-scope:" % run in capsys.readouterr().out


# 2. POSITIVE-LIVE: everything old, but a process works in s2close (or a container mounts it) -> refused
def test_live_sibling_refuses_the_target(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    assert G.kit_scope_refusal(str(run), NOBODY, mounts="") is None       # control: old and idle
    p = subprocess.Popen(["sleep", "60"], cwd=str(k / "s2close"))
    try:
        time.sleep(0.3); _fresh_cache()
        why = G.kit_scope_refusal(str(run), mounts="")
        assert why and why.startswith("kit-scope:") and "s2close" in why
        _fresh_cache()
        assert (G.refuse(str(run)) or "").startswith("kit-scope:")
    finally:
        p.kill(); p.wait()
    assert G.kit_scope_refusal(str(run), G.LiveText("", (), {str(k / "s2close")}), mounts="").startswith("kit-scope:")
    assert G.kit_scope_refusal(str(run), NOBODY, mounts=str(k / "s2close") + "\n").startswith("kit-scope:")      # container mount below the kit
    assert G.kit_scope_refusal(str(run), NOBODY, mounts=str(k.parent) + "\n").startswith("kit-scope:")           # container mount above the kit
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=None: None)                                  # docker did not answer
    G._CACHE.pop("mounts", None)                                                                                 # no answer fetched in this pass
    assert G.kit_scope_refusal(str(run), NOBODY).startswith("kit-scope: docker did not answer")                  # cannot tell = refused


# 3. NEGATIVE: everything older than 48 h and nothing live -> allowed
def test_old_idle_kit_does_not_fire(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    (k / "flow.queue.log").write_text("done\n")
    _age(k, time.time() - (G.KIT_SCOPE_RECENT_H + 1) * 3600)
    assert G.kit_scope_refusal(str(run), NOBODY, mounts="") is None
    assert G.EVID["kit_scope"]["result"] == "none"
    _fresh_cache()
    assert G.refuse(str(run)) is None


# 4. HOLDER: the only live path in the kit is an ot_input_holder process -> does not fire (the same process under another name does)
HOLDER = """import os, sys, time
fd = os.open(sys.argv[1], os.O_RDONLY | os.O_DIRECTORY)
open(sys.argv[2], "w").close()
time.sleep(60)
"""


def _hold(tmp_path, name, path):
    d = tmp_path / ("bin_" + name); d.mkdir()
    script = d / name; script.write_text(HOLDER)
    ready = d / "ready"
    p = subprocess.Popen([sys.executable, str(script), str(path), str(ready)])
    for _ in range(100):
        if ready.exists():
            break
        time.sleep(0.05)
    _fresh_cache()
    return p


def test_input_holder_is_not_a_kit_consumer(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    p = _hold(tmp_path, "ot_input_holder.py", k / "s2close")
    try:
        assert G.kit_scope_refusal(str(run), mounts="") is None
        assert str(k / "s2close") in G.live_text()                          # the scan did see its open dir
    finally:
        p.kill(); p.wait()
    p = _hold(tmp_path, "other_reader.py", k / "s2close")
    try:
        assert (G.kit_scope_refusal(str(run), mounts="") or "").startswith("kit-scope:")
    finally:
        p.kill(); p.wait()


# 5. FUTURE-DATED file in the sibling and nothing else recent -> does not fire
def test_future_dated_file_does_not_count(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    f = k / "s2close" / "clock_skew.rpt"; f.write_text("x")
    y2033 = time.mktime((2033, 1, 1, 0, 0, 0, 0, 0, 0))
    os.utime(f, (y2033, y2033))
    assert G.kit_scope_refusal(str(run), NOBODY, mounts="") is None


# 6. a recent file INSIDE the target only -> kit-scope does not fire (the target's own recency is recent_write_refusal's job)
def test_recent_file_inside_the_target_only(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    (run / "results" / "new.log").write_text("x")
    assert G.kit_scope_refusal(str(run), NOBODY, mounts="") is None
    assert G.kit_scope_refusal(str(run), G.LiveText("", (), {str(run / "results")}), mounts="") is None
    assert "written in the last" in (G.recent_write_refusal(str(run)) or "")   # still refused, by the existing rule


def test_kit_root_bounds(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    (k / "s2close" / "signoff.log").write_text("running\n")
    base = run / "results" / "asap7" / "dp_kv3_pv_v8" / "base"
    assert G.kit_root_of(str(base / "5_route.odb")) == str(k)               # 6 levels up: <kit>/run/results/<tool>/<design>/base/<file>
    assert (G.kit_scope_refusal(str(base / "5_route.odb"), NOBODY, mounts="") or "").startswith("kit-scope:")
    seven = base / "sub" / "deeper"; seven.mkdir(parents=True)
    assert G.kit_root_of(str(seven)) == str(k)                              # 7 levels up (COORD 12-17)
    (seven / "g").write_text("x")
    assert G.kit_root_of(str(seven / "g")) is None                          # 8 levels up: out of reach
    assert G.kit_scope_refusal(str(k), NOBODY, mounts="") is None           # the kit root itself: nothing outside it
    for f in (k / "config.mk", k / "s2close" / "signoff.log", k / "s2close" / "steps.txt"):
        f.unlink()
    (k / "s2close").rmdir()
    (k / "x").mkdir(); (k / "x" / "new").write_text("x")
    assert G.kit_root_of(str(run)) is None                                  # no kit marker: unchanged behaviour
    assert G.kit_scope_refusal(str(run), NOBODY, mounts="") is None
    (k / "dp.queue.log").write_text("q")
    assert G.kit_root_of(str(run)) == str(k)
    assert (G.kit_scope_refusal(str(run), NOBODY, mounts="") or "").startswith("kit-scope:")


# the lane floor: a lane dir holding config.mk / a *.queue.log is never a kit root (COORD 12-17)
def test_lane_dir_is_never_a_kit_root(tmp_path, monkeypatch):
    _env(monkeypatch)
    lane = tmp_path / "srv" / "scratch2" / "claude" / "LANE"
    run = lane / "w" / "run"; run.mkdir(parents=True); (run / "a").write_text("x")
    (lane / "config.mk").write_text("x"); (lane / "lane.queue.log").write_text("q")
    (lane / "other").mkdir(); (lane / "other" / "new").write_text("x")      # recent, outside the target, inside the lane
    _age(run)
    assert G.kit_root_of(str(run)) is None
    assert G.kit_scope_refusal(str(run), NOBODY, mounts="") is None
    (lane / "w" / "config.mk").write_text("x")                              # one level below the lane: a kit
    assert G.kit_root_of(str(run)) == str(lane / "w")


# a sibling whose name extends the target's (run vs run2) is OUTSIDE the target
def test_prefix_sibling_is_outside_the_target(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    (k / "run2").mkdir(); _age(k)
    assert G.kit_scope_refusal(str(run), G.LiveText("", (), {str(k / "run2")}), mounts="").startswith("kit-scope:")
    assert G.kit_scope_refusal(str(run), NOBODY, mounts=str(k / "run2") + "\n").startswith("kit-scope:")
    (k / "run2" / "new.log").write_text("x")
    assert (G.kit_scope_refusal(str(run), NOBODY, mounts="") or "").startswith("kit-scope:")


# holder exclusion is argv-exact: a wrapper that only MENTIONS ot_input_holder.py is a consumer
def test_wrapper_mentioning_the_holder_is_not_a_holder(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    for argv in (["bash", "-c", "sleep 60; : /opt/fleet/ot_input_holder.py"], ["tail", "-f", "/dev/null", "/opt/fleet/ot_input_holder.py"]):
        p = subprocess.Popen(argv, cwd=str(k / "s2close"), stderr=subprocess.DEVNULL)
        try:
            time.sleep(0.3); _fresh_cache()
            assert (G.kit_scope_refusal(str(run), mounts="") or "").startswith("kit-scope:"), argv
        finally:
            p.kill(); p.wait()
    assert not G.input_holder_process(b"python3\0ot_input_holder.py\0hold\0", str(tmp_path))      # names no real file
    (tmp_path / "ot_input_holder.py").write_text("")
    assert G.input_holder_process(b"python3\0ot_input_holder.py\0hold\0", str(tmp_path))
    assert G.input_holder_process(str(tmp_path / "ot_input_holder.py").encode() + b"\0", "/")
    assert not G.input_holder_process(b"bash\0" + str(tmp_path / "ot_input_holder.py").encode() + b"\0", "/")


# caller exclusion is the exact caller only: the parent's cwd does not count, a grandparent's does
CHILD = """import sys
sys.path.insert(0, %r)
import ot_delete_guard as G
print(G.kit_scope_refusal(sys.argv[1], mounts=""))
"""


def test_only_the_exact_caller_is_excluded(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    child = tmp_path / "child.py"; child.write_text(CHILD % str(Path(G.__file__).parent))
    py = "%s %s %s" % (sys.executable, child, run)
    out = subprocess.run(["bash", "-c", py + "; true"], cwd=str(k / "s2close"), capture_output=True, text=True).stdout
    assert out.strip() == "None", out                                       # the parent (the caller) sits in the kit: not a consumer
    out = subprocess.run(["bash", "-c", "( cd / && %s; true ); true" % py], cwd=str(k / "s2close"), capture_output=True, text=True).stdout
    assert out.startswith("kit-scope:") and "s2close" in out, out          # the grandparent sits in the kit: a consumer


# FAIL CLOSED: an unreadable dir, a find error and a timeout refuse (kit walk and the existing recent-write scan)
def test_unreadable_sibling_refuses(tmp_path, monkeypatch):
    if os.geteuid() == 0:
        import pytest
        pytest.skip("root reads a mode-000 dir")
    _env(monkeypatch)
    k, run = kit(tmp_path)
    locked = k / "s2close" / "locked"; locked.mkdir(); (locked / "new.log").write_text("x")
    for d in (locked, k / "s2close"):
        os.utime(d, (OLD, OLD))                                             # only the file find cannot see is recent
    locked.chmod(0)
    try:
        why = G.kit_scope_refusal(str(run), NOBODY, mounts="")
        assert why and why.startswith("kit-scope:") and "could not read" in why
        monkeypatch.setattr(G, "RECENT_MIN", 15)
        assert "could not read the whole tree" in (G.recent_write_refusal(str(k / "s2close")) or "")
    finally:
        locked.chmod(0o755)


def test_find_error_and_timeout_refuse(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    real = subprocess.run

    class R:
        returncode, stdout, stderr = 1, "", "find: unknown predicate `-newermt'"
    monkeypatch.setattr(G.subprocess, "run", lambda *a, **kw: R())
    assert "find rc 1" in (G.kit_scope_refusal(str(run), NOBODY, mounts="") or "")
    assert "could not read the whole tree" in (G.recent_write_refusal(str(run), minutes=15) or "")

    def slow(*a, **kw):
        raise subprocess.TimeoutExpired(a[0], kw.get("timeout"))
    monkeypatch.setattr(G.subprocess, "run", slow)
    assert "did not finish" in (G.kit_scope_refusal(str(run), NOBODY, mounts="") or "")
    monkeypatch.setattr(G.subprocess, "run", real)
    assert G.kit_scope_refusal(str(run), NOBODY, mounts="") is None


def test_no_process_path_list_refuses(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: "")
    assert "no path list" in (G.kit_scope_refusal(str(run), mounts="") or "")


# the per-kit cache: per-file deletes inside one dir reuse it; a write elsewhere in the kit invalidates it
def test_kit_cache(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    base = run / "results" / "asap7" / "dp_kv3_pv_v8" / "base"
    (base / "a.odb").write_text("x"); _age(k)
    f1, f2 = base / "5_route.odb", base / "a.odb"
    assert G.kit_scope_refusal(str(f1), NOBODY, mounts="") is None and G.EVID["kit_scope"]["cache"] == "miss"
    f1.unlink()                                                             # the delete itself moves base/'s mtime
    assert G.kit_scope_refusal(str(f2), NOBODY, mounts="") is None and G.EVID["kit_scope"]["cache"] == "hit"
    (k / "s2close" / "signoff.log").write_text("running\n")
    assert (G.kit_scope_refusal(str(f2), NOBODY, mounts="") or "").startswith("kit-scope:")
    assert G.EVID["kit_scope"]["cache"] == "miss"
