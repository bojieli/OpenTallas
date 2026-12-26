"""BIND-DOOM-1122 (FABLE-FLOW-0350 B1): live binds are re-checked with rt/current plan_gate_pre; a TAPNAME / EMITNAME FAIL posts once."""
import json
import pytest
import subprocess
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import bind_doom as B  # noqa: E402

TAP = ("FAIL TAPNAME coll_core__cl1234abcd: density base gives 114 taps, so added_taps must be clk_t114..clk_t114; "
       "clk_t115 should be clk_t114")


def bind(pid=11, findings=None, sha="a" * 64, cwd="/srv/opentallas-scratch2/claude/fable-fix-qc-coll-r2/pk8/launch"):
    return {"pid": pid, "start": 5, "key": f"{pid}@5", "age_s": 7200, "sub": "bind", "cwd": cwd, "plan": cwd + "/p.json",
            "plan_sha": sha, "asbuilt": None, "out": None, "findings": findings}


def test_doomed_rules_only_tapname_emitname_not_unchecked():
    assert B.doomed({"findings": [TAP, "FAIL EMITNAME x", "FAIL TAPNAME-UNCHECKED y: base", "FAIL GEOM z"]}) == [TAP, "FAIL EMITNAME x"]
    assert B.doomed({"findings": ["FAIL RESETPUB sle_sc: stale", "FAIL RESETPUB-UNCHECKED t: x"]}) == ["FAIL RESETPUB sle_sc: stale"]


def test_post_once_per_plan_sha_to_owning_lane_and_doomed_tsv():
    st = {}
    B.merge(st, "epyc10", {"rt": "/x/rt/6d2e", "binds": [bind(findings=[TAP])]}, now=100.0)
    posted = {}
    out = B.posts(st, posted, lanes=["FABLE-FIX-QC-COLL-R2", "QC-PLAN-R13"])
    assert len(out) == 1 and out[0][1] == "FABLE-FIX-QC-COLL-R2"
    assert out[0][2].startswith("BIND-DOOMED epyc10:11 TAPNAME (bind 2.0 h in") and "clk_t115 should be clk_t114" in out[0][2]
    assert B.posts(st, posted) == []                                            # same plan: posted once
    tsv = B.doomed_rows(st)
    assert tsv.splitlines()[1].startswith("a" * 64 + "\t") and "\tTAPNAME\tepyc10:11\t" in tsv
    B.merge(st, "epyc10", {"rt": "/x/rt/6d2e", "binds": [bind(findings=[TAP], sha="b" * 64)]}, now=200.0)
    assert len(B.posts(st, posted)) == 1                                        # a new plan sha in the same unit posts again


def test_skipped_check_keeps_last_result_and_gone_binds_drop():
    st = {}
    B.merge(st, "epyc9", {"rt": "/r/1", "binds": [bind(findings=[TAP]), bind(pid=12, findings=[])]}, now=100.0)
    assert "11@5|" + "a" * 64 + "|/r/1" in B.skip_set(st, "epyc9", 200.0)        # current: the host skips the re-check
    assert B.skip_set(st, "epyc9", 100.0 + B.RECHECK_S + 1) == set()            # hourly re-check
    B.merge(st, "epyc9", {"rt": "/r/1", "binds": [bind(findings=None)]}, now=300.0)
    assert B.doomed(st["binds"]["epyc9|11@5"]) == [TAP] and "epyc9|12@5" not in st["binds"]
    B.merge(st, "epyc9", {"error": "ssh: timeout"}, now=400.0)                  # an unreadable host keeps what it knew
    assert "epyc9|11@5" in st["binds"] and st["errors"]["epyc9"]


def test_due_on_interval_or_new_rt():
    assert B.due({}, 1000.0)
    assert not B.due({"swept_t": 1000.0, "rt_seen": "/rt/a"}, 1100.0, "/rt/a")
    assert B.due({"swept_t": 1000.0, "rt_seen": "/rt/a"}, 1100.0, "/rt/b")       # a pre-check landed: sweep now
    assert B.due({"swept_t": 1000.0}, 1000.0 + B.SWEEP_S)


