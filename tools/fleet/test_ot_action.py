"""TOOL-CAS 11-29: ot_action.py caches a stage by its discovered read set, relocates W / roots, sandboxes writes, refuses impure actions.
Mutation tests: every input class the key claims to cover (a file read indirectly, a listed directory, a probed path, an env var, the
pre-state of W, a tool file under an rt root) is changed and must turn a hit into a miss; an unchanged rt under a new path must still hit."""
import json
import os
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_action as A  # noqa: E402
import ot_cas as CAS  # noqa: E402

TOOL = HERE / "ot_action.py"
need_strace = pytest.mark.skipif(not shutil.which("strace"), reason="strace not installed")

STAGE_PY = r'''
import glob, json, os, sys
src, rt, w = sys.argv[1], sys.argv[2], sys.argv[3]
plan = json.load(open(os.path.join(src, "plan.json")))
lib = open(os.path.join(rt, "tools", "lib.txt")).read().strip()
rows = sorted(os.path.basename(p) for p in glob.glob(os.path.join(src, "rows", "*.row")))
flag = os.path.exists(os.path.join(src, "optional.flag"))
pre = open(os.path.join(w, "rtl", "kit_rtl.f")).read() if os.path.exists(os.path.join(w, "rtl", "kit_rtl.f")) else "none"
os.makedirs(os.path.join(w, "gen"), exist_ok=True)
with open(os.path.join(w, "gen", "config.mk"), "w") as fh:
    fh.write(f"KIT={w}/gen\nPLAN={plan['v']}\nLIB={lib}\nROWS={','.join(rows)}\nFLAG={flag}\nENV={os.environ.get('OT_KNOB', '')}\nPRE={pre}\n")
open(os.path.join(w, "gen", "blob.bin"), "wb").write(b"\x00\x01binary")
print("GEN-DONE", w)
print("warn line", file=sys.stderr)
'''


def mk(p, text):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return p


@pytest.fixture
def env(tmp_path, monkeypatch):
    store = tmp_path / "store"
    src = tmp_path / "src"
    mk(src / "plan.json", json.dumps({"v": 1}))
    mk(src / "rows" / "a.row", "a")
    mk(src / "rows" / "b.row", "b")
    rt = tmp_path / "rt" / "aaaaaaaaaaaa"
    mk(rt / "tools" / "lib.txt", "lib-v1")
    stage = mk(rt / "tools" / "stage.py", STAGE_PY)
    monkeypatch.setenv("OT_STORE", str(store))
    monkeypatch.setenv("OT_KNOB", "k1")
    monkeypatch.setenv("OT_ACTION_SANDBOX", "off")
    return {"tmp": tmp_path, "store": store, "src": src, "rt": rt, "stage": stage}


def work(env, name):
    w = env["tmp"] / "runs" / name
    mk(w / "rtl" / "kit_rtl.f", f"{w}/rtl/a.sv\n")
    mk(w / "logs" / "ot-run.log", "noise " + name)
    return w


def run(env, w, rt=None, extra=(), sandbox="off", stage_name="gen"):
    rt = rt or env["rt"]
    cmd = [sys.executable, "-I", str(TOOL), "run", "--stage", stage_name, "--work", str(w), "--root", f"RT={rt}",
           "--sandbox", sandbox, *extra, "--", sys.executable, "-I", str(Path(rt) / "tools" / "stage.py"), str(env["src"]), str(rt), str(w)]
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=str(env["tmp"]))
    return p


def event(w, stage="gen"):
    return json.loads((Path(w) / ".ot-action" / f"{stage}.json").read_text())["event"]


@need_strace
def test_store_then_hit_relocates_and_replays(env):
    w1 = work(env, "a1")
    p = run(env, w1)
    assert p.returncode == 0, p.stderr
    assert "OT-ACTION STORED gen" in p.stderr and event(w1) == "stored"
    w2 = work(env, "a2")
    p2 = run(env, w2)
    assert p2.returncode == 0, p2.stderr
    assert "OT-ACTION HIT gen" in p2.stderr and event(w2) == "hit"
    cfg = (w2 / "gen" / "config.mk").read_text()
    assert f"KIT={w2}/gen" in cfg and str(w1) not in cfg           # W relocated, also inside a read W file (PRE=...)
    assert f"PRE={w2}/rtl/a.sv" in cfg
    assert (w2 / "gen" / "blob.bin").read_bytes() == b"\x00\x01binary"
    assert f"GEN-DONE {w2}" in p2.stdout and "warn line" in p2.stderr   # stdout / stderr replayed, relocated
    # byte-identical to a fresh run in that dir
    w3 = work(env, "a3")
    p3 = run(env, w3, extra=["--no-lookup", "--no-store"])
    assert p3.returncode == 0
    assert (w3 / "gen" / "config.mk").read_text().replace(str(w3), "W") == cfg.replace(str(w2), "W")


@need_strace
@pytest.mark.parametrize("mutate,expect", [
    ("plan", "plan.json"),            # a file read through a path built inside the tool (not in argv)
    ("row_added", "rows"),            # a directory the tool globbed
    ("probe", "optional.flag"),       # a path only probed with exists()
    ("tool", "lib.txt"),              # a tool file under the rt root
    ("pre_w", "kit_rtl.f"),           # the W state before the stage
])
def test_mutations_miss(env, mutate, expect):
    w1 = work(env, "m1")
    assert run(env, w1).returncode == 0
    if mutate == "plan":
        mk(env["src"] / "plan.json", json.dumps({"v": 2}))
    elif mutate == "row_added":
        mk(env["src"] / "rows" / "c.row", "c")
    elif mutate == "probe":
        mk(env["src"] / "optional.flag", "1")
    elif mutate == "tool":
        mk(env["rt"] / "tools" / "lib.txt", "lib-v2")
    w2 = work(env, "m2")
    if mutate == "pre_w":
        mk(w2 / "rtl" / "kit_rtl.f", f"{w2}/rtl/b.sv\n")
    p = run(env, w2)
    assert p.returncode == 0, p.stderr
    assert "OT-ACTION MISS gen" in p.stderr and expect in p.stderr, p.stderr
    assert event(w2) == "stored"


