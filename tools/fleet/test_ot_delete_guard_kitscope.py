"""KIT-SCOPE 12-17 (DISK-EPYC10, epyc9 02:45:27Z): ot-delete removed KV-PV-STRAP/relay/kv3_pv_v8/run while the kit's sibling s2close/ chain (queued
signoff.py / hold_eco_internal_run.py --base .../run/results/...) was live and written that hour.  A target inside a kit is now refused while any
other part of the kit is live or was written in the last 48 h."""
import pytest
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ot_delete_guard as G  # noqa: E402

OLD = time.time() - 72 * 3600
def nobody():
    """a FRESH process scan that saw nothing (the kit check rescans anything older than KIT_LIVE_MAX_AGE_S)"""
    return G.LiveText("", (), ())


def _env(monkeypatch, mounts=""):
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    monkeypatch.delenv("OT_GUARD_FLEET_LIVE", raising=False)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=None: mounts)
    monkeypatch.setattr(G, "counted_db_refusal", lambda t, *a, **k: None)      # fail-closed on a missing list; the rule has its own tests
    monkeypatch.setattr(G, "_sudo_find", lambda args, timeout: subprocess.CompletedProcess(["sudo"], 1, "", "sudo: a password is required"))   # no sudo unless a test says so
    G._KIT_HIT.clear()
    # FLEET-FIX 12-17: _age() ages the fixture with os.utime, which moves the ctime to now, and the 15 min recent-write rule tests ctime too: the fixture is "idle" only if the
    # guard's clock has moved on (the G.CLOCK seam; the kit-scope rule keeps its own clock, so what these tests check about it is unchanged)
    monkeypatch.setattr(G, "CLOCK", lambda: time.time() + 2 * 86400)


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


def seen(monkeypatch, *paths):
    """the process scan (taken when the kit check asks for it, i.e. after its walks) sees exactly these cwd / open-file paths"""
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: G.LiveText("", (), set(map(str, paths))))


def _sudo_paths(ev):
    return [x for v in (ev.get("sudo") or {}).values() for x in v]


# 1. POSITIVE: a sibling written now -> refused, named kit-scope, through the guard and ot-delete itself
def test_recent_sibling_refuses_the_target(tmp_path, monkeypatch, capsys):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    (k / "s2close" / "signoff.log").write_text("running\n")
    why = G.kit_scope_refusal(str(run), nobody(), mounts="")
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
    assert G.kit_scope_refusal(str(run), nobody(), mounts="") is None       # control: old and idle
    p = subprocess.Popen(["sleep", "60"], cwd=str(k / "s2close"))
    try:
        time.sleep(0.3); _fresh_cache()
        why = G.kit_scope_refusal(str(run), mounts="")
        assert why and why.startswith("kit-scope:") and "s2close" in why
        _fresh_cache()
        assert (G.refuse(str(run)) or "").startswith(("kit-scope:", "kit-consumer:"))
    finally:
        p.kill(); p.wait()
    seen(monkeypatch, k / "s2close")
    assert G.kit_scope_refusal(str(run), mounts="").startswith("kit-scope:")
    seen(monkeypatch)
    assert G.kit_scope_refusal(str(run), nobody(), mounts=str(k / "s2close") + "\n").startswith("kit-scope:")      # container mount below the kit
    assert G.kit_scope_refusal(str(run), nobody(), mounts=str(k.parent) + "\n").startswith("kit-scope:")           # container mount above the kit
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=None: None)                                  # docker did not answer
    G._CACHE.pop("mounts", None)                                                                                 # no answer fetched in this pass
    assert G.kit_scope_refusal(str(run), nobody()).startswith("kit-scope: docker did not answer")                  # cannot tell = refused