def test_remote_finds_a_live_bind_and_runs_the_checker(tmp_path):
    """the host-side script: a process running tools/die_plan/bind.py bind <plan> is found with its cwd, and the rt checker is run on it"""
    tree = tmp_path / "srv" / "tree"
    (tree / "tools" / "die_plan").mkdir(parents=True)
    (tree / "p.json").write_text("{}")
    fake = tree / "tools" / "die_plan" / "bind.py"
    fake.write_text("import time\ntime.sleep(60)\n")
    rt = tmp_path / "rt"
    (rt / "tools" / "die_plan").mkdir(parents=True)
    (rt / "tools" / "die_plan" / "plan_gate_pre.py").write_text(
        "import sys\nprint('FAIL TAPNAME t: density base gives 3 taps; clk_t4 should be clk_t3')\nprint('PLAN-GATE-PRE FAIL tree=x')\nsys.exit(1)\n")
    (rt / "tools" / "die_plan" / "plan_gate_pre.py").write_text(
        "import sys, os\nopen(os.path.join(%r, 'calls'), 'a').write(sys.argv[sys.argv.index('--tree') + 1] + chr(10))\n" % str(tmp_path)
        + "print('FAIL TAPNAME t: density base gives 3 taps; clk_t4 should be clk_t3')\nprint('PLAN-GATE-PRE FAIL tree=x')\nsys.exit(1)\n")
    pr = subprocess.Popen([sys.executable, "-I", str(fake), "bind", "p.json", "--out", "o"], cwd=str(tree))
    pr2 = subprocess.Popen([sys.executable, "-I", str(fake), "elab", "p.json", "--out", "o2"], cwd=str(tree))   # same plan + tree: one check
    try:
        arg = json.dumps({"rt": str(rt), "classes": list(B.ONLY), "all_classes": list(B.ALL_CLASSES), "skip": [], "timeout": 60, "par": 4})
        r = subprocess.run([sys.executable, "-I", "-c", B.REMOTE, arg], capture_output=True, text=True, timeout=120)
        got = json.loads(r.stdout.strip().splitlines()[-1])
    finally:
        for x in (pr, pr2):
            x.kill()
            x.wait()
    assert (tmp_path / "calls").read_text().splitlines().count(str(tree)) == 1   # deduped by (plan sha, tree, asbuilt); other live binds add lines
    assert B.doomed([b for b in got["binds"] if b["pid"] == pr2.pid][0])
    mine = [b for b in got["binds"] if b["pid"] == pr.pid]
    assert got["has_pgp"] and len(mine) == 1
    b = mine[0]
    assert b["cwd"] == str(tree) and b["plan"] == str(tree / "p.json") and b["out"] == str(tree / "o") and b["rc"] == 1
    assert B.doomed(b) == ["FAIL TAPNAME t: density base gives 3 taps; clk_t4 should be clk_t3"]


class _AP:
    DRY = True
    HUB_NAME = "intel2"

    def __init__(self, d):
        self.AP_DIR, self.lines, self.posts = str(d), [], []

    def log(self, m):
        self.lines.append(m)

    def read_coord(self, rel):
        return "FABLE-FIX-QC-COLL-R2\tabc\n"

    def coord_append(self, rel, line):
        self.posts.append(line)


def test_step_posts_from_last_sweep_and_never_raises(tmp_path):
    st = {"swept_t": 1e12, "rt_seen": "x", "binds": {}}
    B.merge(st, "epyc10", {"rt": "/r/1", "binds": [bind(findings=[TAP])]}, now=1.0)
    (tmp_path / B.STATE).write_text(json.dumps(st))
    ap = _AP(tmp_path)
    B.step(ap)
    assert len(ap.posts) == 1 and "NEEDS-ACTION [AUTOPILOT -> FABLE-FIX-QC-COLL-R2, COORD] BIND-DOOMED epyc10:11 TAPNAME" in ap.posts[0]
    assert (tmp_path / B.DOOMED_TSV).read_text().count("\tTAPNAME\t") == 1
    B.step(ap)
    assert len(ap.posts) == 1                                                   # posted once
    (tmp_path / B.STATE).write_text("{not json")
    B.step(ap)                                                                  # unreadable state: no raise