@need_strace
def test_env_is_in_the_key(env, monkeypatch):
    w1 = work(env, "e1")
    assert run(env, w1).returncode == 0
    monkeypatch.setenv("OT_KNOB", "k2")
    w2 = work(env, "e2")
    p = run(env, w2)
    assert "no entry for this action key" in p.stderr and "ENV=k2" in (w2 / "gen" / "config.mk").read_text()


@need_strace
def test_rt_move_with_same_tool_content_hits(env):
    w1 = work(env, "r1")
    assert run(env, w1).returncode == 0
    rt2 = env["tmp"] / "rt" / "bbbbbbbbbbbb"
    shutil.copytree(env["rt"], rt2)
    mk(rt2 / "tools" / "unrelated.py", "x = 1\n")                   # a file the stage never reads
    w2 = work(env, "r2")
    p = run(env, w2, rt=rt2)
    assert "OT-ACTION HIT" in p.stderr, p.stderr


@need_strace
def test_impure_write_outside_w_is_not_cached(env, tmp_path):
    w1 = work(env, "i1")
    out = tmp_path / "elsewhere.txt"
    cmd = [sys.executable, "-I", str(TOOL), "run", "--stage", "imp", "--work", str(w1), "--sandbox", "off", "--",
           "bash", "-c", f"echo x > {out}; echo y > {w1}/ok.txt"]
    p = subprocess.run(cmd, capture_output=True, text=True)
    assert p.returncode == 0 and "OT-ACTION IMPURE imp" in p.stderr and "writes outside W" in p.stderr
    assert event(w1, "imp") == "impure"
    p2 = subprocess.run(cmd, capture_output=True, text=True)
    assert "OT-ACTION MISS" in p2.stderr


@need_strace
def test_memo_cache_is_neither_input_nor_impurity(env, tmp_path):
    """a content-keyed memo the first run fills and the second run reads (PRE base cache) keeps the hit"""
    memo = HERE / f".memo-{os.getpid()}"
    memo.mkdir(exist_ok=True)
    e = dict(os.environ, OT_ACTION_MEMO=str(memo))
    cmd = lambda w: [sys.executable, "-I", str(TOOL), "run", "--stage", "memo", "--work", str(w), "--sandbox", "off", "--", "bash", "-c",  # noqa: E731
                     f"if [ -f {memo}/k ]; then cat {memo}/k > {w}/o.txt; else echo v | tee {memo}/k > {w}/o.txt; fi"]
    try:
        w1, w2 = work(env, "m1"), work(env, "m2")
        p1 = subprocess.run(cmd(w1), capture_output=True, text=True, env=e)
        assert p1.returncode == 0 and "OT-ACTION STORED memo" in p1.stderr, p1.stderr
        p2 = subprocess.run(cmd(w2), capture_output=True, text=True, env=e)
        assert "OT-ACTION HIT memo" in p2.stderr and (w2 / "o.txt").read_text() == "v\n"
    finally:
        (memo / "k").unlink(missing_ok=True)
        memo.rmdir()


@need_strace
def test_lookup_only_miss_rc_and_failed_not_cached(env):
    w1 = work(env, "f1")
    cmd = [sys.executable, "-I", str(TOOL), "run", "--stage", "bad", "--work", str(w1), "--sandbox", "off"]
    p = subprocess.run(cmd + ["--lookup-only", "--", "false"], capture_output=True, text=True)
    assert p.returncode == A.MISS_RC
    p = subprocess.run(cmd + ["--", "false"], capture_output=True, text=True)
    assert p.returncode == 1 and event(w1, "bad") == "failed"
    p = subprocess.run(cmd + ["--lookup-only", "--", "false"], capture_output=True, text=True)
    assert p.returncode == A.MISS_RC


@need_strace
def test_deletions_and_listings_are_reproduced(env):
    w1 = work(env, "d1")
    mk(w1 / "gen" / "stale.txt", "old")
    cmd = lambda w: [sys.executable, "-I", str(TOOL), "run", "--stage", "del", "--work", str(w), "--sandbox", "off", "--",  # noqa: E731
                     "bash", "-c", f"rm -rf {w}/gen && mkdir -p {w}/gen/sub && echo n > {w}/gen/sub/new.txt"]
    assert subprocess.run(cmd(w1), capture_output=True, text=True).returncode == 0
    w2 = work(env, "d2")
    mk(w2 / "gen" / "stale.txt", "old")
    p = subprocess.run(cmd(w2), capture_output=True, text=True)
    assert "OT-ACTION HIT del" in p.stderr, p.stderr
    assert not (w2 / "gen" / "stale.txt").exists() and (w2 / "gen" / "sub" / "new.txt").read_text() == "n\n"
    assert (w2 / "logs" / "ot-run.log").exists()                     # excluded paths are never touched


@pytest.mark.skipif(not (shutil.which("strace") and shutil.which("bwrap")), reason="needs strace and bwrap")
def test_sandbox_blocks_outside_writes_then_reruns(env, tmp_path):
    w1 = work(env, "s1")
    if not A.sandbox_works(str(w1), str(tmp_path)):
        pytest.skip("bwrap cannot run on this host")
    import tempfile
    od = Path(tempfile.mkdtemp(prefix=".sbtest-", dir=str(HERE)))        # outside W and outside /tmp: read-only in the sandbox
    out = od / "x.txt"
    request_cleanup = lambda: shutil.rmtree(od, ignore_errors=True)  # noqa: E731
    cmd = [sys.executable, "-I", str(TOOL), "run", "--stage", "sb", "--work", str(w1), "--sandbox", "auto", "--",
           "bash", "-c", f"echo y > {w1}/ok.txt && echo x > {out}"]
    p = subprocess.run(cmd, capture_output=True, text=True)
    try:
        assert "SANDBOX-ESCAPE" in p.stderr and p.returncode == 0 and out.read_text() == "x\n", p.stderr
    finally:
        request_cleanup()
    # a pure action is cached under the sandbox
    cmd2 = [sys.executable, "-I", str(TOOL), "run", "--stage", "sb2", "--work", str(w1), "--sandbox", "on", "--",
            "bash", "-c", f"echo y > {w1}/ok2.txt"]
    p2 = subprocess.run(cmd2, capture_output=True, text=True)
    assert p2.returncode == 0 and "STORED sb2" in p2.stderr and "sandbox on" in p2.stderr, p2.stderr