# 3. NEGATIVE: everything older than 48 h and nothing live -> allowed
def test_old_idle_kit_does_not_fire(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    (k / "flow.queue.log").write_text("done\n")
    _age(k, time.time() - (G.KIT_SCOPE_RECENT_H + 1) * 3600)
    assert G.kit_scope_refusal(str(run), nobody(), mounts="") is None
    assert G.EVID["kit_scope"]["result"] == "none"
    _fresh_cache()
    assert G.refuse(str(run)) is None


# 4. HOLDER: the only live path in the kit is a fleet ot_input_holder process -> does not fire (the same script under another name, or a copy of that name
# that is not the fleet's, does)
HOLDER = """import os, sys, time
fd = os.open(sys.argv[1], os.O_RDONLY | os.O_DIRECTORY)
open(sys.argv[2], "w").close()
time.sleep(60)
"""


def _rt_root(tmp_path, monkeypatch):
    """a deployed rt root (as on hosts where claude/rt is a symlink): <root>/<12 hex>/tools/fleet/ot_input_holder.py is a holder"""
    root = tmp_path / "hub-standby" / "rt"
    monkeypatch.setattr(G, "HOLDER_RT_ROOTS", {os.path.realpath(str(root))})
    return root


def _hold(tmp_path, sub, name, path, register=False, monkeypatch=None):
    d = (_rt_root(tmp_path, monkeypatch) / "0123456789ab" / "tools" / "fleet") if register else (tmp_path / sub)
    d.mkdir(parents=True)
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
    p = _hold(tmp_path, "fleet", "ot_input_holder.py", k / "s2close", register=True, monkeypatch=monkeypatch)
    try:
        assert G.kit_scope_refusal(str(run), mounts="") is None
        assert str(k / "s2close") in G.live_text()                          # the scan did see its open dir
    finally:
        p.kill(); p.wait()
    p = _hold(tmp_path, "fake", "ot_input_holder.py", k / "s2close")       # same name, not the fleet's script: a consumer
    try:
        assert (G.kit_scope_refusal(str(run), mounts="") or "").startswith("kit-scope:")
    finally:
        p.kill(); p.wait()
    p = _hold(tmp_path, "other", "other_reader.py", k / "s2close")
    try:
        assert (G.kit_scope_refusal(str(run), mounts="") or "").startswith("kit-scope:")
    finally:
        p.kill(); p.wait()


def test_holder_identity(tmp_path, monkeypatch):
    root = _rt_root(tmp_path, monkeypatch)
    dep = root / "0123456789ab" / "tools" / "fleet"; dep.mkdir(parents=True); h = str(dep / "ot_input_holder.py"); open(h, "w").close()
    assert G.input_holder_process(b"python3\0%s\0hold\0" % h.encode(), "/")
    assert G.input_holder_process(b"python3\0-u\0%s\0hold\0" % h.encode(), "/")          # interpreter flags before the script
    assert G.input_holder_process(b"%s\0hold\0" % h.encode(), "/")
    assert not G.input_holder_process(b"python3\0-c\0%s\0" % h.encode(), "/")              # -c takes code, not a script
    assert not G.input_holder_process(b"bash\0%s\0" % h.encode(), "/")                       # bash running it: argv[1] after a non-python argv[0]
    assert not G.input_holder_process(b"bash\0-c\0sleep 60; : %s\0" % h.encode(), "/")
    sib = os.path.join(os.path.dirname(os.path.realpath(G.__file__)), "ot_input_holder.py")    # the guard's own sibling (a lane worktree's copy): NOT a holder
    assert os.path.isfile(sib) and not G.input_holder_process(b"python3\0%s\0hold\0" % sib.encode(), "/")
    assert G.HOLDER_RT.match("/srv/opentallas-scratch2/claude/rt/0123456789ab/tools/fleet/ot_input_holder.py")
    assert G.HOLDER_RT.match("/srv/opentallas-scratch3/claude/rt/abcdef012345/tools/fleet/ot_input_holder.py")
    assert G.HOLDER_RT.match("/srv/opentallas-scratch2/claude/rt/current/tools/fleet/ot_input_holder.py")
    for bad in ("/tmp/a/rt/b/tools/fleet/ot_input_holder.py", "/home/ubuntu/scratch/rt/x/tools/fleet/ot_input_holder.py",
                "/srv/opentallas-scratch2/claude/LANE/rt/0123456789ab/tools/fleet/ot_input_holder.py",
                "/srv/opentallas-scratch2/claude/rt/deadbeef/tools/fleet/ot_input_holder.py",            # any job can create rt/deadbeef/: 12 hex or current only
                "/srv/opentallas-scratch2/claude/rt/0123456789abc/tools/fleet/ot_input_holder.py",
                "/tmp/x/ot_input_holder.py"):
        assert not G.HOLDER_RT.match(bad), bad
    fake = tmp_path / "a" / "rt" / "b" / "tools" / "fleet"; fake.mkdir(parents=True); (fake / "ot_input_holder.py").write_text("")
    assert not G.input_holder_process(b"python3\0%s\0hold\0" % str(fake / "ot_input_holder.py").encode(), "/")    # a copy outside the deploy root: a consumer


# 5. FUTURE-DATED file in the sibling and nothing else recent -> does not fire
def test_future_dated_file_does_not_count(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    f = k / "s2close" / "clock_skew.rpt"; f.write_text("x")
    y2033 = time.mktime((2033, 1, 1, 0, 0, 0, 0, 0, 0))
    os.utime(f, (y2033, y2033))
    assert G.kit_scope_refusal(str(run), nobody(), mounts="") is None


# the window is 48 h: a file 30 h old refuses, 49 h old does not
def test_window_is_48h(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    f = k / "s2close" / "day_old.log"; f.write_text("x")
    t30 = time.time() - 30 * 3600
    os.utime(f, (t30, t30))
    assert (G.kit_scope_refusal(str(run), nobody(), mounts="") or "").startswith("kit-scope:")
    t49 = time.time() - 49 * 3600
    os.utime(f, (t49, t49))
    G._KIT_HIT.clear()
    assert G.kit_scope_refusal(str(run), nobody(), mounts="") is None


# 6. a recent file INSIDE the target only -> kit-scope does not fire (the target's own recency is recent_write_refusal's job)
def test_recent_file_inside_the_target_only(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    (run / "results" / "new.log").write_text("x")
    assert G.kit_scope_refusal(str(run), nobody(), mounts="") is None
    seen(monkeypatch, run / "results")
    assert G.kit_scope_refusal(str(run), mounts="") is None
    monkeypatch.setattr(G, "CLOCK", time.time)                                # the real clock: the file written above is fresh
    assert "written in the last" in (G.recent_write_refusal(str(run)) or "")   # still refused, by the existing rule


def test_kit_root_bounds(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    (k / "s2close" / "signoff.log").write_text("running\n")
    base = run / "results" / "asap7" / "dp_kv3_pv_v8" / "base"
    assert G.kit_root_of(str(base / "5_route.odb")) == str(k)               # 6 levels up: <kit>/run/results/<tool>/<design>/base/<file>
    assert (G.kit_scope_refusal(str(base / "5_route.odb"), nobody(), mounts="") or "").startswith("kit-scope:")
    seven = base / "sub" / "deeper"; seven.mkdir(parents=True)
    assert G.kit_root_of(str(seven)) == str(k)                              # 7 levels up (COORD 12-17)
    (seven / "g").write_text("x")
    assert G.kit_root_of(str(seven / "g")) is None                          # 8 levels up: out of reach
    assert G.kit_scope_refusal(str(k), nobody(), mounts="") is None           # the kit root itself: nothing outside it
    for f in (k / "config.mk", k / "s2close" / "signoff.log", k / "s2close" / "steps.txt"):
        f.unlink()
    (k / "s2close").rmdir()
    (k / "x").mkdir(); (k / "x" / "new").write_text("x")
    assert G.kit_root_of(str(run)) is None                                  # no kit marker: unchanged behaviour
    assert G.kit_scope_refusal(str(run), nobody(), mounts="") is None
    (k / "dp.queue.log").write_text("q")
    assert G.kit_root_of(str(run)) == str(k)
    assert (G.kit_scope_refusal(str(run), nobody(), mounts="") or "").startswith("kit-scope:")


# every marker level counts (COORD 12-17): a target that carries its own config.mk copy still has its outer kit judged
def test_every_marker_level_is_checked(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    (run / "config.mk").write_text("copy\n"); _age(k)
    assert G.kit_roots_of(str(run)) == [str(run), str(k)]
    assert G.kit_scope_refusal(str(run), nobody(), mounts="") is None         # idle
    (k / "s2close" / "signoff.log").write_text("running\n")
    assert (G.kit_scope_refusal(str(run), nobody(), mounts="") or "").startswith("kit-scope: kit %s " % k)
    G._KIT_HIT.clear()
    inner = run / "results"                                                 # target below an inner kit (run/) inside an outer kit (k)
    assert (G.kit_scope_refusal(str(inner), nobody(), mounts="") or "").startswith("kit-scope: kit %s " % k)


# the lane floor: a lane dir holding config.mk / a *.queue.log is never a kit root (COORD 12-17)
def test_lane_dir_is_never_a_kit_root(tmp_path, monkeypatch):
    _env(monkeypatch)
    lane = tmp_path / "srv" / "scratch2" / "claude" / "LANE"
    run = lane / "w" / "run"; run.mkdir(parents=True); (run / "a").write_text("x")
    (lane / "config.mk").write_text("x"); (lane / "lane.queue.log").write_text("q")
    (lane / "other").mkdir(); (lane / "other" / "new").write_text("x")      # recent, outside the target, inside the lane
    _age(run)
    assert G.kit_root_of(str(run)) is None
    assert G.kit_scope_refusal(str(run), nobody(), mounts="") is None
    (lane / "w" / "config.mk").write_text("x")                              # one level below the lane: a kit
    assert G.kit_root_of(str(run)) == str(lane / "w")


# container mounts: a mount of the lane dir is above the kit (refused); a mount above the lane dir is too broad (ignored)
def test_mount_floor(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    lane = k.parent.parent
    assert G.kit_scope_refusal(str(run), nobody(), mounts=str(lane) + "\n").startswith("kit-scope:")
    assert G.kit_scope_refusal(str(run), nobody(), mounts=str(lane.parent) + "\n") is None


# a sibling whose name extends the target's (run vs run2) is OUTSIDE the target
def test_prefix_sibling_is_outside_the_target(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    (k / "run2").mkdir(); _age(k)
    seen(monkeypatch, k / "run2")
    assert G.kit_scope_refusal(str(run), mounts="").startswith("kit-scope:")
    seen(monkeypatch)
    assert G.kit_scope_refusal(str(run), nobody(), mounts=str(k / "run2") + "\n").startswith("kit-scope:")
    (k / "run2" / "new.log").write_text("x")
    assert (G.kit_scope_refusal(str(run), nobody(), mounts="") or "").startswith("kit-scope:")


# symlinks are not followed by the walk: one leading OUT of the kit to a directory, or to a fresh file, refuses -- at any depth (re-review F1)
def _away(tmp_path, fresh=True):
    away = tmp_path / "elsewhere" / "s2close"; away.mkdir(parents=True)
    f = away / "signoff.log"; f.write_text("fresh")
    if not fresh:
        _age(tmp_path / "elsewhere")
    return away, f


def test_symlinked_dir_outside_the_kit_refuses(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    away, f = _away(tmp_path)
    (k / "s2close" / "steps.txt").unlink(); (k / "s2close").rmdir()
    (k / "s2close").symlink_to(away)                                        # the top-level sibling itself
    assert G.kit_root_of(str(run)) == str(k)
    why = G.kit_scope_refusal(str(run), nobody(), mounts="")
    assert why and why.startswith("kit-scope:") and "leads to a directory outside the kit" in why


def test_deep_symlink_probes_refuse(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    away, f = _away(tmp_path)
    x = run / "x"; x.mkdir(); _age(k)
    (k / "s2close" / "i1").symlink_to(away)                                 # probe 1: a dir link below a sibling
    assert "leads to a directory outside the kit" in (G.kit_scope_refusal(str(run), nobody(), mounts="") or "")
    (k / "s2close" / "i1").unlink()
    (k / "s2close" / "lnk").symlink_to(f)                                   # probe 2: a link to a fresh file outside the kit
    assert "leads to a file outside the kit written in the last" in (G.kit_scope_refusal(str(run), nobody(), mounts="") or "")
    (k / "s2close" / "lnk").unlink()
    (run / "y").symlink_to(away)                                            # probe 3: a dir link beside the target, one level down
    assert "leads to a directory outside the kit" in (G.kit_scope_refusal(str(x), nobody(), mounts="") or "")
    (run / "y").unlink()
    assert G.kit_scope_refusal(str(x), nobody(), mounts="") is None


def test_benign_symlinks_do_not_refuse(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    away, f = _away(tmp_path, fresh=False)
    (k / "s2close" / "old").symlink_to(f)                                   # a link to an OLD file outside the kit
    (k / "s2close" / "inside").symlink_to(run / "results")                  # a link inside the kit: the walk covers it
    (k / "s2close" / "dangling").symlink_to(tmp_path / "gone")              # nothing behind it
    assert G.kit_scope_refusal(str(run), nobody(), mounts="") is None
    loop = k / "s2close" / "loop"; loop.symlink_to(loop)                    # cannot be resolved: refused
    assert "cannot be resolved" in (G.kit_scope_refusal(str(run), nobody(), mounts="") or "")
    loop.unlink()
    (run / "out").symlink_to(away)                                          # a link INSIDE the target is the target's business
    assert G.kit_scope_refusal(str(run), nobody(), mounts="") is None


def test_dot_queue_log_and_unlistable_dir_mark_a_kit(tmp_path, monkeypatch):
    _needs_non_root()
    _env(monkeypatch)
    lane = tmp_path / "srv" / "scratch2" / "claude" / "LANE"
    k = lane / "relay" / "kit"; run = k / "run"; run.mkdir(parents=True)
    assert G.kit_root_of(str(run)) is None
    (k / ".hidden.queue.log").write_text("q")
    assert G.kit_root_of(str(run)) == str(k)
    (k / ".hidden.queue.log").unlink()
    k.chmod(0o300)                                                          # write + search, no read: cannot be listed
    try:
        assert G.kit_root_of(str(run)) == str(k)
        why = G.kit_scope_refusal(str(run), nobody(), mounts="")
        assert why and "cannot be listed" in why
    finally:
        k.chmod(0o755)


# holder exclusion is argv-exact: a wrapper that only MENTIONS ot_input_holder.py is a consumer
def test_wrapper_mentioning_the_holder_is_not_a_holder(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    for argv in (["bash", "-c", "sleep 60; : /opt/fleet/ot_input_holder.py"], ["tail", "-f", "/dev/null", "/opt/fleet/ot_input_holder.py"]):
        p = subprocess.Popen(argv, cwd=str(k / "s2close"), stderr=subprocess.DEVNULL, start_new_session=True)
        try:
            time.sleep(0.3); _fresh_cache()
            assert (G.kit_scope_refusal(str(run), mounts="") or "").startswith("kit-scope:"), argv
        finally:
            os.killpg(p.pid, 9); p.wait()                                   # the group this test started (bash's own sleep child included)


# only THIS process is excluded: the parent (a stage-2 driver shell calling ot-delete from s2close) and every further ancestor count
CHILD = """import os, sys
sys.path.insert(0, %r)
import ot_delete_guard as G
if len(sys.argv) > 2:
    os.chdir(sys.argv[2])
print(G.kit_scope_refusal(sys.argv[1], mounts=""))
"""


def test_only_this_process_is_excluded(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    child = tmp_path / "child.py"; child.write_text(CHILD % str(Path(G.__file__).parent))
    py = "%s %s %s" % (sys.executable, child, run)
    out = subprocess.run(["bash", "-c", py + "; true"], cwd=str(k / "s2close"), capture_output=True, text=True).stdout
    assert out.startswith("kit-scope:") and "s2close" in out, out          # the parent (a driver shell) sits in the kit: a consumer
    out = subprocess.run(["bash", "-c", "( cd / && %s; true ); true" % py], cwd=str(k / "s2close"), capture_output=True, text=True).stdout
    assert out.startswith("kit-scope:") and "s2close" in out, out          # the grandparent sits in the kit: a consumer
    out = subprocess.run(["bash", "-c", "%s %s; true" % (py, k / "s2close")], cwd="/", capture_output=True, text=True).stdout
    assert out.strip() == "None", out                                       # only the guard process itself sits in the kit: not a consumer


# FAIL CLOSED with a root retry (COORD 12-17): an unreadable dir is re-walked with sudo -n find; refused only when that fails too
def _locked(k, recent):
    locked = k / "s2close" / "locked"; locked.mkdir()
    f = locked / "data.log"; f.write_text("x")
    if not recent:
        os.utime(f, (OLD, OLD))
    for d in (locked, k / "s2close"):
        os.utime(d, (OLD, OLD))
    locked.chmod(0)
    return locked


def _root_reads(locked):
    """a stand-in for sudo -n find: the same walk with the locked dir readable (as root would read it)"""
    def sudo_find(args, timeout):
        locked.chmod(0o755)
        try:
            return subprocess.run(["find"] + args, capture_output=True, text=True, timeout=timeout)
        finally:
            locked.chmod(0)
    return sudo_find


def _needs_non_root():
    if os.geteuid() == 0:
        import pytest
        pytest.skip("root reads a mode-000 dir")


def test_unreadable_dir_without_sudo_refuses(tmp_path, monkeypatch):
    _needs_non_root()
    _env(monkeypatch)
    k, run = kit(tmp_path)
    locked = _locked(k, recent=False)
    try:
        why = G.kit_scope_refusal(str(run), nobody(), mounts="")
        assert why and why.startswith("kit-scope:") and "could not read" in why and "sudo -n find rc 1" in why
        assert any("locked" in x for x in _sudo_paths(G.EVID["kit_scope"]))     # the path that needed root is logged
        monkeypatch.setattr(G, "RECENT_MIN", 15)
        assert "could not read the whole tree" in (G.recent_write_refusal(str(k / "s2close")) or "")

        def no_sudo(args, timeout):
            raise FileNotFoundError("sudo")
        monkeypatch.setattr(G, "_sudo_find", no_sudo)
        assert "sudo -n find failed" in (G.kit_scope_refusal(str(run), nobody(), mounts="") or "")
    finally:
        locked.chmod(0o755)


def test_unreadable_dir_readable_via_sudo_continues(tmp_path, monkeypatch):
    _needs_non_root()
    _env(monkeypatch)
    k, run = kit(tmp_path)
    locked = _locked(k, recent=False)
    monkeypatch.setattr(G, "_sudo_find", _root_reads(locked))
    try:
        assert G.kit_scope_refusal(str(run), nobody(), mounts="") is None     # idle kit: allowed after the root re-walk
        assert G.EVID["kit_scope"].get("sudo_ok") and any("locked" in x for x in _sudo_paths(G.EVID["kit_scope"]))
        monkeypatch.setattr(G, "RECENT_MIN", 15)
        assert G.recent_write_refusal(str(k / "s2close")) is None
        assert G.EVID["recent"].get("sudo_ok")
    finally:
        locked.chmod(0o755)
    (locked / "data.log").write_text("fresh"); os.utime(locked, (OLD, OLD)); os.utime(k / "s2close", (OLD, OLD))
    locked.chmod(0)
    try:
        why = G.kit_scope_refusal(str(run), nobody(), mounts="")              # a recent file found only by the root walk refuses
        assert why and "was written in the last" in why and "locked/data.log" in why
        monkeypatch.setattr(G, "CLOCK", time.time)                            # the real clock: data.log was written just now
        assert "written in the last" in (G.recent_write_refusal(str(k / "s2close")) or "")
    finally:
        locked.chmod(0o755)


def test_find_error_and_timeout_refuse(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    real = subprocess.run

    class R:
        returncode, stdout, stderr = 1, "", "find: unknown predicate `-newermt'"
    monkeypatch.setattr(G.subprocess, "run", lambda *a, **kw: R())         # find AND sudo -n find fail
    assert "find rc 1" in (G.kit_scope_refusal(str(run), nobody(), mounts="") or "")
    assert "could not read the whole tree" in (G.recent_write_refusal(str(run), minutes=15) or "")

    def slow(*a, **kw):
        raise subprocess.TimeoutExpired(a[0], kw.get("timeout"))
    monkeypatch.setattr(G.subprocess, "run", slow)
    assert "did not finish" in (G.kit_scope_refusal(str(run), nobody(), mounts="") or "")

    def boom(*a, **kw):
        raise OSError("no find binary")
    monkeypatch.setattr(G.subprocess, "run", boom)
    assert "could not read the whole kit (failed (OSError))" in (G.kit_scope_refusal(str(run), nobody(), mounts="") or "")
    monkeypatch.setattr(G.subprocess, "run", real)
    assert G.kit_scope_refusal(str(run), nobody(), mounts="") is None


def test_no_process_path_list_refuses(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: "")
    assert "no path list" in (G.kit_scope_refusal(str(run), mounts="") or "")


# the cache only short-circuits toward REFUSE: writes within the TTL that change no dir mtime, or land on the target's own chain, are still seen
def test_cache_never_allows(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    base = run / "results" / "asap7" / "dp_kv3_pv_v8" / "base"
    tgt = base / "5_route.odb"
    assert G.kit_scope_refusal(str(run), nobody(), mounts="") is None
    with open(k / "s2close" / "steps.txt", "a") as f:                       # append to an existing old file: no dir mtime moves
        f.write("more\n")
    assert (G.kit_scope_refusal(str(run), nobody(), mounts="") or "").startswith("kit-scope:")
    _age(k); G._KIT_HIT.clear()
    assert G.kit_scope_refusal(str(run), nobody(), mounts="") is None
    (k / "new.queue.log").write_text("q")                                   # a new file in the kit root itself
    assert (G.kit_scope_refusal(str(run), nobody(), mounts="") or "").startswith("kit-scope:")
    _age(k); G._KIT_HIT.clear()
    assert G.kit_scope_refusal(str(tgt), nobody(), mounts="") is None
    (run / "2_floorplan.log").write_text("x")                               # a new file on the target's own chain
    assert (G.kit_scope_refusal(str(tgt), nobody(), mounts="") or "").startswith("kit-scope:")
    assert G.kit_scope_refusal(str(tgt), nobody(), mounts="").startswith("kit-scope:")
    assert G.EVID["kit_scope"]["cache"] == "hit"                            # the remembered recent file refuses without a walk


# the kit check never judges liveness on an old scan (re-review F4): a stale ptext / mount list is replaced by a fresh one
def test_stale_scan_and_mounts_are_not_trusted(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    p = subprocess.Popen(["sleep", "60"], cwd=str(k / "s2close"))
    try:
        time.sleep(0.3); _fresh_cache()                                     # (the module's own scan cache may hold one from the previous test)
        stale = G.LiveText("", (), ()); stale.t = time.monotonic() - 3600       # kit_slim's scan from the start of its pass: the process is not in it
        why = G.kit_scope_refusal(str(run), stale, mounts="")
        assert why and why.startswith("kit-scope:") and "s2close" in why
        early = G.LiveText("", (), ())                                       # a scan taken before the walks started is never trusted either
        assert (G.kit_scope_refusal(str(run), early, mounts="") or "").startswith("kit-scope:")
    finally:
        p.kill(); p.wait()
    G._CACHE["mounts"] = (time.monotonic() - 3600, "")                           # an hour-old "no containers"
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=None: str(k / "s2close") + "\n")
    assert (G.kit_scope_refusal(str(run), nobody()) or "").startswith("kit-scope: a running container mounts")
    G._CACHE["mounts"] = (time.monotonic(), "")                                  # even a seconds-old list from before the walk is fetched again
    assert (G.kit_scope_refusal(str(run), nobody()) or "").startswith("kit-scope: a running container mounts")
    G._CACHE["mounts"] = (time.monotonic(), "")                                  # the pre-rm recheck (no walk) reuses a list this fresh
    assert G.kit_live_refusal(str(run), nobody()) is None


# ot-delete repeats the LIVE part just before the rm (re-review F3): a process that starts in s2close after refuse() stops the delete
def test_ot_delete_rechecks_the_kit_before_rm(tmp_path, monkeypatch, capsys):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    import importlib.util
    sp = importlib.util.spec_from_loader("ot_delete", importlib.machinery.SourceFileLoader("ot_delete", str(Path(G.__file__).with_name("ot-delete"))))
    od = importlib.util.module_from_spec(sp); sp.loader.exec_module(od)
    monkeypatch.setattr(od, "manifest", lambda t: None); monkeypatch.setattr(od, "predelete", lambda t: None)
    procs = []

    class Late:
        def __getattr__(self, name):
            return getattr(G, name)

        def refuse(self, t, *a, **kw):
            why = G.refuse(t, *a, **kw)
            procs.append(subprocess.Popen(["sleep", "60"], cwd=str(k / "s2close")))   # the consumer appears after the verdict
            time.sleep(0.3)
            return why
    removed = []
    try:
        assert od.main([str(run)], guard=Late(), rmtree=removed.append) == 0
    finally:
        for p in procs:
            p.kill(); p.wait()
    out = capsys.readouterr().out
    assert removed == [] and ("SKIP %s: kit-scope:" % run in out or "SKIP %s: kit-consumer:" % run in out), out      # the consumer check (PR-REVIEW-276) also repeats before the rm


# the root re-walk is non-interactive (sudo -n, as sudo_rm) and only a clean exit counts (U1, U5)
def test_sudo_seam_is_non_interactive(monkeypatch):
    seen = []
    monkeypatch.setattr(G.subprocess, "run", lambda argv, **kw: seen.append(argv) or subprocess.CompletedProcess(argv, 0, "", ""))
    G._sudo_find(["/x", "-type", "f"], 5)
    assert seen[0][:5] == ["sudo", "-n", "env", "LC_ALL=C", "find"]           # non-interactive, and English messages for the error matchers


def test_partial_sudo_output_is_not_a_full_walk(tmp_path, monkeypatch):
    _needs_non_root()
    _env(monkeypatch)
    k, run = kit(tmp_path)
    locked = _locked(k, recent=True)
    monkeypatch.setattr(G, "_sudo_find", lambda args, timeout: subprocess.CompletedProcess(["sudo"], 1, "\0", "find: '/x': Permission denied"))
    try:
        assert "sudo -n find rc 1" in (G.kit_scope_refusal(str(run), nobody(), mounts="") or "")
        monkeypatch.setattr(G, "RECENT_MIN", 15)
        assert "could not read the whole tree" in (G.recent_write_refusal(str(k / "s2close")) or "")
    finally:
        locked.chmod(0o755)


# a deployed holder under a symlinked rt root (claude/rt -> /home/ubuntu/hub-standby/rt) is still a holder; a non-rt name under that root is not
def test_holder_under_a_symlinked_rt_root(tmp_path, monkeypatch):
    root = tmp_path / "hub-standby" / "rt"
    good = root / "0123456789ab" / "tools" / "fleet"; good.mkdir(parents=True); (good / "ot_input_holder.py").write_text("")
    bad = root / "deadbeef" / "tools" / "fleet"; bad.mkdir(parents=True); (bad / "ot_input_holder.py").write_text("")
    monkeypatch.setattr(G, "HOLDER_RT_ROOTS", {str(root)})
    assert G.input_holder_process(b"python3\0%s\0hold\0" % str(good / "ot_input_holder.py").encode(), "/")
    assert not G.input_holder_process(b"python3\0%s\0hold\0" % str(bad / "ot_input_holder.py").encode(), "/")
    monkeypatch.setattr(G, "HOLDER_RT_ROOTS", set())
    assert not G.input_holder_process(b"python3\0%s\0hold\0" % str(good / "ot_input_holder.py").encode(), "/")


# a marker counts by NAME, whatever it is (re-review F1): each odd marker with a sibling written seconds earlier refuses
def test_odd_markers_still_mark_the_kit(tmp_path, monkeypatch):
    _env(monkeypatch)
    lane = tmp_path / "srv" / "scratch2" / "claude" / "LANE"
    shapes = {
        "config_to_missing": lambda k: (k / "config.mk").symlink_to(k / "no_such_file"),
        "s2close_to_missing": lambda k: (k / "s2close").symlink_to(k / "no_such_dir"),
        "config_loop": lambda k: (k / "config.mk").symlink_to(k / "config.mk"),
        "config_is_dir": lambda k: (k / "config.mk").mkdir(),
        "s2close_is_file": lambda k: (k / "s2close").write_text("x"),
    }
    for name, make in shapes.items():
        k = lane / "relay" / name; run = k / "run"; run.mkdir(parents=True); (run / "a").write_text("x")
        make(k)
        _age(run)
        (k / "sib").mkdir(); (k / "sib" / "fresh.log").write_text("written seconds ago")
        assert G.kit_root_of(str(run)) == str(k), name
        why = G.kit_scope_refusal(str(run), nobody(), mounts="")
        assert why and why.startswith("kit-scope:"), (name, why)


# the live check runs LAST (re-review F2): a consumer that starts in the kit while the walk runs is seen
def test_process_started_during_the_walk_refuses(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    real, procs = G.run_find, []

    def slow_walk(args, cap, ev):
        if not procs:
            procs.append(subprocess.Popen(["sleep", "60"], cwd=str(k / "s2close")))
            time.sleep(0.3)
        return real(args, cap, ev)
    monkeypatch.setattr(G, "run_find", slow_walk)
    try:
        before = G.live_text(ttl=0)                                          # a scan taken (and cached) just before the walk: the process is not in it
        why = G.kit_scope_refusal(str(run), before, mounts="")
        assert why and why.startswith("kit-scope:") and "s2close" in why, why
    finally:
        for p in procs:
            p.kill(); p.wait()


# the pre-rm recheck (kit_live_refusal) covers every kit level, refuses on no docker answer and on no path list (MD, MJ, MI)
def test_kit_live_refusal_every_level_and_fail_closed(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    (run / "config.mk").write_text("copy\n")                               # an inner kit: run/ itself; the outer kit holds s2close
    x = run / "results"
    seen(monkeypatch, k / "s2close")
    assert (G.kit_live_refusal(str(x)) or "").startswith("kit-scope: kit %s is in use" % k)
    seen(monkeypatch)
    assert G.kit_live_refusal(str(x)) is None
    G._CACHE.pop("mounts", None)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=None: None)
    assert (G.kit_live_refusal(str(x)) or "").startswith("kit-scope: docker did not answer")
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=None: "")
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: "")                 # a scan with no path list
    assert "no path list" in (G.kit_live_refusal(str(x)) or "")


# a link whose target cannot be reached for permission is NOT dangling: refused (MH)
def test_permission_denied_link_is_not_dangling(tmp_path, monkeypatch):
    _needs_non_root()
    _env(monkeypatch)
    k, run = kit(tmp_path)
    locked = tmp_path / "elsewhere" / "locked"; locked.mkdir(parents=True); (locked / "f").write_text("x")
    (k / "s2close" / "plink").symlink_to(locked / "f")
    locked.chmod(0)
    try:
        assert "cannot be resolved" in (G.kit_scope_refusal(str(run), nobody(), mounts="") or "")
    finally:
        locked.chmod(0o755)


# B1: another user's process (EACCES on /proc/<pid>/cwd and fd) is re-read as root; when that cannot be done, nothing is "not used"
def _hidden_pid():
    """a process this user may not read (pid 1 for a non-root user)"""
    if os.geteuid() == 0:
        import pytest
        pytest.skip("root reads every process")
    try:
        os.readlink("/proc/1/cwd")
    except PermissionError:
        return 1
    import pytest
    pytest.skip("pid 1 is readable here")


def test_other_users_process_is_read_as_root(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    pid = _hidden_pid()
    monkeypatch.setattr(G, "_sudo_proc", lambda paths, timeout: subprocess.CompletedProcess(
        ["sudo"], 0, "/proc/%d/cwd %s\n/proc/%d/fd \n/proc/%d/fd/3 %s\n" % (pid, k / "s2close", pid, pid, k / "s2close" / "steps.txt"), ""))
    _fresh_cache()
    assert (G.kit_scope_refusal(str(run), mounts="") or "").startswith("kit-scope: kit %s is in use" % k)
    assert (G.kit_live_refusal(str(run), mounts="") or "").startswith("kit-scope: kit %s is in use" % k)
    assert "a running process or container uses it" in (G.live_usage_refusal(str(k / "s2close"), fresh=True) or "")   # the target's own check too
    assert G.EVID["proc_hidden"]["read_as_root"] >= 1


def test_no_sudo_while_processes_are_hidden_refuses(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    _hidden_pid()
    monkeypatch.setattr(G, "_sudo_proc", lambda paths, timeout: subprocess.CompletedProcess(["sudo"], 1, "", "sudo: a password is required"))
    _fresh_cache()
    assert "cannot read other users' processes even as root" in (G.kit_scope_refusal(str(run), mounts="") or "")
    assert "cannot read other users' processes even as root" in (G.kit_live_refusal(str(run), mounts="") or "")
    assert "even as root" in (G.live_usage_refusal(str(k / "s2close"), fresh=True) or "")
    def boom(paths, timeout):
        raise FileNotFoundError("sudo")
    monkeypatch.setattr(G, "_sudo_proc", boom)
    _fresh_cache()
    assert "sudo -n find failed" in (G.kit_live_refusal(str(run), mounts="") or "")
    # a process that exited between the two reads is not a failure
    monkeypatch.setattr(G, "_sudo_proc", lambda paths, timeout: subprocess.CompletedProcess(
        ["sudo"], 1, "/proc/1/cwd /\n", "find: '/proc/99999999/cwd': No such file or directory"))
    _fresh_cache()
    assert G.kit_live_refusal(str(run), mounts="") is None


def test_sudo_proc_seam_is_non_interactive(monkeypatch):
    seen_argv = []
    monkeypatch.setattr(G.subprocess, "run", lambda argv, **kw: seen_argv.append(argv) or subprocess.CompletedProcess(argv, 0, "", ""))
    G._sudo_proc(["/proc/1/cwd", "/proc/1/fd"], 5)
    assert seen_argv[0][:5] == ["sudo", "-n", "env", "LC_ALL=C", "find"] and "-maxdepth" in seen_argv[0]


def test_real_root_consumer_is_seen(tmp_path, monkeypatch):
    """end to end with the host's sudo: a root process sitting in s2close/ refuses (skipped where sudo -n is not available)"""
    _env(monkeypatch)
    k, run = kit(tmp_path)
    _hidden_pid()
    if subprocess.run(["sudo", "-n", "true"], capture_output=True).returncode != 0:
        import pytest
        pytest.skip("no passwordless sudo here")
    pidfile = tmp_path / "root_sleep.pid"
    p = subprocess.Popen(["sudo", "-n", "sh", "-c", "echo $$ > '%s'; cd '%s' && exec sleep 30" % (pidfile, k / "s2close")])
    try:
        for _ in range(50):
            if pidfile.exists() and pidfile.read_text().strip():
                break
            time.sleep(0.1)
        time.sleep(0.2); _fresh_cache()
        assert (G.kit_scope_refusal(str(run), mounts="") or "").startswith("kit-scope: kit %s is in use" % k)
        assert (G.kit_live_refusal(str(run), mounts="") or "").startswith("kit-scope:")
    finally:
        root_pid = pidfile.read_text().strip() if pidfile.exists() else ""
        if root_pid.isdigit():
            subprocess.run(["sudo", "-n", "kill", root_pid], capture_output=True)       # the exact root process this test started (sh exec'd into sleep)
        p.wait()


# a kit marker created after the verdict: the pre-rm recheck sees more kit levels than refuse() did
def test_new_marker_after_the_verdict_refuses(tmp_path, monkeypatch, capsys):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    assert G.kit_live_refusal(str(run), nobody(), mounts="", levels=[str(k)]) is None
    (k.parent / "late.queue.log").write_text("q")                           # relay/ becomes a second kit level
    assert "kit marker appeared after the verdict" in (G.kit_live_refusal(str(run), nobody(), mounts="", levels=[str(k)]) or "")
    (k.parent / "late.queue.log").unlink()
    import importlib.util
    sp = importlib.util.spec_from_loader("ot_delete", importlib.machinery.SourceFileLoader("ot_delete", str(Path(G.__file__).with_name("ot-delete"))))
    od = importlib.util.module_from_spec(sp); sp.loader.exec_module(od)
    monkeypatch.setattr(od, "manifest", lambda t: None); monkeypatch.setattr(od, "predelete", lambda t: None)

    class Late:
        def __getattr__(self, name):
            return getattr(G, name)

        def refuse(self, t, *a, **kw):
            why = G.refuse(t, *a, **kw)
            (k.parent / "late.queue.log").write_text("q")                   # the marker appears after the verdict
            return why
    removed = []
    assert od.main([str(run)], guard=Late(), rmtree=removed.append) == 0
    out = capsys.readouterr().out
    assert removed == [] and "kit marker appeared after the verdict" in out, out


# a link from inside the kit to a SIBLING of the kit leads outside the kit
def test_link_to_a_sibling_of_the_kit_refuses(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    other = k.parent / "kv3_pv_v9"; other.mkdir(); (other / "f").write_text("x"); _age(other)
    (k / "s2close" / "peer").symlink_to(other)
    assert "leads to a directory outside the kit" in (G.kit_scope_refusal(str(run), nobody(), mounts="") or "")


# round 7 F4: the recheck compares the kit LEVELS, not their number: one marker gone and another at a new level is a new kit
def test_swapped_kit_level_refuses(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    assert G.kit_roots_of(str(run)) == [str(k)]
    (k / "config.mk").unlink(); (k / "s2close" / "steps.txt").unlink(); (k / "s2close").rmdir()
    (k.parent / "late.queue.log").write_text("q")                           # same count (1), different level
    assert G.kit_roots_of(str(run)) == [str(k.parent)]
    why = G.kit_live_refusal(str(run), nobody(), mounts="", levels=[str(k)])
    assert why and "kit level %s was not judged" % k.parent in why and "recent:" in why, why     # its recency was judged too (late.queue.log is new)


# round 7 F3: within 20 s of boot (a small monotonic clock) the first scan is a real scan, not the empty initial cache entry
def test_first_scan_near_boot_is_real(monkeypatch):
    import importlib.util
    sp = importlib.util.spec_from_file_location("ot_delete_guard_boot", G.__file__)
    g2 = importlib.util.module_from_spec(sp); sp.loader.exec_module(g2)
    monkeypatch.setattr(g2.time, "monotonic", lambda: 5.0)
    v = g2.live_text()
    assert hasattr(v, "kit_paths") and len(v) > 0 and v.kit_paths


# round 7 F1: a process whose LEADER thread exited (pthread_exit) keeps running in a worker thread; its cwd / fds are read from task/<tid>/
LEADER_EXIT = """import ctypes, os, sys, threading, time
os.chdir(sys.argv[1])
threading.Thread(target=lambda: time.sleep(60)).start()
open(sys.argv[2], "w").write("ready")
ctypes.CDLL(None).pthread_exit(None)
"""


def test_process_with_exited_leader_is_seen(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    script = tmp_path / "leader_exit.py"; script.write_text(LEADER_EXIT)
    ready = tmp_path / "leader.ready"
    p = subprocess.Popen([sys.executable, str(script), str(k / "s2close"), str(ready)])
    try:
        for _ in range(100):
            if ready.exists():
                break
            time.sleep(0.05)
        time.sleep(0.2)
        try:
            os.readlink("/proc/%d/cwd" % p.pid)
            import pytest
            pytest.skip("the leader did not exit here")
        except FileNotFoundError:
            pass
        _fresh_cache()
        assert (G.kit_scope_refusal(str(run), mounts="") or "").startswith("kit-scope: kit %s is in use" % k)
        assert (G.kit_live_refusal(str(run), mounts="") or "").startswith("kit-scope:")
    finally:
        p.kill(); p.wait()                                                  # the exact pid this test started


def test_hidden_process_with_exited_leader_is_read_through_its_threads(tmp_path, monkeypatch):
    """the root re-read: no <pid>/cwd for the hidden pid -> its task/<tid>/ entries are read as root too"""
    _env(monkeypatch)
    k, run = kit(tmp_path)
    pid = _hidden_pid()
    tid = sorted(os.listdir("/proc/%d/task" % pid))[0]
    calls = []

    def root(paths, timeout):
        calls.append(list(paths))
        if any("/task/" in x for x in paths):
            return subprocess.CompletedProcess(["sudo"], 1, "/proc/%d/task/%s/cwd %s\n" % (pid, tid, k / "s2close"),
                                               "find: '/proc/%d/task/%s/cwd': No such file or directory" % (pid, pid))
        return subprocess.CompletedProcess(["sudo"], 1, "/proc/%d/fd \n" % pid, "find: '/proc/%d/cwd': No such file or directory" % pid)
    monkeypatch.setattr(G, "_sudo_proc", root)
    _fresh_cache()
    assert (G.kit_live_refusal(str(run), mounts="") or "").startswith("kit-scope: kit %s is in use" % k)
    assert any("/proc/%d/task/%s/cwd" % (pid, tid) in c for c in calls)


# round 7 F2: a root re-read with SOME output plus a real (non-ENOENT) error is blind; a hidden process holding a file open in the kit counts
def test_partial_root_reread_with_a_real_error_is_blind(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    _hidden_pid()
    monkeypatch.setattr(G, "_sudo_proc", lambda paths, timeout: subprocess.CompletedProcess(
        ["sudo"], 1, "/proc/1/cwd /\n", "find: '/proc/1/fd': Permission denied"))
    _fresh_cache()
    assert "cannot read other users' processes even as root" in (G.kit_live_refusal(str(run), mounts="") or "")


def test_hidden_process_with_an_open_file_in_the_kit(tmp_path, monkeypatch):
    _env(monkeypatch)
    k, run = kit(tmp_path)
    pid = _hidden_pid()
    monkeypatch.setattr(G, "_sudo_proc", lambda paths, timeout: subprocess.CompletedProcess(
        ["sudo"], 0, "/proc/%d/cwd /\n/proc/%d/fd \n/proc/%d/fd/7 %s\n" % (pid, pid, pid, k / "s2close" / "steps.txt"), ""))
    _fresh_cache()
    assert (G.kit_live_refusal(str(run), mounts="") or "").startswith("kit-scope: kit %s is in use" % k)


# OWNER RULE 6 (COORD 12-18): the default delete guard no longer applies the marker / 48 h kit recency / copied-data ctime holds.  These tests exercise those rules as
# the opt-in rules they now are (G.KEEP_MARKERS, G.KIT_SCOPE_RECENT_H, G.RECENT_CTIME; OT_GUARD_KEEP_MARKERS=1 etc. in the environment).
@pytest.fixture(autouse=True)
def _rule6_opt_in(monkeypatch):
    monkeypatch.setattr(G, "KEEP_MARKERS", True)
    monkeypatch.setattr(G, "KIT_SCOPE_RECENT_H", 48.0)
    monkeypatch.setattr(G, "RECENT_CTIME", True)