def test_no_sweep_from_tests_or_a_non_hub_dir(tmp_path):
    """BIND-DOOM-STORM-1122: the merge queue's autopilot tests started 64 real fleet sweeps"""
    assert B.may_launch(tmp_path, env={}) == (False, "under pytest")              # pytest is loaded in this process
    import sys as _s
    saved = _s.modules.pop("pytest")
    try:
        assert not B.may_launch(tmp_path, env={})[0] and "not the hub autopilot dir" in B.may_launch(tmp_path, env={})[1]
        assert B.may_launch(tmp_path, env={"BIND_DOOM_AP_DIR": str(tmp_path)}) == (True, "")
        assert B.may_launch(tmp_path, env={"BIND_DOOM_AP_DIR": str(tmp_path), "BIND_DOOM": "off"})[0] is False
    finally:
        _s.modules["pytest"] = saved
    ap = _AP(tmp_path)
    ap.DRY = False
    B.step(ap)                                                                   # not DRY, but under pytest: no Popen
    assert not (tmp_path / B.RUNFILE).exists() and not any("sweep started" in m for m in ap.lines)
    assert B.main(["sweep", str(tmp_path), "epyc10", "intel2"]) == 0            # a stray sweep exits at once
    a = B.single_flight(str(tmp_path / "l"))
    assert a is not None and B.single_flight(str(tmp_path / "l")) is None
    a.close()


@pytest.mark.parametrize("shared", [True, False])
def test_one_bounded_check_per_repo_and_plan_path(tmp_path, shared):
    import os
    repo = tmp_path / "repo"
    repo.mkdir()
    rt = tmp_path / "rt"
    dp = rt / "tools" / "die_plan"
    dp.mkdir(parents=True)
    fake = dp / "bind.py"
    fake.write_text("import time; time.sleep(60)")
    (dp / "plan_gate_pre.py").write_text(
        "import os, sys\n"
        f"with open({str(tmp_path / 'checks')!r}, 'a') as f:\n"
        "    print(sys.argv[sys.argv.index('--tree') + 1], os.getenv('OT_RESET_POOL_J'), sys.argv[sys.argv.index('--plan') + 1], file=f)\n"
        "print('PLAN-GATE-PRE PASS')\n")
    workers = []
    try:
        for wd in (repo, tmp_path):
            (wd / "p.json").write_text("{}")
            plan = str(repo / "p.json") if shared else "p.json"
            workers.append(subprocess.Popen([sys.executable, "-I", str(fake), "bind", plan, "--out", "o"],
                                            cwd=wd, env=dict(os.environ, OT_REPO_ROOT=str(repo))))
        arg = json.dumps(dict(rt=str(rt), classes=B.ONLY, all_classes=B.ALL_CLASSES, skip=[], timeout=30, par=4))
        data = json.loads(subprocess.check_output([sys.executable, "-I", "-c", B.REMOTE, arg],
                                                env=dict(os.environ, OT_RESET_POOL_J="64"), timeout=60))
        ours = [b for b in data["binds"] if b["pid"] in {w.pid for w in workers}]
        expected = [str(repo / "p.json")] if shared else [str(wd / "p.json") for wd in (repo, tmp_path)]
        assert len(ours) == 2 and {b["plan"] for b in ours} == set(expected)
        assert all(b["rc"] == 0 for b in ours)
        checks = (tmp_path / "checks").read_text().splitlines()
        assert sorted(s for s in checks if s.startswith(str(tmp_path))) == sorted(f"{repo} 2 {p}" for p in expected)
    finally:
        for w in workers:
            w.kill()
            w.wait()


def _host(tmp_path, n=1, body="time.sleep(60)", checker_first=""):
    """n binds in their own trees + a checker that logs the tree it was called for"""
    trees = []
    for i in range(n):
        t = tmp_path / f"tree{i}"; (t / "tools/die_plan").mkdir(parents=True); trees.append(t)
        (t / "p.json").write_text("{}"); (t / "tools/die_plan/bind.py").write_text("import time\n" + body + "\n")
    rt = tmp_path / "rt/tools/die_plan"; rt.mkdir(parents=True)
    (rt / "plan_gate_pre.py").write_text("import sys, os, time\nopen(%r, 'a').write(sys.argv[sys.argv.index('--tree') + 1] + chr(10))\n" % str(tmp_path / "calls")
                                         + checker_first + "\nprint('FAIL TAPNAME t: x')\nprint('PLAN-GATE-PRE FAIL tree=x')\nsys.exit(1)\n")
    ps = [subprocess.Popen([sys.executable, "-I", str(t / "tools/die_plan/bind.py"), "bind", "p.json", "--out", "o"], cwd=str(t)) for t in trees]
    return trees, ps