def test_parse_trace_joins_resumed_and_resolves_dirfd(tmp_path):
    t = tmp_path / "t.txt"
    t.write_text("\n".join([
        '10 openat(AT_FDCWD</work/tree>, "tools/a.py", O_RDONLY|O_CLOEXEC <unfinished ...>',
        '11 newfstatat(AT_FDCWD</x>, "/srv/p/missing.json", 0x7ffd, 0) = -1 ENOENT (No such file or directory)',
        '10 <... openat resumed>) = 3</work/tree/tools/a.py>',
        '10 getdents64(4</srv/p/rows>, 0x55 /* 3 entries */, 32768) = 72',
        '10 openat(AT_FDCWD</w>, "/srv/out/x", O_WRONLY|O_CREAT|O_TRUNC, 0666) = 5</srv/out/x>',
        '12 execve("/usr/bin/ssh", ["ssh", "h"], 0x1 /* 3 vars */) = 0',
        '12 newfstatat(5</srv/p>, "", {st_mode=S_IFDIR|0755, ...}, AT_EMPTY_PATH) = 0',
        '13 readlinkat(AT_FDCWD</>, "/srv/p/cur", "abc", 4095) = 3',
        '13 connect(3<socket:[1]>, {sa_family=AF_INET, sin_port=htons(22)}, 16) = 0',
        '20 chdir("/srv/q") = 0',
        '21 stat("rel.txt", {st_mode=S_IFREG|0644, st_size=1, ...}) = 0',
        '20 clone3({flags=CLONE_VM, exit_signal=SIGCHLD}, 88) = 21',
    ]) + "\n")
    T = A.parse_trace(str(t))
    assert T.reads["/work/tree/tools/a.py"] == "F"
    assert T.reads["/srv/p/missing.json"] == "M"
    assert T.reads["/srv/p/rows"] == "D"
    assert T.reads["/srv/p/cur"] == "L"
    assert "/srv/out/x" in T.writes
    assert any("ssh" in x for x in T.impure) and "network connect" in T.impure
    assert T.reads["/srv/q/rel.txt"] == "S"           # the child's line came before its parent's clone returned
    assert T.unresolved == 0


def test_roots_normalize_longest_first_and_tokens():
    r = A.Roots([("W", "/srv/a/w"), ("T", "/srv/a")], [("RTSHA", "dd297e399df5")])
    assert r.norm("/srv/a/w/x /srv/a/y dd297e399df5") == "@@OTA:W@@/x @@OTA:T@@/y @@OTA:RTSHA@@"
    assert r.denorm(r.norm("/srv/a/w/x")) == "/srv/a/w/x"
    # whole names only: a sibling dir and the head of a longer sha are left alone
    assert r.norm("/srv/a/w2/x") == "@@OTA:T@@/w2/x"
    assert r.norm("dd297e399df541db0560") == "dd297e399df541db0560"
    assert r.norm_b(b"rt/dd297e399df5/tools -I/srv/a/w/inc") == b"rt/@@OTA:RTSHA@@/tools -I@@OTA:W@@/inc"
    assert r.norm_b(b"P=/srv/a/w;") == b"P=@@OTA:W@@;"


def test_cas_stats_and_gc(tmp_path):
    st = str(tmp_path / "st")
    e = {"pk": "a" * 64, "stage": "gen", "reads": {}, "outputs": CAS.OS.put_bytes(st, b"{}"), "deleted": [], "listings": {},
         "stdout": CAS.OS.put_bytes(st, b"{}"), "rc": 0}
    eid = CAS.ac_put(st, e)
    assert CAS.ac_entries(st, "a" * 64)[0]["eid"] == eid
    assert "ac-" + eid in CAS.OS.refs(st)
    CAS.log(st, {"stage": "gen", "event": "hit", "saved_s": 100})
    CAS.log(st, {"stage": "gen", "event": "miss"})
    s = CAS.stats(st)["gen"]
    assert s["hit"] == 1 and s["miss"] == 1 and s["hit_rate"] == 0.5 and s["saved_s"] == 100
    assert CAS.gc_ac(st, ttl_h=1000) == []
    assert CAS.gc_ac(st, ttl_h=0, apply=True, now=__import__("time").time() + 10) == [eid]
    assert CAS.ac_entries(st, "a" * 64) == [] and "ac-" + eid not in CAS.OS.refs(st)


@need_strace
def test_token_renames_attempt_files(env):
    """preflight writes W/preflight.<time>.json: the name is a --token, so a later attempt with another stamp hits"""
    def go(w, stamp):
        return subprocess.run([sys.executable, "-I", str(TOOL), "run", "--stage", "pf", "--work", str(w), "--sandbox", "off",
                               "--token", f"PFO=preflight.{stamp}.json", "--", "bash", "-c", f"echo ok > {w}/preflight.{stamp}.json"],
                              capture_output=True, text=True)
    w1, w2 = work(env, "p1"), work(env, "p2")
    assert "STORED pf" in go(w1, 111).stderr
    p = go(w2, 222)
    assert "HIT pf" in p.stderr, p.stderr
    assert (w2 / "preflight.222.json").read_text() == "ok\n" and not (w2 / "preflight.111.json").exists()


# ---- TOOL-CAS-REVIEW 11-29 blockers: each was a confirmed false hit; each test turns it into a miss (or a kept file) -----------------------------
def sh(env, w, script, stage="sh", extra=(), envx=None):
    cmd = [sys.executable, "-I", str(TOOL), "run", "--stage", stage, "--work", str(w), "--sandbox", "off", *extra, "--", "bash", "-c", script]
    return subprocess.run(cmd, capture_output=True, text=True, cwd=str(env["tmp"]), env=dict(os.environ, **(envx or {})))


def bare(env, name):
    w = env["tmp"] / "runs" / name
    w.mkdir(parents=True)
    return w


@need_strace
def test_b1_stat_only_read_is_keyed_on_content(env):
    f = mk(env["tmp"] / "in" / "flag", "")
    scr = lambda w: f"if [ -s {f} ]; then echo yes > {w}/o; else echo no > {w}/o; fi"  # noqa: E731
    w1 = bare(env, "s1")
    assert "STORED" in sh(env, w1, scr(w1)).stderr
    f.write_text("now non-empty")
    w2 = bare(env, "s2")
    p = sh(env, w2, scr(w2))
    assert "OT-ACTION MISS" in p.stderr and (w2 / "o").read_text() == "yes\n"


@need_strace
def test_b1_python_module_behind_pycache_is_keyed(env):
    lib = env["tmp"] / "pylib"
    mk(lib / "helper.py", "V = 'old'\n")
    code = f"import sys; sys.path.insert(0, {str(lib)!r}); import helper; open(sys.argv[1], 'w').write(helper.V)"
    subprocess.run([sys.executable, "-c", code, str(env["tmp"] / "warm.txt")], check=True)       # writes helper's .pyc
    scr = lambda w: f"{sys.executable} -c {shlex.quote(code)} {w}/o"  # noqa: E731
    w1 = bare(env, "p1")
    assert "STORED" in sh(env, w1, scr(w1)).stderr
    mk(lib / "helper.py", "V = 'newer'\n")            # other size: python's own pyc check is mtime+size
    subprocess.run([sys.executable, "-c", code, str(env["tmp"] / "warm.txt")], check=True)
    w2 = bare(env, "p2")
    p = sh(env, w2, scr(w2))
    assert "OT-ACTION MISS" in p.stderr and (w2 / "o").read_text() == "newer"


@need_strace
@pytest.mark.parametrize("pre_link", [False, True])
def test_b2_read_through_a_w_symlink_is_keyed_on_the_target(env, pre_link):
    plan = mk(env["tmp"] / "plans" / "p.json", "plan-old")
    def mkw(n):
        w = bare(env, n + str(pre_link))
        if pre_link:
            os.symlink(plan, w / "plan.json")
        return w
    scr = lambda w: (f"cat {w}/plan.json > {w}/o" if pre_link else f"ln -sfn {plan} {w}/plan.json && cat {w}/plan.json > {w}/o")  # noqa: E731
    w1 = mkw("l1")
    assert "STORED" in sh(env, w1, scr(w1)).stderr, sh
    plan.write_text("plan-new")
    w2 = mkw("l2")
    p = sh(env, w2, scr(w2))
    assert "OT-ACTION MISS" in p.stderr and (w2 / "o").read_text() == "plan-new"


@need_strace
def test_b3_input_changed_during_the_stage_is_not_stored(env):
    f = mk(env["tmp"] / "in" / "live.txt", "v1")
    w1 = bare(env, "c1")
    p = sh(env, w1, f"cat {f} > {w1}/o; echo v2 > {f}")
    assert "OT-ACTION IMPURE" in p.stderr and "changed during the stage" in p.stderr


@need_strace
def test_b4_hit_keeps_unrelated_files_in_w(env):
    w1 = bare(env, "k1")
    assert "STORED" in sh(env, w1, f"echo a > {w1}/out.txt").stderr
    w2 = bare(env, "k2")
    (w2 / "keepdir").mkdir()
    (w2 / "keepdir" / "x").write_text("x")
    p = sh(env, w2, f"echo a > {w2}/out.txt")
    # keepdir is in W's listing before the stage: a different listing -> miss is acceptable; a hit must never remove it
    assert (w2 / "keepdir" / "x").read_text() == "x" and (w2 / "out.txt").read_text() == "a\n", p.stderr


@need_strace
def test_b5_append_is_keyed_on_the_pre_state(env):
    w1 = bare(env, "ap1")
    assert "STORED" in sh(env, w1, f"echo line >> {w1}/notes.txt").stderr
    w2 = bare(env, "ap2")
    (w2 / "notes.txt").write_text("earlier\n")
    p = sh(env, w2, f"echo line >> {w2}/notes.txt")
    assert "OT-ACTION MISS" in p.stderr and (w2 / "notes.txt").read_text() == "earlier\nline\n"


@need_strace
def test_b6_unkeyed_env_never_reaches_the_stage(env):
    w1 = bare(env, "e1")
    p = sh(env, w1, f"echo \"[$NOT_KEYED_KNOB]\" > {w1}/o", envx={"NOT_KEYED_KNOB": "a"})
    assert (w1 / "o").read_text() == "[]\n" and "STORED" in p.stderr


@need_strace
def test_b7_tool_digest_is_in_the_key(env):
    d = A.description("s", ["x"], "/", {}, A.Roots(), system={})
    assert d["schema"].endswith("v2") and len(d["tool"]) == 16


@need_strace
def test_cache_rc_caches_a_deterministic_not_ready(env):
    w1 = bare(env, "r1")
    p = sh(env, w1, f"echo NOT-READY > {w1}/v; exit 1", extra=["--cache-rc", "0,1"])
    assert p.returncode == 1 and "STORED" in p.stderr
    w2 = bare(env, "r2")
    p = sh(env, w2, f"echo NOT-READY > {w2}/v; exit 1", extra=["--cache-rc", "0,1"])
    assert p.returncode == 1 and "OT-ACTION HIT" in p.stderr and (w2 / "v").read_text() == "NOT-READY\n"


@need_strace
def test_sealed_tree_is_keyed_by_its_manifest_digest(env):
    t = env["tmp"] / "sealed"
    mk(t / "a" / "f.txt", "one")
    mk(t / ".src-manifest.json", "{}")
    mk(t / ".src-manifest.sha256", "m1")
    for d in (t / "a", t):
        d.chmod(0o555)
    try:
        scr = lambda w: f"cat {t}/a/f.txt > {w}/o; test -e {t}/a/none || true"  # noqa: E731
        w1 = bare(env, "z1")
        p = sh(env, w1, scr(w1), extra=["--sealed", str(t)])
        assert "STORED" in p.stderr, p.stderr
        w2 = bare(env, "z2")
        assert "OT-ACTION HIT" in sh(env, w2, scr(w2), extra=["--sealed", str(t)]).stderr
        (t / ".src-manifest.sha256").chmod(0o644)
        (t.chmod(0o755), (t / ".src-manifest.sha256").write_text("m2"), t.chmod(0o555))
        w3 = bare(env, "z3")
        assert "OT-ACTION MISS" in sh(env, w3, scr(w3), extra=["--sealed", str(t)]).stderr     # a new seal = new inputs
        t.chmod(0o755)
        w4 = bare(env, "z4")
        p = sh(env, w4, scr(w4), extra=["--sealed", str(t)])
        assert "not a sealed read-only tree" in p.stderr                                      # writable: traced file by file
    finally:
        for d in (t, t / "a"):
            d.chmod(0o755)