def _probe(tmp_path, ps, **kw):
    arg = json.dumps({"rt": str(tmp_path / "rt"), "classes": list(B.ONLY), "all_classes": list(B.ALL_CLASSES), "skip": [], "timeout": 60, "par": 1, **kw})
    try:
        r = subprocess.run([sys.executable, "-I", "-c", B.REMOTE, arg], capture_output=True, text=True, timeout=60)
        assert r.returncode == 0, r.stderr
        return {b["pid"]: b for b in json.loads(r.stdout)["binds"]}
    finally:
        for p in ps:
            p.kill(); p.wait()


def test_a_folder_on_the_skip_list_is_not_checked(tmp_path):
    trees, ps = _host(tmp_path, 3)
    (tmp_path / "link").symlink_to(trees[2])
    out = _probe(tmp_path, ps, skip_paths=[str(trees[0]), str(tmp_path / "tree"), str(tmp_path / "link")])   # "tree" is no folder of tree1
    assert sorted((tmp_path / "calls").read_text().split()) == [str(trees[1]), str(trees[2])]          # a link is not followed from the list side
    assert out[ps[0].pid]["left_out"] == str(trees[0]) and out[ps[0].pid]["findings"] is None
    assert out[ps[1].pid]["left_out"] is None and out[ps[1].pid]["findings"] == ["FAIL TAPNAME t: x"]


def test_no_check_for_a_bind_that_has_ended(tmp_path):
    """one check at a time: while the first runs, it ends the other bind"""
    trees, ps = _host(tmp_path, 2, checker_first="t = open(sys.argv[sys.argv.index('--tree') + 1] + '/other').read()\nos.kill(int(t), 9)\ntime.sleep(1)")
    for i in (0, 1):
        (trees[i] / "other").write_text(str(ps[1 - i].pid))
    out = _probe(tmp_path, ps)
    assert len((tmp_path / "calls").read_text().split()) == 1
    assert sorted((b.get("error") or "") for b in out.values()) == ["", "the bind ended before its check"]


def test_skip_file_and_the_name_in_the_log(tmp_path):
    good = "/srv/opentallas-scratch2/claude/DIE-S81/o"
    (tmp_path / B.SKIPFILE).write_text(f"# comment\n{good}/\treason\n/srv/opentallas-scratch2/claude\tall lanes\n/srv/opentallas-scratch2/claude/DIE-S81\ta whole lane\n/\nrel/x\n{good}/*\tno pattern\n")
    assert B.skip_paths(tmp_path) == ([good], ["/srv/opentallas-scratch2/claude", "/srv/opentallas-scratch2/claude/DIE-S81", "/", "rel/x", good + "/*"])
    assert B.skip_paths(tmp_path / "none") == ([], [])
    seen = {}
    def probe(h, hub, skip, rt, **kw):
        seen[h] = kw
        return {"rt": "/r/1", "binds": [{**bind(findings=None, cwd=good + "/t"), "left_out": good}, bind(pid=12, findings=[TAP])]}
    st = B.sweep(tmp_path, ["epyc8"], "hub", probe=probe, now=100.0)
    assert seen["epyc8"] == {"skip_paths": [good]} and not st["binds"]["epyc8|11@5"].get("checked_t")
    said = []
    class AP:
        AP_DIR, DRY, HUB_NAME = tmp_path, True, "hub"
        log = staticmethod(said.append); read_coord = staticmethod(lambda p: ""); coord_append = staticmethod(lambda *a: None)
    B.step(AP)
    assert any("left out by bind_doom_skip.tsv: epyc8:11 (" + good + ")" in x and "NOT used: /srv/opentallas-scratch2/claude;" in x for x in said), said


def test_leaving_the_list_checks_the_bind_at_once():
    st = {}
    B.merge(st, "epyc9", {"rt": "/r/1", "binds": [bind(findings=[TAP])]}, now=100.0)
    B.merge(st, "epyc9", {"rt": "/r/1", "binds": [{**bind(findings=None), "left_out": "/srv/a/claude/b/c"}]}, now=200.0)
    assert B.doomed(st["binds"]["epyc9|11@5"]) == [] and B.skip_set(st, "epyc9", 201.0) == set()