# ---- DECLARED mode (no tracer): the stage sees only declared inputs --------------------------------------------------------------------------
need_bwrap = pytest.mark.skipif(not shutil.which("bwrap") or subprocess.run(["bwrap", "--unshare-user", "--ro-bind", "/", "/", "true"]).returncode != 0,
                                reason="bwrap user namespaces unavailable")


@need_bwrap
def test_declared_hit_miss_and_undeclared_read_fails(env):
    inp = mk(env["tmp"] / "decl" / "in" / "plan.json", "p1")
    other = mk(env["tmp"] / "decl" / "secret.txt", "s")
    scr = lambda w: f"cat {inp} > {w}/o && echo done"  # noqa: E731
    d = ["--declared", "--input", str(inp.parent)]
    w1 = bare(env, "d1")
    p = sh(env, w1, scr(w1), extra=d)
    assert p.returncode == 0 and "STORED" in p.stderr, p.stderr
    w2 = bare(env, "d2")
    p = sh(env, w2, scr(w2), extra=d)
    assert "OT-ACTION HIT" in p.stderr and (w2 / "o").read_text() == "p1" and "done" in p.stdout
    inp.write_text("p2")
    w3 = bare(env, "d3")
    p = sh(env, w3, scr(w3), extra=d)
    assert "OT-ACTION MISS" in p.stderr and (w3 / "o").read_text() == "p2"
    w4 = bare(env, "d4")
    p = sh(env, w4, f"cat {other} > {w4}/o", extra=d)                 # not declared: invisible inside; rerun plain, nothing cached
    assert "DECLARED-FAIL" in p.stderr and "STORED" not in p.stderr and (w4 / "o").read_text() == "s"
    p = sh(env, bare(env, "d4b"), f"cat {other}", extra=d + ["--sandbox", "on"])
    assert p.returncode != 0 and "STORED" not in p.stderr
    w5 = bare(env, "d5")
    (w5 / "pre.txt").write_text("x")                                  # another W state = another action
    assert "OT-ACTION MISS" in sh(env, w5, scr(w5), extra=d).stderr


def test_output_with_literal_token_text_but_no_root_path_is_cached_raw(env):
    lit = "x = '@@OTA:W@@'\n"
    src = mk(env["tmp"] / "lit" / "src.py", lit)
    w1 = bare(env, "l1")
    p = sh(env, w1, f"cp {src} {w1}/copy.py")
    assert "STORED" in p.stderr, p.stderr
    w2 = bare(env, "l2")
    p = sh(env, w2, f"cp {src} {w2}/copy.py")
    assert "OT-ACTION HIT" in p.stderr and (w2 / "copy.py").read_text() == lit
    w3 = bare(env, "l3")                                   # token text AND a root path in one output stays uncacheable
    p = sh(env, w3, f"cp {src} {w3}/c.py; echo {w3} >> {w3}/c.py")
    assert "already contains a root token" in p.stderr


@need_bwrap
def test_declared_verdict_exit_code_is_cached_not_rerun(env):
    inp = mk(env["tmp"] / "dv" / "in" / "row.json", "r")
    d = ["--declared", "--input", str(inp.parent), "--cache-rc", "0,1"]
    w1 = bare(env, "dv1")
    p = sh(env, w1, f"cat {inp} > {w1}/verdict; exit 1", extra=d)
    assert p.returncode == 1 and "DECLARED-FAIL" not in p.stderr and "STORED" in p.stderr, p.stderr
    w2 = bare(env, "dv2")
    p = sh(env, w2, f"cat {inp} > {w2}/verdict; exit 1", extra=d)
    assert p.returncode == 1 and "OT-ACTION HIT" in p.stderr


def test_bytecode_written_in_w_is_not_an_output(env):
    mod = mk(env["tmp"] / "pyc" / "m.py", "X = 1\n")
    scr = lambda w: f"mkdir -p {w}/lib && cp {mod} {w}/lib/m.py && cd {w}/lib && python3 -c 'import m' && echo ok > {w}/o"  # noqa: E731
    w1 = bare(env, "pc1")
    p = sh(env, w1, scr(w1))
    assert "STORED" in p.stderr and (w1 / "lib" / "__pycache__").is_dir(), p.stderr
    w2 = bare(env, "pc2")
    p = sh(env, w2, scr(w2))
    assert "OT-ACTION HIT" in p.stderr and (w2 / "lib" / "m.py").is_file() and not (w2 / "lib" / "__pycache__").exists()


@need_bwrap
def test_declared_set_is_part_of_the_key(env):
    a_ = mk(env["tmp"] / "ds" / "a" / "x.txt", "a")
    b_ = mk(env["tmp"] / "ds" / "b" / "y.txt", "b")
    scr = lambda w: f"cat {a_} > {w}/o; cat {b_} >> {w}/o 2>/dev/null; true"  # noqa: E731  a tolerant reader
    w1 = bare(env, "ds1")
    p = sh(env, w1, scr(w1), extra=["--declared", "--input", str(a_.parent)])
    assert "STORED" in p.stderr and (w1 / "o").read_text() == "a", p.stderr
    w2 = bare(env, "ds2")                                  # b now declared: must not be served the entry that never saw b
    p = sh(env, w2, scr(w2), extra=["--declared", "--input", str(a_.parent), "--input", str(b_.parent)])
    assert "OT-ACTION MISS" in p.stderr and (w2 / "o").read_text() == "ab"


def test_docker_image_read_is_checked_by_image_id(env, monkeypatch):
    OA = A
    ids = {"img:a": "sha256:1"}
    monkeypatch.setattr(OA, "docker_image_id", lambda n: ids.get(n))
    e = {"reads": {"docker-image:img:a": "IMG:sha256:1"}}
    roots = OA.Roots([("W", str(env["tmp"]))], [])
    assert OA.check_entry(e, roots, None, str(env["tmp"])) is None
    ids["img:a"] = "sha256:2"                                  # the tag moved to another image
    assert "docker-image:img:a" in OA.check_entry(e, roots, None, str(env["tmp"]))
    ids.pop("img:a")                                           # no such image here: never a hit
    assert OA.check_entry(e, roots, None, str(env["tmp"]))


def test_declared_input_tree_digest_is_cached_across_attempts(env):
    t = env["tmp"] / "tc" / "tree"
    for i in range(5):
        mk(t / f"f{i}.txt", f"x{i} {env['tmp']}/w-a")          # a path-looking text: raw digest, not root-normalized
    import time
    time.sleep(2.2)                                        # the hash cache never stores a file changed in the last 2 s
    hc = CAS.HashCache(str(env["tmp"] / "tcstore"))
    d1 = A.tree_digest(str(t), A.Roots([("W", str(env["tmp"] / "w-a"))], []), hc)
    hc.n_hash = hc.n_hit = 0
    d2 = A.tree_digest(str(t), A.Roots([("W", str(env["tmp"] / "w-b"))], []), hc)   # another attempt dir
    assert d1 == d2 and hc.n_hit == 5 and hc.n_hash == 0
    hc.close()


def test_optional_hash_cache_batches_after_a_busy_write(tmp_path, monkeypatch):
    import sqlite3
    from types import SimpleNamespace

    hc = CAS.HashCache(str(tmp_path / "store"))
    assert hc.db.execute("pragma busy_timeout").fetchone()[0] == 250
    hc.db.close()
    now = [100.0]
    monkeypatch.setattr(CAS, "time", SimpleNamespace(time=lambda: now[0]))

    class BusyDB:
        def execute(self, sql):
            pass

        def executemany(self, sql, rows):
            now[0] += 30
            raise sqlite3.OperationalError("database is locked")

    hc.db = BusyDB()
    hc.pending[(1, 2, 3, 4, 5, "")] = "sha"
    hc.flush()
    assert hc.pending == {} and hc.t_flush == 130.0


@need_bwrap
def test_declared_w_key_is_name_tree_plus_opened_files(env):
    inp = mk(env["tmp"] / "rw" / "in" / "a.txt", "a")
    d = ["--declared", "--input", str(inp.parent)]
    def prep(w, stamp, data="d1"):
        (w / "sub").mkdir()
        (w / "sub" / "data.txt").write_text(data)
        (w / "sub" / "stamp.json").write_text(stamp)          # a bookkeeping receipt the stage never opens
    scr = lambda w: f"cat {w}/sub/data.txt {inp} > {w}/o"  # noqa: E731
    w1 = bare(env, "rw1")
    prep(w1, "t1")
    p = sh(env, w1, scr(w1), extra=d)
    assert "STORED" in p.stderr, p.stderr
    w2 = bare(env, "rw2")
    prep(w2, "t2")                                             # receipt differs, opened data equal: hit
    p = sh(env, w2, scr(w2), extra=d)
    assert "OT-ACTION HIT" in p.stderr and (w2 / "o").read_text() == "d1a", p.stderr
    w3 = bare(env, "rw3")
    prep(w3, "t1", data="d2")                                  # an opened file differs: miss
    assert "OT-ACTION MISS" in sh(env, w3, scr(w3), extra=d).stderr
    w4 = bare(env, "rw4")
    prep(w4, "t1")
    (w4 / "sub" / "extra").write_text("")                      # a new name in W (an existence check could see it): miss
    assert "OT-ACTION MISS" in sh(env, w4, scr(w4), extra=d).stderr


@need_bwrap
def test_declared_input_keyed_on_opened_files_only(env):
    tools = env["tmp"] / "it" / "tools"
    mk(tools / "used.py", "U = 1\n")
    mk(tools / "other.py", "O = 1\n")
    mk(tools / "sub" / "deep.py", "D = 1\n")
    d = ["--declared", "--input", str(tools)]
    scr = lambda w: f"cat {tools}/used.py > {w}/o"  # noqa: E731
    w1 = bare(env, "it1")
    assert "STORED" in sh(env, w1, scr(w1), extra=d).stderr
    (tools / "sub" / "deep.py").write_text("D = 2\n")              # a tool the stage never opened changed: still a hit
    w2 = bare(env, "it2")
    p = sh(env, w2, scr(w2), extra=d)
    assert "OT-ACTION HIT" in p.stderr, p.stderr
    (tools / "used.py").write_text("U = 2\n")                      # the opened tool changed: miss
    w3 = bare(env, "it3")
    p = sh(env, w3, scr(w3), extra=d)
    assert "OT-ACTION MISS" in p.stderr and (w3 / "o").read_text() == "U = 2\n"
    w4 = bare(env, "it4")                                          # --whole-inputs: any change in the tree splits the key
    sh(env, w4, scr(w4), extra=d + ["--whole-inputs", "--no-lookup"])
    (tools / "other.py").write_text("O = 2\n")
    w5 = bare(env, "it5")
    p = sh(env, w5, f"ls {tools} > /dev/null; " + scr(w5), extra=d)   # listing a dir keys its names, not the other files' bytes
    assert "OT-ACTION" in p.stderr


def test_volatile_receipts_do_not_split_the_key(env):
    w = env["tmp"] / "vol"
    w.mkdir()
    roots = A.Roots([("W", str(w))], [])
    (w / ".kw_inputs.json").write_text(json.dumps({"written": 1.0, "files": {"a.v": "x", ".rt_pin_run.json": "s1"}}))
    d1 = A.file_digest(str(w / ".kw_inputs.json"), roots, None)
    (w / ".kw_inputs.json").write_text(json.dumps({"written": 2.0, "files": {"a.v": "x", ".rt_pin_run.json": "s2"}}))
    assert A.file_digest(str(w / ".kw_inputs.json"), roots, None) == d1
    (w / ".kw_inputs.json").write_text(json.dumps({"written": 2.0, "files": {"a.v": "y"}}))
    assert A.file_digest(str(w / ".kw_inputs.json"), roots, None) != d1
    (w / ".rt_pin_run.json").write_text("{}")
    assert A.file_digest(str(w / ".rt_pin_run.json"), roots, None) == "volatile"


@need_bwrap
def test_copy_of_immutable_file_is_restored_as_a_hardlink(env):
    import time
    rt = env["tmp"] / "hl" / "rt"
    mk(rt / "tools" / "t.py", "T = 1\n")
    os.chmod(rt / "tools" / "t.py", 0o444)
    d = ["--declared", "--immutable", str(rt)]
    scr = lambda w: f"mkdir -p {w}/launch/tools && cp -p {rt}/tools/t.py {w}/launch/tools/t.py && echo ok > {w}/o"  # noqa: E731
    time.sleep(2.2)                                               # hash cache: files older than 2 s only
    w1 = bare(env, "hl1")
    assert "STORED" in sh(env, w1, scr(w1), extra=d).stderr
    w2 = bare(env, "hl2")
    p = sh(env, w2, scr(w2), extra=d)
    assert "OT-ACTION HIT" in p.stderr, p.stderr
    assert os.stat(w2 / "launch" / "tools" / "t.py").st_ino == os.stat(rt / "tools" / "t.py").st_ino


def test_input_receipt_entries_matching_their_files_are_keyed_as_matching(env):
    import hashlib
    roots = []
    digs = []
    for i, body in enumerate(("@W1 path", "@W2 path")):
        w = env["tmp"] / f"rcpt{i}"
        w.mkdir()
        (w / "k.json").write_text(body)
        sha = hashlib.sha256(body.encode()).hexdigest()
        (w / ".kw_inputs.json").write_text(json.dumps({"written": i, "files": {"k.json": sha}}))
        r = A.Roots([("W", str(w))], [])
        digs.append(A.file_digest(str(w / ".kw_inputs.json"), r, None))
    assert digs[0] == digs[1]                                     # each receipt matches the file beside it
    w = env["tmp"] / "rcpt0"
    (w / "k.json").write_text("changed after the receipt")
    assert A.file_digest(str(w / ".kw_inputs.json"), A.Roots([("W", str(w))], []), None) != digs[0]


@need_bwrap
def test_refs_file_names_a_tree_that_is_mounted_and_keyed(env):
    snap = env["tmp"] / "refs" / "snapB"
    mk(snap / ".src-manifest.sha256", "x\n")
    mk(snap / ".src-manifest.json", "{}")
    mk(snap / "physical" / "p.json", "P1")                     # writable: not sealed -> a content-keyed input
    bind = env["tmp"] / "refs" / "bind"
    mk(bind / "prov.json", json.dumps({"provenance": "{'plan': '%s/physical/p.json'}" % snap}))
    d = ["--declared", "--input", str(bind), "--refs", str(bind / "prov.json")]
    scr = lambda w: f"cat {snap}/physical/p.json > {w}/o"  # noqa: E731
    w1 = bare(env, "rf1")
    p = sh(env, w1, scr(w1), extra=d)
    assert "STORED" in p.stderr and (w1 / "o").read_text() == "P1", p.stderr
    w2 = bare(env, "rf2")
    assert "OT-ACTION HIT" in sh(env, w2, scr(w2), extra=d).stderr
    (snap / "physical" / "p.json").write_text("P2")
    w3 = bare(env, "rf3")
    p = sh(env, w3, scr(w3), extra=d)
    assert "OT-ACTION MISS" in p.stderr and (w3 / "o").read_text() == "P2", p.stderr


@need_bwrap
def test_ref_files_mounts_and_keys_a_tolerantly_compared_source(env):
    src = env["tmp"] / "rfs" / "postbind" / "rtl" / "a.sv"          # an unsealed tree named only inside the bind's file list
    mk(src, "S1")
    bind = env["tmp"] / "rfs" / "bind"
    mk(bind / "asbuilt_sources.json", json.dumps({"lib": [str(src), str(src) + ".gone"]}))
    d = ["--declared", "--input", str(bind), "--ref-files", str(bind / "asbuilt_sources.json")]
    scr = lambda w: f"if [ -f {src} ]; then cat {src} > {w}/o; else echo null > {w}/o; fi"  # noqa: E731
    w1 = bare(env, "rfs1")
    p = sh(env, w1, scr(w1), extra=d)
    assert "STORED" in p.stderr and (w1 / "o").read_text() == "S1", p.stderr
    w2 = bare(env, "rfs2")
    assert "OT-ACTION HIT" in sh(env, w2, scr(w2), extra=d).stderr
    src.write_text("S2")
    w3 = bare(env, "rfs3")
    p = sh(env, w3, scr(w3), extra=d)
    assert "OT-ACTION MISS" in p.stderr and (w3 / "o").read_text() == "S2", p.stderr


@need_bwrap
def test_link_to_an_undeclared_tree_reruns_plain(env):
    hid = env["tmp"] / "undecl" / "tree"
    mk(hid / "a.json", "A")
    scr = lambda w: f"ln -s {hid}/* {w}/l; ln -s {hid}/a.json {w}/m; echo ok > {w}/o"  # noqa: E731  (a glob over an unseen tree)
    w1 = bare(env, "ud1")
    p = sh(env, w1, scr(w1), extra=["--declared"])
    assert "DECLARED-FAIL" in p.stderr and "STORED" not in p.stderr, p.stderr
    assert os.readlink(w1 / "l") == str(hid / "a.json")              # the plain rerun saw the tree
    w2 = bare(env, "ud2")
    p = sh(env, w2, f"ln -s {hid}/a.json {w2}/m; echo ok > {w2}/o", extra=["--declared", "--input", str(hid)])
    assert "STORED" in p.stderr, p.stderr


@need_bwrap
def test_missing_path_is_learned_and_declared_next_run(env):
    kit = env["tmp"] / "learn" / "kits" / "k1" / "signoff"
    mk(kit / "signoff.json", "S1")
    scr = lambda w: f"cat {kit}/signoff.json > {w}/o"  # noqa: E731  (a path the stage was handed indirectly)
    w1 = bare(env, "ln1")
    p = sh(env, w1, scr(w1), extra=["--declared"])
    assert "OT-ACTION LEARNED" in p.stderr and (w1 / "o").read_text() == "S1", p.stderr
    w2 = bare(env, "ln2")
    p = sh(env, w2, scr(w2), extra=["--declared"])
    assert "STORED" in p.stderr and "DECLARED-FAIL" not in p.stderr, p.stderr
    w3 = bare(env, "ln3")
    assert "OT-ACTION HIT" in sh(env, w3, scr(w3), extra=["--declared"]).stderr
    (kit / "signoff.json").write_text("S2")
    w4 = bare(env, "ln4")
    p = sh(env, w4, scr(w4), extra=["--declared"])
    assert "OT-ACTION MISS" in p.stderr and (w4 / "o").read_text() == "S2"


@need_bwrap
def test_host_without_the_inputs_fetches_them_from_the_entry(env):
    tools = env["tmp"] / "fi" / "tools"
    mk(tools / "a.py", "A = 1\n")
    mk(tools / "sub" / "b.py", "B = 1\n")
    d = ["--declared", "--input", str(tools)]
    scr = lambda w: f"ls {tools} > /dev/null; cat {tools}/a.py {tools}/sub/b.py > {w}/o"  # noqa: E731
    w1 = bare(env, "fi1")
    assert "STORED" in sh(env, w1, scr(w1), extra=d).stderr
    os.rename(tools, env["tmp"] / "fi" / "gone")                  # this host no longer has the tree
    w2 = bare(env, "fi2")
    p = sh(env, w2, scr(w2), extra=d + ["--lookup-only"])
    assert "OT-ACTION HIT" not in p.stderr
    w3 = bare(env, "fi3")
    p = sh(env, w3, scr(w3), extra=d + ["--fetch-inputs", "--lookup-only"])
    assert "OT-ACTION HIT" in p.stderr and (w3 / "o").read_text() == "A = 1\nB = 1\n", p.stderr


def test_fetch_many_sends_the_member_list_on_stdin(tmp_path):
    import subprocess as sp_
    src, dst = tmp_path / "src_store", tmp_path / "dst_store"
    shas = [A.OS.put_bytes(str(src), (b"x%d" % i) * 3) for i in range(3000)]

    def runner(argv, input=None, **kw):                       # the remote side, run here
        assert "-n" not in argv[:-1] and len(argv[-1]) < 4096
        return sp_.run(["bash", "-c", argv[-1]], input=input, stdout=sp_.PIPE, stderr=sp_.PIPE)
    assert A.CAS.fetch_many(str(dst), shas, "peer", remote_store=str(src), runner=runner) == 3000
    assert all(A.OS.have(str(dst), s) for s in shas)


@need_bwrap
def test_learning_by_reference_declares_every_sibling_root_in_one_run(env):
    """TOOL-CAS: QC sle_ctl gen copies files from 14 landing kits that macros/landing/*/provenance.json name; learning one missing
    path per run took 2 runs per kit.  The same-named W files are read for their roots, so run 2 stores and run 3 hits."""
    base = env["tmp"] / "lref" / "rk2"
    kits = [base / f"k{i}" / "kits" / f"k{i}_synth0" for i in range(4)]
    for k in kits:
        mk(k / "signoff" / "signoff.json", "S" + k.name)
        mk(k / "face_guard.json", "F" + k.name)

    def prep(w):
        for i, k in enumerate(kits):
            mk(w / "gen" / "landing" / f"l{i}" / "provenance.json", json.dumps({"kit": str(k)}))
    scr = lambda w: "; ".join(f"cat {k}/signoff/signoff.json {k}/face_guard.json >> {w}/o" for k in kits)  # noqa: E731
    w1 = bare(env, "lr1"); prep(w1)
    p = sh(env, w1, scr(w1), extra=["--declared"])
    assert "OT-ACTION LEARNED" in p.stderr, p.stderr
    lf = sorted(str(x) for x in Path(env["tmp"]).rglob("learned/*.json"))
    assert len(lf) == 1 and sorted(json.loads(open(lf[0]).read())) == sorted(str(k) for k in kits), lf
    w2 = bare(env, "lr2"); prep(w2)
    p = sh(env, w2, scr(w2), extra=["--declared"])
    assert "STORED" in p.stderr and "DECLARED-FAIL" not in p.stderr, p.stderr
    w3 = bare(env, "lr3"); prep(w3)
    assert "OT-ACTION HIT" in sh(env, w3, scr(w3), extra=["--declared"]).stderr


def test_learn_by_reference_follows_one_hop_into_a_named_view_dir(tmp_path):
    """the QC case: W/rtl/kit_rtl.json names views_n4/<kit>/ (visible, sealed); its provenance.json names the kit root"""
    views = tmp_path / "snap" / "views_n4"
    kits = []
    for i in range(3):
        name = f"sle_cland_k{i}"
        k = tmp_path / "rk2" / name / "kits" / f"{name}_synth0"
        (k / "signoff").mkdir(parents=True)
        kits.append(str(k))
        (views / name).mkdir(parents=True)
        (views / name / "provenance.json").write_text(json.dumps({"src": str(k), "export": {"signoff": str(k / "signoff" / "s.json")}}))
    W = tmp_path / "W"
    (W / "rtl").mkdir(parents=True)
    (W / "rtl" / "kit_rtl.json").write_text(json.dumps({"views": [str(views / "sle_cland_k0")]}))
    got = A.learn_by_reference([kits[0] + "/face_guard.json"], (str(W), str(tmp_path / "snap")), str(W))
    got = [d for d in got if not any(d != e and A.under(d, e) for e in got)]
    assert sorted(got) == sorted(kits), got


def test_learn_by_reference_ignores_unrelated_paths(tmp_path):
    k = tmp_path / "a" / "b" / "kits" / "k0"
    (k / "sub").mkdir(parents=True)
    W = tmp_path / "W"
    (W / "x").mkdir(parents=True)
    (W / "x" / "provenance.json").write_text(json.dumps({"kit": str(k)}))
    (W / "y.json").write_text(json.dumps({"tool": str(tmp_path / "zz")}))
    (tmp_path / "zz").mkdir()
    got = A.learn_by_reference([str(k / "sub" / "f.json")], (str(W),), str(W))
    assert got == [str(k)], got
