#!/usr/bin/env python3
"""tests for ot-autoclean.py (AUTOCLEAN-7): each delete class, each skip reason, aliases, controls, the ALERT stop,
the kit-wave reduction, the wt-reaper call and the localhost archive driver (local ssh shim)."""
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "ot-autoclean.py")
spec = importlib.util.spec_from_file_location("ot_autoclean_auto", SCRIPT)
ac = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ac)

# FLEET-2 11-12: the cleaner protects every path inside a git worktree (git_locked: a .git FILE in an ancestor with an unreadable or
# locked gitdir) and every checkout it finds, so a TMPDIR under claude/wt/<worktree>/ made class-d tests fail.  Tests make their own
# temp roots outside any worktree, whatever TMPDIR says.
HERMETIC_TMP = next((d for d in ("/tmp", "/var/tmp") if os.path.isdir(d) and os.access(d, os.W_OK)), None)
OLD = time.time() - 10 * 3600


def touch(p, n=4096, mtime=OLD):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as f:
        f.write(b"x" * n)
    os.utime(p, (mtime, mtime))
    return p


def age_tree(d, mtime=OLD):
    for dp, dns, fns in os.walk(d):
        for n in fns + dns:
            os.utime(os.path.join(dp, n), (mtime, mtime), follow_symlinks=False)
    os.utime(d, (mtime, mtime))


class Base(unittest.TestCase):
    def setUp(self):
        self.t = os.path.realpath(tempfile.mkdtemp(prefix="acx", dir=HERMETIC_TMP))
        os.environ["OT_AUTOCLEAN_OFF_FILES"] = os.path.join(self.t, "OFF")
        ac.OFF_FILES = (os.path.join(self.t, "OFF"),)
        self.root = os.path.join(self.t, "srv/scr/claude")
        os.makedirs(self.root)
        self.snap = os.path.join(self.t, "snap")
        self.state = os.path.join(self.t, "state")
        # the live tool REQUIRES rows from all three protected lists (lanes/PROTECTED-DBS.txt, PROTECTED-DBS.txt, lanes/prune/ARCHIVE-PROTECTED.tsv)
        self.prot = [(f"/srv/none/claude/l{i}/k", ("lanes/PROTECTED-DBS.txt", "PROTECTED-DBS.txt", "lanes/prune/ARCHIVE-PROTECTED.tsv")[i % 3])
                     for i in range(5)]
        self.qpaths, self.qwords = [], []
        self.kw = None
        # DESIGN_EXPORT_1112 gate (default on): these tests run with the gate file present and no current design named
        # (no holds); test_ot_autoclean_dx.py tests the gate itself
        self.dx = {"names": [], "ledger": []}
        d = os.path.join(self.t, "docker")
        os.makedirs(d)
        open(os.path.join(d, "ids"), "w").close()
        open(os.path.join(d, "mounts"), "w").close()
        with open(os.path.join(d, "fake"), "w") as f:
            f.write(f'#!/bin/sh\ncase "$1" in ps) cat {d}/ids;; inspect) cat {d}/mounts;; *) exit 1;; esac\n')
        self.docker = f"sh {d}/fake"
        self.ddir = d
        self.aliases = os.path.join(self.t, "findmnt.txt")
        # /srv/scr is the canonical bind target of <t>/home/scratch-root (like epyc5/6 scratch3)
        with open(self.aliases, "w") as f:
            f.write(f"/ /dev/sdz\n{self.t}/srv/scr /dev/sdz[{self.t}/home/scratch-root]\n")
        self.procs = []

    def tearDown(self):
        for p in self.procs:
            p.kill()
            p.wait()
        shutil.rmtree(self.t, ignore_errors=True)

    def write_snap(self, age=0):
        os.makedirs(self.snap, exist_ok=True)
        with open(os.path.join(self.snap, "meta.json"), "w") as f:
            json.dump({"created": time.time() - age}, f)
        with open(os.path.join(self.snap, "protected.tsv"), "w") as f:
            f.write("".join(f"{p}\t{w}\n" for p, w in self.prot))
        with open(os.path.join(self.snap, "queue.json"), "w") as f:
            json.dump({"paths": self.qpaths, "words": self.qwords}, f)
        gp = os.path.join(self.snap, "design_export.json")
        if self.dx is not None:
            with open(gp, "w") as f:
                json.dump(self.dx, f)
        elif os.path.exists(gp):
            os.unlink(gp)
        kp = os.path.join(self.snap, "kitwave.json")
        if self.kw is not None:
            with open(kp, "w") as f:
                json.dump(self.kw, f)
        elif os.path.exists(kp):
            os.unlink(kp)

    def run_job(self, *extra, apply=True, snap_age=0, wt=""):
        self.write_snap(snap_age)
        argv = ["run", "--host", "hx", "--state", self.state, "--snapshot", self.snap, "--min-protected", "1",
                "--roots", self.root, "--docker", self.docker, "--aliases", self.aliases, "--wt-reaper", wt]
        argv += (["--apply"] if apply else []) + list(extra)
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = ac.main(argv)
        self.out = buf.getvalue()
        self.manifest = []
        for ln in self.out.splitlines():
            if ln.startswith("MANIFEST "):
                with open(ln.split(" ", 1)[1]) as fh:
                    rows = fh.read().splitlines()[1:]
                self.manifest = [r.split("\t") for r in rows]
        return rc

    def row(self, path):
        for r in self.manifest:
            if r[5] == path:
                return r
        return None

    def kit_b(self, rel, extra=()):
        k = os.path.join(self.root, rel)
        b = os.path.join(k, "run/results/asap7/d/base")
        for n in ("6_final.odb", "6_final.spef", "5_route.odb", "5_3_fillcell.odb", "6_1_fill.odb", "5_2_route.odb",
                  "2_floorplan.odb") + tuple(extra):
            touch(os.path.join(b, n))
        touch(os.path.join(k, "run/logs/asap7/d/base/6_report.log"))
        return k, b

    def kit_c(self, rel, cts=True):
        k = os.path.join(self.root, rel)
        b = os.path.join(k, "run/results/asap7/d/base")
        names = list(ac.TRIM_C) + ["2_floorplan.odb", "3_place.odb", "4_1_cts.odb"] + (["4_cts.odb"] if cts else [])
        for n in names:
            touch(os.path.join(b, n))
        return k, b

    def spawn(self, args, cwd=None, env=None):
        p = subprocess.Popen(args, cwd=cwd, env=env)
        self.procs.append(p)
        time.sleep(0.4)
        return p


class TestClasses(Base):
    def test_b_trim_apply_and_dry(self):
        k, b = self.kit_b("lane1/kitA")
        self.assertEqual(self.run_job(apply=False), 0)
        self.assertIn("controls: positive PASS negative PASS", self.out)
        self.assertEqual(self.row(b)[3], "WOULD")
        self.assertTrue(os.path.exists(os.path.join(b, "5_route.odb")))
        self.assertIn("PROTECTED/COUNTED HITS AT RECHECK: 0", self.out)
        self.assertIn("TOTAL class b WOULD: 1 rows", self.out)
        self.assertEqual(self.run_job(), 0)
        self.assertEqual(self.row(b)[3], "DELETED")
        left = sorted(os.listdir(b))
        self.assertEqual(left, ["2_floorplan.odb", "5_2_route.odb", "6_final.odb", "6_final.spef"])

    def test_b_needs_both_finals_and_age(self):
        _, b1 = self.kit_b("lane1/nospef")
        os.unlink(os.path.join(b1, "6_final.spef"))
        _, b2 = self.kit_b("lane1/smallspef")
        touch(os.path.join(b2, "6_final.spef"), n=100)
        _, b3 = self.kit_b("lane1/young")
        touch(os.path.join(b3, "6_final.odb"), mtime=time.time())
        self.run_job()
        for b in (b1, b2):
            self.assertTrue(os.path.exists(os.path.join(b, "5_route.odb")))
            self.assertIsNone(self.row(b))
        self.assertTrue(self.row(b3)[4].startswith("lt6h"))
        self.assertTrue(os.path.exists(os.path.join(b3, "5_route.odb")))

    def test_c_intermediates(self):
        _, b = self.kit_c("lane2/kitC")
        _, b2 = self.kit_c("lane2/kitNoCts", cts=False)
        self.run_job()
        self.assertEqual(sorted(os.listdir(b)), ["2_floorplan.odb", "3_place.odb", "4_cts.odb"])
        self.assertEqual(sorted(os.listdir(b2)), ["2_floorplan.odb", "3_place.odb", "4_1_cts.odb"])

    def test_c_needs_3_place(self):
        _, b = self.kit_c("lane2/small")
        touch(os.path.join(b, "3_place.odb"), n=10)
        self.run_job()
        self.assertTrue(os.path.exists(os.path.join(b, "3_3_place_gp.odb")))

    def attempt(self, item, n, event="ev1"):
        d = os.path.join(self.root, f"kw-x/kit-wave/hbm/{event}/items/{item}/attempt_{n}")
        touch(os.path.join(d, f"gen/{item}_abc/run/results/asap7/d/base/3_place.odb"))
        touch(os.path.join(d, "geom/auto_geom.json"))
        age_tree(d)
        return d

    def test_a_attempts(self):
        fin = self.attempt("item_fin", 1)
        sup = self.attempt("item_sup", 1)
        act = self.attempt("item_act", 1)
        sig = self.attempt("item_sig", 2)
        unk = self.attempt("item_unk", 1)
        kept = self.attempt("item_res", 1)
        young = self.attempt("item_yng", 1)
        touch(os.path.join(young, "new.log"), mtime=time.time())
        gitd = self.attempt("item_git", 1)
        touch(os.path.join(gitd, "src/.git"), n=10)
        signedrec = self.attempt("item_rec", 1)
        with open(os.path.join(signedrec, "signoff.json"), "w") as f:
            json.dump({"verdict": "SIGNED"}, f)
        age_tree(signedrec)
        h = "hx:"
        self.kw = {"attempts": {h + fin: {"active": False, "signed": False, "terminal": ["FAIL/None"]},
                                h + act: {"active": True, "signed": False, "terminal": []},
                                h + sig: {"active": False, "signed": True, "terminal": []},
                                h + young: {"active": False, "signed": False, "terminal": ["FAIL/None"]},
                                h + gitd: {"active": False, "signed": False, "terminal": ["FAIL/None"]},
                                h + signedrec: {"active": False, "signed": False, "terminal": ["FAIL/None"]},
                                h + kept: {"active": False, "signed": False, "terminal": ["CANCELLED/None"]}},
                   "latest": {h + os.path.dirname(sup): 3},
                   "keep": [h + os.path.join(kept, "gen/item_res_abc/run_kit.sh")]}
        self.run_job()
        self.assertFalse(os.path.exists(fin))
        self.assertFalse(os.path.exists(sup))
        self.assertEqual(self.row(sup)[3], "DELETED")
        self.assertIn("superseded", self.row(sup)[4])
        for d, why in ((act, "kit-wave active"), (sig, "kit-wave signed"), (unk, "kit-wave unknown"),
                       (kept, "kitwave-keep"), (young, "lt6h"), (gitd, "git inside"), (signedrec, "signed")):
            self.assertTrue(os.path.isdir(d), d)
            self.assertTrue(self.row(d)[4].startswith(why), (d, self.row(d)))

    def test_a_superseded_xpath_and_any_host(self):
        old = self.attempt("item_xp", 2, event="ev_old")      # older plan dir, state now runs attempt_5 elsewhere
        newer = self.attempt("item_xn", 7, event="ev_old")    # NEWER number than the state's current: keep
        other_act = self.attempt("item_oh", 1)                # active under another host name (ran_on copy)
        other_keep = self.attempt("item_ok", 1)               # keep path listed under the hub "localhost" name
        self.kw = {"attempts": {"localhost:" + other_act: {"active": True, "signed": False, "terminal": []}},
                   "latest": {},
                   "keep": ["localhost:" + os.path.join(other_keep, "gen")],
                   "current_di": {"hbm|item_xp": 5, "hbm|item_xn": 5, "hbm|item_ok": 3}}
        self.run_job()
        self.assertFalse(os.path.exists(old))
        self.assertIn("superseded-xpath", self.row(old)[4])
        self.assertTrue(os.path.isdir(newer))
        self.assertTrue(self.row(newer)[4].startswith("kit-wave unknown"), self.row(newer))
        self.assertTrue(os.path.isdir(other_act))
        self.assertTrue(self.row(other_act)[4].startswith("kit-wave active"), self.row(other_act))
        self.assertTrue(os.path.isdir(other_keep))
        self.assertTrue(self.row(other_keep)[4].startswith("kitwave-keep"), self.row(other_keep))

    def test_reduce_current_di(self):
        st = {"items": {"hbm|item_xp|s1": {"kit": "epyc4:/srv/x/kit-wave/hbm/ev_new/items/item_xp/attempt_5/gen/k",
                                             "status": "FAIL"}}}
        out = ac.reduce_kitwave(st, [])
        self.assertEqual(out["current_di"], {"hbm|item_xp": 5})

    def test_queuename_ignores_plan_dir_and_mounts(self):
        self.assertTrue(ac.generic_name("opentallas-scratch2"))
        d = self.attempt("item_pq", 1, event="event28w_c")
        self.qwords = ["event28w_c", "opentallas-scratch2"]
        self.kw = {"attempts": {"hx:" + d: {"active": False, "signed": False, "terminal": ["FAIL/None"]}},
                   "latest": {}, "keep": []}
        self.run_job()
        self.assertFalse(os.path.exists(d), self.row(d))

    def test_queuename_skip_superseded_flag(self):
        old = self.attempt("item_qsuper", 1, event="evq")
        cur = self.attempt("item_qsuper", 4, event="evq")
        self.qwords = ["item_qsuper"]
        self.kw = {"attempts": {"hx:" + cur: {"active": False, "signed": False, "terminal": ["FAIL/None"]}},
                   "latest": {"hx:" + os.path.dirname(cur): 4}, "keep": []}
        self.run_job()
        self.assertTrue(os.path.isdir(old)); self.assertTrue(os.path.isdir(cur))
        self.run_job("--queuename-skip-superseded")
        self.assertFalse(os.path.exists(old), self.row(old))
        self.assertTrue(os.path.isdir(cur))
        self.assertTrue(self.row(cur)[4].startswith("queuename"), self.row(cur))

    def test_symlinked_lane_keep_protects(self):
        # INCIDENT 11-07: state names the attempt through a lane symlink, the scan finds the real path
        real = self.attempt("item_symlinkd", 2, event="evs")
        lane_real = real.split("/kit-wave/")[0]
        link = lane_real + "-link"
        os.symlink(lane_real, link)
        alias = link + real[len(lane_real):]
        self.kw = {"attempts": {"hx:" + alias: {"active": True, "signed": False, "terminal": []}},
                   "latest": {}, "keep": ["hx:" + os.path.join(alias, "gen")],
                   "current_di": {"hbm|item_symlinkd": 5}}
        self.run_job("--queuename-skip-superseded")
        self.assertTrue(os.path.isdir(real), self.row(real))
        self.kw = {"attempts": {}, "latest": {}, "keep": ["hx:" + os.path.join(alias, "gen")],
                   "current_di": {"hbm|item_symlinkd": 5}}
        self.run_job("--queuename-skip-superseded")
        self.assertTrue(os.path.isdir(real), self.row(real))
        self.assertTrue(self.row(real)[4].startswith("kitwave-keep"), self.row(real))

    def test_independent_check_alerts_when_canon_misses(self):
        real = self.attempt("item_indepchk", 2, event="evi")
        lane_real = real.split("/kit-wave/")[0]
        link = lane_real + "-lnk"
        os.symlink(lane_real, link)
        alias = link + real[len(lane_real):]
        self.kw = {"attempts": {}, "latest": {}, "keep": ["hx:" + os.path.join(alias, "gen")],
                   "current_di": {"hbm|item_indepchk": 5}}
        orig = ac.Paths._realprefix
        ac.Paths._realprefix = lambda self_, p: p          # simulate the pre-fix canon (no symlink resolution)
        try:
            rc = self.run_job("--queuename-skip-superseded")
        finally:
            ac.Paths._realprefix = orig
        self.assertTrue(os.path.isdir(real))
        self.assertEqual(rc, 3)
        os.unlink(os.path.join(self.state, "ALERT"))

    def test_a_disabled_without_kitwave(self):
        d = self.attempt("item_x", 1)
        self.run_job()
        self.assertTrue(os.path.isdir(d))
        self.assertEqual(self.row(d)[4], "no kit-wave snapshot")


class TestSkips(Base):
    def assertSkip(self, b, why):
        r = self.row(b)
        self.assertIsNotNone(r, b)
        self.assertEqual(r[3], "SKIP", r)
        self.assertTrue(r[4].startswith(why), r)
        self.assertTrue(os.path.exists(os.path.join(b, "5_route.odb")))

    def test_protected_parent_child_and_alias(self):
        k1, b1 = self.kit_b("lp/k1")
        k2, b2 = self.kit_b("lp/k2")
        k3, b3 = self.kit_b("lp/k3")
        self.prot += [(k1 + "/run/results/asap7/d/base/6_final.odb", "child row"),
                      (os.path.join(self.root, "lp"), "parent row"),
                      ]
        self.run_job()
        self.assertSkip(b1, "protected")
        self.assertSkip(b2, "protected")
        self.assertSkip(b3, "protected")

    def test_protected_alias_form_and_relative(self):
        k1, b1 = self.kit_b("la/k1")
        k2, b2 = self.kit_b("lb/k2")
        alias = k1.replace(f"{self.t}/srv/scr", f"{self.t}/home/scratch-root")
        self.prot += [(alias, "alias form")]
        rows = ac.parse_protected("intel1 scratch3/claude/x/y kit\nh\t/srv/a/claude/b\tz\n", "f")
        self.assertEqual([p for p, _ in rows], ["/srv/opentallas-scratch3/claude/x/y", "/srv/a/claude/b"])
        self.run_job()
        self.assertSkip(b1, "protected")
        self.assertEqual(self.row(b2)[3], "DELETED")

    def test_counted_by_signed_record(self):
        k, b = self.kit_b("lc/k")
        rs = os.path.join(self.root, "lc2/resign/signoff/signoff.json")
        os.makedirs(os.path.dirname(rs))
        with open(rs, "w") as f:
            json.dump({"verdict": "SIGNED", "inputs": {"odb": b + "/6_final.odb"}}, f)
        k2, b2 = self.kit_b("lc/notsigned")
        rs2 = os.path.join(self.root, "lc2/fail/signoff/signoff.json")
        os.makedirs(os.path.dirname(rs2))
        with open(rs2, "w") as f:
            json.dump({"verdict": "NOT SIGNED", "inputs": {"odb": b2 + "/6_final.odb"}}, f)
        # a lane-root citation must not block the lane's other trees
        k3, b3 = self.kit_b("lc3/k")
        rs3 = os.path.join(self.root, "lc2/r3/PROVENANCE.json")
        os.makedirs(os.path.dirname(rs3))
        with open(rs3, "w") as f:
            json.dump({"kind": "resign", "verdict": "SIGNED", "lane_dir": os.path.join(self.root, "lc3")}, f)
        self.run_job()
        self.assertSkip(b, "counted")
        self.assertEqual(self.row(b2)[3], "DELETED")
        self.assertEqual(self.row(b3)[3], "DELETED")

    def test_queue_path_and_names(self):
        k1, b1 = self.kit_b("lq/qpath")
        k2, b2 = self.kit_b("lq/specific_dirname")
        k3, b3 = self.kit_b("lq/0123456789abcdef")
        k4, b4 = self.kit_b("lq/qwen_compute")
        self.qpaths = [k1 + "/run/logs"]
        self.qwords = ["specific_dirname", "0123456789abcdef", "qwen_compute", "lq"]
        self.run_job()
        self.assertSkip(b1, "queuepath")
        self.assertSkip(b2, "queuename")
        self.assertEqual(self.row(b3)[3], "DELETED")
        self.assertEqual(self.row(b4)[3], "DELETED")

    def test_queuename_skip_trim_c_flag(self):
        # AUTOCLEAN-9 11-08: a design type name in a post blocks old class c trims of that type in every lane
        _, c1 = self.kit_c("lt/kv3_pv_v5n")
        k2, c2 = self.kit_c("lt2/kv3_pv_v5n")
        _, b3 = self.kit_b("lt3/kv3_pv_v5n")
        self.qwords = ["kv3_pv_v5n"]
        self.qpaths = [k2]
        self.run_job()
        self.assertEqual(self.row(c1)[3], "SKIP"); self.assertTrue(self.row(c1)[4].startswith("queuename"), self.row(c1))
        self.assertTrue(os.path.exists(os.path.join(c1, "3_3_place_gp.odb")))
        self.run_job("--queuename-skip-trim-c")
        self.assertEqual(self.row(c1)[3], "DELETED", self.row(c1))
        self.assertEqual(sorted(os.listdir(c1)), ["2_floorplan.odb", "3_place.odb", "4_cts.odb"])
        self.assertEqual(self.row(c2)[3], "SKIP")             # an exact queue path still protects
        self.assertTrue(self.row(c2)[4].startswith("queuepath"), self.row(c2))
        self.assertTrue(os.path.exists(os.path.join(c2, "3_3_place_gp.odb")))
        self.assertSkip(b3, "queuename")                      # class b unchanged
        self.assertTrue(os.path.exists(os.path.join(b3, "5_route.odb")))

    def test_c_resume_pending_fail_attempt(self):
        # COORD 11-08 04:4x: the kit wave resumes FAIL rows from their last valid stage; class c keeps their files
        def att(item, n, young=True):
            d = os.path.join(self.root, f"kw-r/kit-wave/hbm/ev1/items/{item}/attempt_{n}")
            k, b = self.kit_c(os.path.relpath(os.path.join(d, f"gen/{item}"), self.root))
            age_tree(d, mtime=OLD if young else time.time() - 30 * 3600)
            if young:
                touch(os.path.join(d, "gen/fail.log"), mtime=time.time() - 8 * 3600)   # attempt < 24 h, files > 6 h
            return d, b
        fail, bf = att("i_fail", 2)
        sup, bs = att("i_sup", 1)
        unk, bu = att("i_unk", 1)
        canc, bc = att("i_canc", 1)
        old, bo = att("i_old", 1, young=False)
        _, bn = self.kit_c("kw-r/kit-wave/hbm/ev1/items/i_noatt/gen/i_noatt")     # item dir without attempt_N
        touch(os.path.join(self.root, "kw-r/kit-wave/hbm/ev1/items/i_noatt/gen/x.log"), mtime=time.time() - 8 * 3600)
        h = "hx:"
        self.kw = {"attempts": {h + fail: {"active": False, "signed": False, "terminal": ["ENQUEUED/FAIL", "stage:FAIL"]},
                                h + sup: {"active": False, "signed": False, "terminal": ["FAIL/None"]},
                                h + canc: {"active": False, "signed": False, "terminal": ["CANCELLED/None"]},
                                h + old: {"active": False, "signed": False, "terminal": ["FAIL/None"]}},
                   "latest": {h + os.path.dirname(sup): 3, h + os.path.dirname(fail): 2}, "keep": []}
        self.run_job("--queuename-skip-trim-c", "--classes", "c")   # class a would take whole finished attempts
        for b in (bf, bu, bn):
            self.assertEqual(self.row(b)[3], "SKIP", self.row(b))
            self.assertTrue(self.row(b)[4].startswith("resume-pending"), self.row(b))
            self.assertTrue(os.path.exists(os.path.join(b, "3_3_place_gp.odb")))
        for b in (bs, bc, bo):
            self.assertEqual(self.row(b)[3], "DELETED", self.row(b))
            self.assertEqual(sorted(os.listdir(b)), ["2_floorplan.odb", "3_place.odb", "4_cts.odb"])

    def test_parse_queue_window_and_continuation(self):
        now = time.time()
        recent = time.strftime("%Y-%m-%d %H:%M", time.localtime(now - 3600))
        old = time.strftime("%Y-%m-%d %H:%M", time.localtime(now - 40 * 3600))
        txt = (f"- {old} PST STATE [A] /srv/opentallas-scratch2/claude/old/kit\n  cont /srv/x/claude/oldcont\n"
               f"- {recent} PST STATE [B] epyc6:/srv/opentallas-scratch2/claude/new/kit_dirname.\n"
               f"  - continuation scratch3/claude/newcont/zz\n")
        paths, words = ac.parse_queue(txt, now, 25, tz="")
        self.assertIn("/srv/opentallas-scratch2/claude/new/kit_dirname", paths)
        self.assertIn("/srv/opentallas-scratch3/claude/newcont/zz", paths)
        self.assertNotIn("/srv/opentallas-scratch2/claude/old/kit", paths)
        self.assertNotIn("/srv/x/claude/oldcont", paths)
        self.assertIn("kit_dirname", words)

    def test_live_cwd_cmdline_fd_docker(self):
        k1, b1 = self.kit_b("lv/cwd")
        k2, b2 = self.kit_b("lv/cmd")
        k3, b3 = self.kit_b("lv/fd")
        k4, b4 = self.kit_b("lv/dock")
        k5, b5 = self.kit_b("lv/dockanc/inner")
        self.spawn([sys.executable, "-c", "import time; time.sleep(60)"], cwd=k1)
        self.spawn([sys.executable, "-c", "import time; time.sleep(60)", k2 + "/run"])
        env = dict(os.environ, P=os.path.join(b3, "6_final.odb"))
        self.spawn([sys.executable, "-c", "import os,time; f=open(os.environ['P']); time.sleep(60)"], env=env)
        with open(os.path.join(self.ddir, "ids"), "w") as f:
            f.write("c1\nc2\n")
        with open(os.path.join(self.ddir, "mounts"), "w") as f:
            f.write(f"{k4}/run {os.path.join(self.root, 'lv/dockanc')} \n")
        self.run_job()
        self.assertSkip(b1, "live cwd")
        self.assertSkip(b2, "live cmdline")
        self.assertSkip(b3, "live fd")
        self.assertSkip(b4, "docker mount")
        self.assertSkip(b5, "docker mount")

    def test_hardlink_gitlocked_keep_lanes(self):
        k1, b1 = self.kit_b("lh/hl")
        os.link(os.path.join(b1, "5_route.odb"), os.path.join(self.t, "otherlink"))
        k2, b2 = self.kit_b("lh/wt/kit")
        gd = os.path.join(self.t, "gitadmin")
        os.makedirs(gd)
        touch(os.path.join(gd, "locked"), n=1)
        with open(os.path.join(self.root, "lh/wt/.git"), "w") as f:
            f.write(f"gitdir: {gd}\n")
        k3, b3 = self.kit_b("lh/keepanc/kit")
        touch(os.path.join(self.root, "lh/keepanc/.keep"), n=0)
        k4, b4 = self.kit_b("lh/keepin")
        touch(os.path.join(k4, "sub/.keep"), n=0)
        k5, b5 = self.kit_b("tok-lane/kit")
        k6, b6 = self.kit_b("kv-fn-9/kit")
        k7, b7 = self.kit_b("lh/rtools/kit")
        self.run_job()
        self.assertSkip(b1, "hardlink")
        self.assertSkip(b2, "gitlocked")
        self.assertSkip(b3, "keep")
        self.assertSkip(b4, "keep")
        self.assertSkip(b5, "lane")
        self.assertSkip(b6, "lane")
        self.assertSkip(b7, "tool tree")

    def test_c_old_keep_finished_only(self):
        # COORD 11-08 08:0x / 09:2x (DISK-URGENT-1): an ancestor .keep older than --c-old-keep-h does not stop the
        # class c trim of a FINISHED or SUPERSEDED kit (since ROMW-LOSS-1124 the delete guard still refuses it); young .keep, .keep inside the kit, unfinished kits and every
        # other guard still protect
        day3 = time.time() - 72 * 3600
        touch(os.path.join(self.root, "ok/.keep"), n=0, mtime=day3)
        touch(os.path.join(self.root, "yk/.keep"), n=0, mtime=time.time() - 10 * 3600)
        fin, bfin = self.kit_c("ok/fin")
        touch(os.path.join(bfin, "6_final.odb"))
        sig, bsig = self.kit_c("ok/sig")
        touch(os.path.join(sig, "signoff/signoff.json"), n=10)
        unf, bunf = self.kit_c("ok/unf")
        inner, binner = self.kit_c("ok/inner")
        touch(os.path.join(binner, "6_final.odb"))
        touch(os.path.join(inner, "sub/.keep"), n=0)
        young, byoung = self.kit_c("yk/fin")
        touch(os.path.join(byoung, "6_final.odb"))
        prot, bprot = self.kit_c("ok/prot")
        touch(os.path.join(bprot, "6_final.odb"))
        self.prot.append((prot, "test protected"))
        a1 = os.path.join(self.root, "ok/kit-wave/hbm/ev1/items/it/attempt_1")
        _, ba1 = self.kit_c(os.path.relpath(os.path.join(a1, "gen/it"), self.root))
        os.makedirs(os.path.join(self.root, "ok/kit-wave/hbm/ev1/items/it/attempt_2"))
        age_tree(os.path.join(self.root, "ok/kit-wave"), mtime=time.time() - 30 * 3600)
        self.run_job("--queuename-skip-trim-c", "--classes", "c")          # negative control: flag off
        for b in (bfin, ba1):
            self.assertEqual(self.row(b)[3], "SKIP", self.row(b)); self.assertTrue(self.row(b)[4].startswith("keep"), self.row(b))
            self.assertTrue(os.path.exists(os.path.join(b, "3_3_place_gp.odb")))
        self.run_job("--queuename-skip-trim-c", "--classes", "c", "--c-old-keep-h", "48")
        self.assertTrue(self.row(bsig)[4].startswith("counted"), self.row(bsig))   # a signed kit stays counted
        # ROMW-LOSS-1124 (01a61a3ddd): ot_delete_guard refuses any path under a .keep, whatever its age, so the old-keep pass picks
        # the finished kits but the guard refuses the delete and every file stays (only removing the .keep file allows it)
        for b in (bfin, ba1):
            self.assertNotEqual(self.row(b)[3], "DELETED", self.row(b))
            self.assertIn(".keep", self.row(b)[4], self.row(b))
            self.assertTrue(os.path.exists(os.path.join(b, "3_3_place_gp.odb")))
            self.assertTrue(os.path.exists(os.path.join(b, "3_place.odb")))
            self.assertTrue(os.path.exists(os.path.join(b, "2_floorplan.odb")))
        for b in (bunf, binner, byoung):
            self.assertEqual(self.row(b)[3], "SKIP", self.row(b)); self.assertTrue(self.row(b)[4].startswith("keep"), self.row(b))
            self.assertTrue(os.path.exists(os.path.join(b, "3_3_place_gp.odb")))
        self.assertEqual(self.row(bprot)[3], "SKIP", self.row(bprot))   # positive control: protected still wins
        self.assertTrue(self.row(bprot)[4].startswith("protected"), self.row(bprot))
        self.assertTrue(os.path.exists(os.path.join(bprot, "3_3_place_gp.odb")))

    def test_alternates_target(self):
        k, b = self.kit_b("lalt/objsrc")
        repo = os.path.join(self.root, "lalt2/repo/.git/objects/info")
        os.makedirs(repo)
        with open(os.path.join(repo, "alternates"), "w") as f:
            f.write(k + "/objects\n")
        self.run_job()
        self.assertSkip(b, "local keep")

    def test_inode_dedupe_roots(self):
        os.symlink(self.root, os.path.join(self.t, "rootalias"))
        self.assertEqual(ac.dedupe_roots([self.root, os.path.join(self.t, "rootalias")]), [self.root])


class TestAliases(unittest.TestCase):
    def test_findmnt(self):
        txt = ("/ /dev/md0\n/srv/opentallas-scratch3 /dev/md0[/home/ubuntu/scratch-root]\n"
               "/var/lib/docker /dev/md1[/system/docker]\n/run/docker/netns/x nsfs[net:[4026539810]]\n"
               "/srv/opentallas-scratch2 /dev/md1\n")
        al = ac.parse_findmnt(txt)
        self.assertIn(("/home/ubuntu/scratch-root", "/srv/opentallas-scratch3"), al)
        self.assertIn(("/srv/opentallas-scratch2/system/docker", "/var/lib/docker"), al)
        P = ac.Paths(al)
        self.assertEqual(P.canon("/home/ubuntu/scratch-root/claude/a"), "/srv/opentallas-scratch3/claude/a")
        self.assertIn("/home/ubuntu/scratch-root/claude/a", P.forms("/srv/opentallas-scratch3/claude/a"))
        ps = ac.PathSet([("/home/ubuntu/scratch-root/claude/a/k", "row")], canon=P.canon)
        self.assertTrue(ps.hit("/srv/opentallas-scratch3/claude/a/k/run"))
        self.assertTrue(ps.hit("/srv/opentallas-scratch3/claude/a"))
        self.assertIsNone(ps.hit("/srv/opentallas-scratch3/claude/b"))


class TestSafety(Base):
    def test_alert_stop_and_sticky(self):
        k1, b1 = self.kit_b("lz/a1")
        k2, b2 = self.kit_b("lz/a2")
        orig = ac.Job.eval_trim
        snapf = os.path.join(self.snap, "protected.tsv")

        def sneaky(job, cls, d):
            r = orig(job, cls, d)
            if d == b1:                    # a protected row appears between the scan and the recheck
                with open(snapf, "a") as f:
                    f.write(f"{k1}\tlate row\n")
            return r
        ac.Job.eval_trim = sneaky
        try:
            rc = self.run_job()
        finally:
            ac.Job.eval_trim = orig
        self.assertEqual(rc, 3)
        self.assertEqual(self.row(b1)[3], "ALERT")
        self.assertIsNone(self.row(b2))            # no further rows / deletes after the ALERT
        self.assertTrue(os.path.exists(os.path.join(b1, "5_route.odb")))
        self.assertTrue(os.path.exists(os.path.join(b2, "5_route.odb")))
        self.assertTrue(os.path.exists(os.path.join(self.state, "ALERT")))
        self.assertEqual(self.run_job(), 3)        # sticky
        self.assertIn("sticky", self.out)

    def test_positive_control_failure_aborts(self):
        k, b = self.kit_b("lctl/k")
        orig = ac.Job.delete
        ac.Job.delete = lambda job, cls, files: 0
        try:
            rc = self.run_job()
        finally:
            ac.Job.delete = orig
        self.assertEqual(rc, 4)
        self.assertTrue(os.path.exists(os.path.join(b, "5_route.odb")))
        self.assertFalse(os.path.exists(os.path.join(self.root, "_ot_autoclean_ctl")))

    def test_negative_control_failure_aborts(self):
        k, b = self.kit_b("lctl/k")
        orig = ac.Job.guard_hits
        ac.Job.guard_hits = lambda job, k: None
        try:
            rc = self.run_job()
        finally:
            ac.Job.guard_hits = orig
        self.assertEqual(rc, 4)
        self.assertTrue(os.path.exists(os.path.join(b, "5_route.odb")))

    def test_fail_closed_inputs(self):
        k, b = self.kit_b("lfc/k")
        self.assertEqual(self.run_job(snap_age=4 * 3600), 2)
        self.assertEqual(self.run_job("--min-protected", "1000"), 2)
        self.docker = "/nonexistent/docker"
        self.assertEqual(self.run_job(), 2)
        self.assertTrue(os.path.exists(os.path.join(b, "5_route.odb")))
        open(os.path.join(self.t, "OFF"), "w").close()
        self.docker = "sh " + os.path.join(self.ddir, "fake")
        self.assertEqual(self.run_job(), 0)
        self.assertIn("OFF switch", self.out)
        self.assertTrue(os.path.exists(os.path.join(b, "5_route.odb")))

    def test_docker_container_gone_between_ps_and_inspect(self):
        k, b = self.kit_b("dkr/k")
        with open(os.path.join(self.ddir, "ids"), "w") as f:
            f.write("abc123\n")
        gone = os.path.join(self.ddir, "gone")
        with open(gone, "w") as f:
            f.write('#!/bin/sh\ncase "$1" in ps) echo abc123;; inspect) echo "error: no such object: abc123" >&2; exit 1;; esac\n')
        self.docker = "sh " + gone
        self.assertEqual(self.run_job(), 0)
        self.assertFalse(os.path.exists(os.path.join(b, "5_route.odb")))
        bad = os.path.join(self.ddir, "bad")
        with open(bad, "w") as f:
            f.write('#!/bin/sh\ncase "$1" in ps) echo abc123;; inspect) echo "permission denied" >&2; exit 1;; esac\n')
        k2, b2 = self.kit_b("dkr/k2")
        self.docker = "sh " + bad
        self.assertEqual(self.run_job(), 2)
        self.assertTrue(os.path.exists(os.path.join(b2, "5_route.odb")))

    def test_docker_inspect_chunk_timeout_retries_per_id(self):
        # CLEAN-AGGR-R3: a batched inspect that hangs is retried per id; mounts found per id still protect
        k, b = self.kit_b("dkc/k")
        slow = os.path.join(self.ddir, "slow")
        with open(slow, "w") as f:
            f.write('#!/bin/sh\ncase "$1" in ps) echo a1; echo a2;; inspect) if [ $# -gt 4 ]; then sleep 30; fi; '
                    'if [ "$4" = a2 ]; then echo "%s"; else echo ""; fi;; esac\n' % os.path.dirname(b))
        old = (ac.DOCKER_INSPECT_CHUNK_TIMEOUT, ac.DOCKER_INSPECT_ONE_TIMEOUT)
        ac.DOCKER_INSPECT_CHUNK_TIMEOUT, ac.DOCKER_INSPECT_ONE_TIMEOUT = 1, 10
        try:
            lv = ac.Live("sh " + slow)
        finally:
            ac.DOCKER_INSPECT_CHUNK_TIMEOUT, ac.DOCKER_INSPECT_ONE_TIMEOUT = old
        self.assertIn(os.path.normpath(os.path.dirname(b)), lv.mounts)

    def test_triage_stop_keeps_cts_diagnostics_48h(self):
        """COORD 11-21 (FABLE-PD-QC-2045): a SETUP_TRIAGE-stopped kit keeps 4_cts_final.rpt, CTS logs and gate logs; DBs go"""
        f = os.path.join(self.t, "tri/attempt_1")
        rpt = touch(os.path.join(f, "run/reports/asap7/x/base/4_cts_final.rpt"))
        log = touch(os.path.join(f, "run/logs/asap7/x/base/4_1_cts.log"))
        gate = touch(os.path.join(f, "postcts_gate_TT.log"))
        db = touch(os.path.join(f, "run/results/asap7/x/base/4_cts.odb"))
        fp = os.path.join(f, "FAIL_POSTCTS")
        with open(fp, "w") as fh:
            fh.write("FAIL_POSTCTS SETUP_TRIAGE pre-route setup estimate below the stop\n")
        self.assertIsNotNone(ac.triage_stop_age(f))
        job = ac.Job.__new__(ac.Job)
        job.a = type("A", (), {"rm_jobs": 1, "aggressive": False})()
        self.assertIsNotNone(job.keep_reports(f))
        for q in (rpt, log, gate, fp):
            self.assertTrue(os.path.exists(q), q)
        self.assertFalse(os.path.exists(db))
        old = os.path.join(self.t, "tri2/attempt_1")
        touch(os.path.join(old, "run/results/asap7/x/base/4_cts.odb"))
        g2 = touch(os.path.join(old, "postcts_gate_TT.log"))
        fp2 = os.path.join(old, "FAIL_POSTCTS")
        with open(fp2, "w") as fh:
            fh.write("SETUP_TRIAGE\n")
        os.utime(fp2, (time.time() - 49 * 3600,) * 2)
        self.assertIsNone(job.keep_reports(old))           # stop older than 48 h, no reports/logs dir: removed whole by the caller
        self.assertTrue(os.path.exists(g2))

    def test_never_names(self):
        job = ac.Job.__new__(ac.Job)
        with self.assertRaises(OSError):
            job.delete("b", [touch(os.path.join(self.t, "x/2_floorplan.odb"))])
        for n in ("2_floorplan.odb", "3_place.odb", "4_cts.odb", "5_1_grt.odb", "5_2_route.odb", "6_final.odb"):
            self.assertNotIn(n, ac.TRIM_B + ac.TRIM_C)

    def test_wt_reaper_call(self):
        self.kit_b("lw/k")
        fake = os.path.join(self.t, "fake_reaper.py")
        with open(fake, "w") as f:
            f.write("import sys,json\nopen(sys.argv[0]+'.argv','w').write(json.dumps(sys.argv[1:]))\nprint('wt-reaper: ok')\n")
        self.kw = {"attempts": {}, "latest": {}, "keep": ["hx:/srv/q/claude/src_tree"]}
        self.prot += [("/srv/p/claude/prot_row", "x")]
        self.run_job(wt=fake)
        argv = ac.jl(fake + ".argv")
        i = argv.index("--protected-dbs")
        self.assertEqual(argv[argv.index("--protected-dbs-repo") + 1], "")
        self.assertIn("--apply", argv)
        union = ac.rd(argv[i + 1])
        self.assertIn("hx\t/srv/q/claude/src_tree\tkitwave", union)
        self.assertIn("hx\t/srv/p/claude/prot_row\tprotected", union)
        self.assertIn("wt-reaper rc 0", self.out)

    def test_union_real_sources_only(self):
        # DISK-URGENT-2 audit, COORD 11-08: the union is copied back to protect.d/protected-dbs.txt by wt-reaper.  With the
        # flag, a path dropped from every real source leaves the union on the next tick and its row is free to go.
        home = os.path.join(self.t, "home")
        pd = os.path.join(home, ".local/state/wt-reaper/protect.d")
        os.makedirs(pd)
        k, b = self.kit_c("lane/kit")
        src = os.path.join(pd, "lane.txt")
        fake = os.path.join(self.t, "fake_sync.py")
        with open(fake, "w") as f:
            f.write("import sys,shutil\nsrc=sys.argv[sys.argv.index('--protected-dbs')+1]\n"
                    f"shutil.copy(src,{os.path.join(pd, 'protected-dbs.txt')!r})\nprint('wt-reaper: ok')\n")
        def union():
            return ac.rd(os.path.join(self.state, "protected-union.txt"))
        saved = ac.HOME
        ac.HOME = home
        try:
            with open(src, "w") as f:
                f.write(k + "\n")
            self.run_job("--classes", "c", "--union-real-sources-only", wt=fake)      # tick 1: a real source names it
            self.assertTrue(self.row(b)[4].startswith("local keep"), self.row(b))
            self.assertIn(k, union())
            self.assertTrue(os.path.exists(os.path.join(b, "3_3_place_gp.odb")))
            os.unlink(src)
            self.run_job("--classes", "c", wt=fake)                                  # negative control: flag off, it stays
            self.assertTrue(self.row(b)[4].startswith("local keep"), self.row(b))
            self.assertIn("protected-dbs.txt", self.row(b)[4])
            self.assertIn(k, union())
            self.run_job("--classes", "c", "--union-real-sources-only", wt=fake)      # no source left: gone from the union
            self.assertNotIn(k, union())
            self.assertEqual(self.row(b)[3], "DELETED", self.row(b))
            self.assertFalse(os.path.exists(os.path.join(b, "3_3_place_gp.odb")))
            self.assertTrue(os.path.exists(os.path.join(b, "3_place.odb")))
            k2, b2 = self.kit_c("lane/kit2")                                         # a real protected row still holds
            self.prot.append((k2, "real protected row"))
            self.run_job("--classes", "c", "--union-real-sources-only", wt=fake)
            self.assertTrue(self.row(b2)[4].startswith("protected"), self.row(b2))
            self.assertIn(k2, union())
        finally:
            ac.HOME = saved

    def test_spill_done_stops_holding(self):
        # COORD 11-08: <tag>.done = back-copy finished (spill_sweep reads only *.json).  With the flag it holds nothing; a
        # pending *.json still holds; flag off is the negative control.
        home = os.path.join(self.t, "home")
        sp = os.path.join(home, ".local/state/ot-run/spill_pending")
        os.makedirs(sp)
        k, b = self.kit_c("lane/spilled")
        k2, b2 = self.kit_c("lane/pending")
        with open(os.path.join(sp, "1-1.done"), "w") as f:
            json.dump({"roots": [k]}, f)
        with open(os.path.join(sp, "2-2.json"), "w") as f:
            json.dump({"roots": [k2]}, f)
        saved = ac.HOME
        ac.HOME = home
        try:
            self.run_job("--classes", "c")
            self.assertIn("1-1.done", self.row(b)[4])
            self.assertTrue(os.path.exists(os.path.join(b, "3_3_place_gp.odb")))
            self.run_job("--classes", "c", "--union-real-sources-only")
            self.assertEqual(self.row(b)[3], "DELETED", self.row(b))
            self.assertFalse(os.path.exists(os.path.join(b, "3_3_place_gp.odb")))
            self.assertIn("2-2.json", self.row(b2)[4])
            self.assertTrue(os.path.exists(os.path.join(b2, "3_3_place_gp.odb")))
        finally:
            ac.HOME = saved


class TestKitwave(unittest.TestCase):
    def test_reduce(self):
        A = "/srv/s2/claude/kit-wave/hbm/e1/items"
        st = {"items": {
            "1": {"status": "FAIL", "kit": f"epyc4:{A}/it/attempt_1/gen/k"},
            "2": {"status": "RUNNING", "kit": f"epyc4:{A}/it/attempt_3/gen/k",
                  "resume": {"changed": [["synth", "runner", f"{A}/it/attempt_2/gen/k/run_kit.sh"]]}, "dir": "/d2"},
            "3": {"status": "CANCELLED", "q_status": "RUNNING", "kit": f"intel1:{A}/cq/attempt_1/gen/k"},
            "4": {"status": "ENQUEUED", "q_status": "SIGNED", "kit": f"intel1:{A}/sg/attempt_2/gen/k"},
            "5": {"status": "ENQUEUED", "q_status": "FAIL", "kit": f"intel1:{A}/ef/attempt_1/gen/k"},
            "6": {"status": "WEIRD", "kit": f"intel1:{A}/wd/attempt_1/gen/k"},
        }}
        rows = [{"kit": f"epyc4:{A}/st/attempt_4/gen/k", "status": "SIGNED", "class": "COUNTED"},
                {"kit": f"epyc4:{A}/st/attempt_2/gen/k", "status": "SUPERSEDED", "class": "SUPERSEDED"}]
        out = ac.reduce_kitwave(st, rows, read_spec=lambda d: {"src": "/srv/s2/claude/kw/src_x", "host": "epyc4"} if d == "/d2" else {})
        at = out["attempts"]
        self.assertEqual(at[f"epyc4:{A}/it/attempt_1"]["terminal"], ["FAIL/None"])
        self.assertTrue(at[f"epyc4:{A}/it/attempt_3"]["active"])
        self.assertTrue(at[f"intel1:{A}/cq/attempt_1"]["active"])
        self.assertTrue(at[f"intel1:{A}/sg/attempt_2"]["signed"])
        self.assertFalse(at[f"intel1:{A}/ef/attempt_1"]["active"])
        self.assertTrue(at[f"intel1:{A}/wd/attempt_1"]["active"])
        self.assertTrue(at[f"epyc4:{A}/st/attempt_4"]["signed"])
        self.assertEqual(at[f"epyc4:{A}/st/attempt_2"]["terminal"], ["stage:SUPERSEDED"])
        self.assertEqual(out["latest"][f"epyc4:{A}/it"], 3)
        self.assertNotIn(f"epyc4:{A}/it/attempt_2/gen/k/run_kit.sh", out["keep"])  # OWNER 11-12: a running job is self contained
        st["items"]["7"] = {"status": "QUEUED", "kit": f"epyc4:{A}/qq/attempt_3/gen/k",
                            "resume": {"changed": [["synth", "runner", f"{A}/qq/attempt_2/gen/k/run_kit.sh"]]}}
        out2 = ac.reduce_kitwave(st, rows)
        self.assertIn(f"epyc4:{A}/qq/attempt_2/gen/k/run_kit.sh", out2["keep"])    # a QUEUED row still copies from it
        self.assertIn("epyc4:/srv/s2/claude/kw/src_x", out["keep"])


class TestProtectedSources(unittest.TestCase):
    """COORD 2026-11-10 (AUTOCLEAN-13): lanes/prune/ARCHIVE-PROTECTED.tsv is the third protected list"""
    def setUp(self):
        self.t = tempfile.mkdtemp(prefix="ac-src-", dir=HERMETIC_TMP)
        self.coord = os.path.join(self.t, "coord")
        os.makedirs(os.path.join(self.coord, "lanes/prune"))
        with open(os.path.join(self.coord, "lanes/PROTECTED-DBS.txt"), "w") as f:
            f.write("hx\t/srv/none/claude/a/b\tkit_root\n")
        with open(os.path.join(self.coord, "PROTECTED-DBS.txt"), "w") as f:
            f.write("hx /srv/none/claude/c/d note\n")

    def tearDown(self):
        shutil.rmtree(self.t, ignore_errors=True)

    def write_ap(self, text):
        with open(os.path.join(self.coord, "lanes/prune/ARCHIVE-PROTECTED.tsv"), "w") as f:
            f.write(text)

    def test_archive_protected_rows_in_union(self):
        self.write_ap("# ARCHIVE protected union\n"
                      "any\t/srv/opentallas-scratch3/claude/kw24/eco/physical/die_plan/s81/bind\tasbuilt\n"
                      "intel2\t/srv/opentallas-scratch3/claude/kw24-wave-1106/runs\tlive input | NOTE 2026-11-10 retired\n")
        got = dict(ac.build_protected_union(self.coord))
        self.assertEqual(got.get("/srv/opentallas-scratch3/claude/kw24/eco/physical/die_plan/s81/bind"),
                         "lanes/prune/ARCHIVE-PROTECTED.tsv")
        self.assertIn("/srv/opentallas-scratch3/claude/kw24-wave-1106/runs", got)
        self.assertIn("/srv/none/claude/a/b", got)

    def test_archive_protected_required(self):
        # AUTOCLEAN-12 11-10 (live tool): the third list is REQUIRED like the first two; missing = refuse, nothing is deleted
        with self.assertRaises((RuntimeError, FileNotFoundError)):
            ac.build_protected_union(self.coord)
        self.write_ap("any\t/srv/none/claude/e/f\tasbuilt\n")
        rows = ac.build_protected_union(self.coord)
        self.assertEqual(sorted(p for p, _ in rows), ["/srv/none/claude/a/b", "/srv/none/claude/c/d", "/srv/none/claude/e/f"])

    def test_all_three_lists_required(self):
        self.write_ap("any\t/srv/none/claude/e/f\tasbuilt\n")
        for rel in ("PROTECTED-DBS.txt", "lanes/PROTECTED-DBS.txt", "lanes/prune/ARCHIVE-PROTECTED.tsv"):
            keep = os.path.join(self.coord, rel)
            data = open(keep).read()
            os.remove(keep)
            with self.assertRaises((RuntimeError, FileNotFoundError), msg=rel):
                ac.build_protected_union(self.coord)
            with open(keep, "w") as f:
                f.write(data)


class TestArchiveDriver(Base):
    def test_drive_archive_and_run(self):
        # a signed resign unit that cites a routed DB in a kit
        k, b = self.kit_b("larc/kit")
        unit = os.path.join(self.root, "larc/resign_x")
        os.makedirs(os.path.join(unit, "signoff"))
        os.makedirs(os.path.join(unit, "lec"))
        touch(os.path.join(unit, "lec/lec.json"), n=50)
        with open(os.path.join(unit, "signoff/signoff.json"), "w") as f:
            json.dump({"verdict": "SIGNED", "odb": b + "/6_final.odb"}, f)
        with open(os.path.join(unit, "PROVENANCE.json"), "w") as f:
            json.dump({"kind": "resign", "verdict": "SIGNED", "routed_db": b + "/6_final.odb"}, f)
        touch(os.path.join(b, "kit.lef"), n=77)
        k2, b2 = self.kit_b("larc/plainkit")
        coord = os.path.join(self.t, "coord")
        os.makedirs(os.path.join(coord, "lanes"))
        with open(os.path.join(coord, "lanes/PROTECTED-DBS.txt"), "w") as f:
            f.write("# header\nhx\t/srv/none/claude/a/b\tkit_root\n")
        with open(os.path.join(coord, "PROTECTED-DBS.txt"), "w") as f:
            f.write("hx /srv/none/claude/c/d note words\n")
        os.makedirs(os.path.join(coord, "lanes/prune"), exist_ok=True)
        with open(os.path.join(coord, "lanes/prune/ARCHIVE-PROTECTED.tsv"), "w") as f:
            f.write("any\t/srv/none/claude/e/f\tasbuilt\n")
        recent = time.strftime("%Y-%m-%d %H:%M")
        with open(os.path.join(coord, "lanes/COORD-REVIEW-QUEUE.md"), "w") as f:
            f.write(f"- {recent} PST STATE [X] nothing here /srv/none/claude/q/r\n")
        kws = os.path.join(self.t, "kws.json")
        with open(kws, "w") as f:
            json.dump({"items": {}}, f)
        shim = os.path.join(self.t, "shim.py")
        with open(shim, "w") as f:
            f.write("import subprocess,sys\nsys.exit(subprocess.run(['bash','-c',sys.argv[-1]]).returncode)\n")
        tools, rstate, arch = (os.path.join(self.t, x) for x in ("tools", "rstate", "archive"))
        base = ["drive", "--hosts", "hx", "--coord", coord, "--kitwave-state", kws, "--kitwave-stages", "/nonexistent",
                "--ssh", f"{sys.executable} -I {shim}", "--agidock-ssh", f"{sys.executable} -I {shim} agidock",
                "--agidock-python", f"{sys.executable} -I {tools}/ot-autoclean.py", "--archive-root", arch,
                "--compress", "zstd" if shutil.which("zstd") else "none", "--roots", self.root, "--tools-dir", tools,
                "--remote-state", rstate, "--design-export-hook", "",   # the export gate has its own tests (test_ot_autoclean_dx.py)
                f"--run-args=--roots {self.root} --docker '{self.docker}' --aliases {self.aliases} --min-protected 1 --wt-reaper '' --design-export off"]
        # ARCHIVED-BYTES 12-16: the guard's counted-db rule runs in legacy mode too and reads ~/.local/state/ot-delete-guard; the run gets its own HOME
        # with an empty counted list (no counted database here), never this host's live lists and alerts.log
        ghome = os.path.join(self.t, "guardhome")
        os.makedirs(os.path.join(ghome, ".local/state/ot-delete-guard"))
        with open(os.path.join(ghome, ".local/state/ot-delete-guard/counted_dbs.txt"), "w") as f:
            f.write("# built %d enabled 1\n" % time.time())
        env = dict(os.environ, OT_AUTOCLEAN_OFF_FILES=os.path.join(self.t, "OFF"), HOME=ghome)
        r = subprocess.run([sys.executable, "-I", SCRIPT] + base, capture_output=True, text=True, env=env, timeout=600)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("WOULD-ARCHIVE hx:" + unit, r.stdout)
        self.assertIn("hx: TOTAL class b WOULD", r.stdout)
        self.assertFalse(os.path.exists(arch))
        self.assertTrue(os.path.exists(os.path.join(b2, "5_route.odb")))
        prune = os.listdir(os.path.join(coord, "lanes/prune"))
        self.assertTrue(any(p.startswith("AUTOCLEAN-auto-hx-") for p in prune), prune)
        # apply
        r = subprocess.run([sys.executable, "-I", SCRIPT] + base[:1] + ["--apply"] + base[1:], capture_output=True,
                           text=True, env=env, timeout=600)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("ARCHIVED hx:" + unit, r.stdout, r.stdout)
        a = ac.jl(os.path.join(unit, "ARCHIVED.json"))
        paths = {f["path"] for f in a["files"]}
        for p in (unit + "/signoff/signoff.json", unit + "/PROVENANCE.json", unit + "/lec/lec.json",
                  b + "/6_final.odb", b + "/6_final.spef", b + "/kit.lef"):
            self.assertIn(p, paths)
            self.assertTrue(os.path.isfile(arch + "/hx" + p), p)
        self.assertNotIn(b + "/5_route.odb", paths)
        self.assertTrue(a["verify"].startswith("OK files"))
        # signed content untouched; the cited kit is counted (kept), the plain kit trimmed
        self.assertTrue(os.path.exists(os.path.join(b, "5_route.odb")))
        self.assertFalse(os.path.exists(os.path.join(b2, "5_route.odb")))
        # second pass: nothing new to archive
        r = subprocess.run([sys.executable, "-I", SCRIPT] + base[:1] + ["--apply", "--no-run"] + base[1:],
                           capture_output=True, text=True, env=env, timeout=600)
        self.assertIn("already archived 1, to archive 0", r.stdout)

    def test_verify_mismatch_writes_no_marker(self):
        unit = os.path.join(self.root, "lm/resign")
        with open(touch(os.path.join(unit, "signoff/signoff.json"), n=1), "w") as f:
            json.dump({"verdict": "SIGNED"}, f)
        arch = os.path.join(self.t, "archive")
        tools = os.path.join(self.t, "tools")
        os.makedirs(tools)
        shim = os.path.join(self.t, "shim.py")
        with open(shim, "w") as f:
            f.write("import subprocess,sys\nsys.exit(subprocess.run(['bash','-c',sys.argv[-1]]).returncode)\n")
        # the 'agidock' end corrupts every file it unpacks
        bad = os.path.join(self.t, "badshim.py")
        with open(bad, "w") as f:
            f.write("import subprocess,sys,os\nc=sys.argv[-1]\nr=subprocess.run(['bash','-c',c]).returncode\n"
                    f"[open(os.path.join(d,x),'a').write('!') for d,_,fs in os.walk({arch!r}) for x in fs] if 'tar -C' in c else None\n"
                    "sys.exit(r)\n")
        shutil.copy(SCRIPT, os.path.join(tools, "ot-autoclean.py"))
        ns = ac.argparse.Namespace(ssh=f"{sys.executable} -I {shim}", agidock_ssh=f"{sys.executable} -I {bad}",
                                   timeout=300, tools_dir=tools, remote_state=os.path.join(self.t, "rs"),
                                   roots=[self.root], find_timeout=300, archive_root=arch, apply=True, compress="none",
                                   agidock_python=f"{sys.executable} -I {tools}/ot-autoclean.py")
        d = ac.Driver(ns)
        d.py = f"{sys.executable} -I {tools}/ot-autoclean.py"
        rows = []
        buf = io.StringIO()
        with redirect_stdout(buf):
            ok = d.archive("hx", rows)
        self.assertFalse(ok, buf.getvalue())
        self.assertIn("verify mismatch", rows[0][6])
        self.assertFalse(os.path.exists(os.path.join(unit, "ARCHIVED.json")))


class SymlinkRootTest(unittest.TestCase):
    def test_symlinked_root_scanned_by_target(self):
        d = tempfile.mkdtemp()
        try:
            real = os.path.join(d, "scratch2", "claude"); os.makedirs(real)
            link = os.path.join(d, "scratch", "claude"); os.makedirs(os.path.dirname(link)); os.symlink(real, link)
            self.assertEqual(ac.dedupe_roots([link, real]), [os.path.realpath(real)])
        finally:
            shutil.rmtree(d)


class TestExpiry(Base):
    """DISK-1111 11-12: a wave-root row, a stale queue status and an old .keep no longer hold a finished attempt for ever"""
    attempt = TestClasses.attempt

    def _home_with_wave_root(self, wave_root):
        home = os.path.join(self.t, "home")
        pd = os.path.join(home, ".local/state/wt-reaper/protect.d")
        os.makedirs(pd)
        with open(os.path.join(pd, "kit_wave.txt"), "w") as f:
            f.write(wave_root + "\n")
        return home

    def test_wave_root_row_does_not_hold_class_a(self):
        d = self.attempt("item_wr", 1)                       # <root>/kw-x/kit-wave/hbm/ev1/items/item_wr/attempt_1
        wave_root = os.path.join(self.root, "kw-x/runs/hbm/kit-wave")
        sup = os.path.join(wave_root, "hbm/ev1/items/item_s/attempt_1")
        touch(os.path.join(sup, "gen/x/run/results/asap7/d/base/3_place.odb"))
        touch(os.path.join(sup, "geom/auto_geom.json"))
        age_tree(sup)
        home = self._home_with_wave_root(wave_root)
        self.kw = {"attempts": {"hx:" + sup: {"active": False, "signed": False, "terminal": ["FAIL/None"]}},
                   "latest": {"hx:" + os.path.dirname(sup): 3}, "keep": []}
        saved = ac.HOME
        ac.HOME = home
        try:
            self.run_job("--classes", "a")
        finally:
            ac.HOME = saved
        self.assertFalse(os.path.exists(sup), self.row(sup))          # superseded, below a wave-root row: deleted
        self.assertEqual(self.row(sup)[3], "DELETED")

    def test_hub_wave_root_protect_row_does_not_hold_class_a_clean_aggr_r3(self):
        wave_root = os.path.join(self.root, "kw-y/runs/hbm/kit-wave")
        sup = os.path.join(wave_root, "hbm/ev1/items/item_h/attempt_1")
        touch(os.path.join(sup, "gen/x/run/results/asap7/d/base/3_place.odb"))
        touch(os.path.join(sup, "geom/auto_geom.json"))
        age_tree(sup)
        pd = os.path.join(self.t, "pd_hub")
        os.makedirs(pd)
        with open(os.path.join(pd, "hub-kit_wave.txt"), "w") as f:
            f.write(wave_root + "\n")
        self.kw = {"attempts": {"hx:" + sup: {"active": False, "signed": False, "terminal": ["FAIL/None"]}},
                   "latest": {"hx:" + os.path.dirname(sup): 3}, "keep": []}
        saved = ac.PROTECT_D
        ac.PROTECT_D = pd
        try:
            self.run_job("--classes", "a")
        finally:
            ac.PROTECT_D = saved
        self.assertFalse(os.path.exists(sup), self.row(sup))
        self.assertTrue(os.path.isdir(wave_root))

    def test_snapshot_wave_root_row_no_alert_on_attempt_below_clean_aggr_r3(self):
        wave_root = os.path.join(self.root, "kw-z/runs/hbm/kit-wave")
        sup = os.path.join(wave_root, "hbm/ev1/items/item_z/attempt_1")
        touch(os.path.join(sup, "gen/x/run/results/asap7/d/base/3_place.odb"))
        touch(os.path.join(sup, "geom/auto_geom.json"))
        age_tree(sup)
        self.prot.append((wave_root, "hub kit_wave work root"))
        self.kw = {"attempts": {"hx:" + sup: {"active": False, "signed": False, "terminal": ["FAIL/None"]}},
                   "latest": {"hx:" + os.path.dirname(sup): 3}, "keep": []}
        rc = self.run_job("--classes", "a")
        self.assertNotEqual(rc, 3, self.out[-2000:])
        self.assertFalse(os.path.exists(os.path.join(self.state, "ALERT")))
        self.assertFalse(os.path.exists(sup), self.row(sup))
        self.assertTrue(os.path.isdir(wave_root))

    def test_push_replaces_read_only_tool_files_clean_aggr_r3(self):
        src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ot-autoclean.py")).read()
        self.assertIn("cp --remove-destination $T/tools/*", src)

    def test_wave_root_row_still_holds_itself(self):
        wave_root = os.path.join(self.root, "kw-x/runs/hbm/kit-wave")
        os.makedirs(wave_root)
        home = self._home_with_wave_root(wave_root)
        saved = ac.HOME
        ac.HOME = home
        try:
            self.run_job("--classes", "a")
        finally:
            ac.HOME = saved
        self.assertTrue(os.path.isdir(wave_root))

    def _state(self, status, q, attempt, updated, item="i1"):
        return {"kit": f"hx:/srv/s/claude/w/kit-wave/hbm/ev1/items/{item}/attempt_{attempt}/gen/k",
                "status": status, "q_status": q, "attempt": attempt, "updated": updated}

    def test_stale_queue_status_of_terminal_superseded_attempt_expires(self):
        old = time.time() - 40 * 3600
        st = {"items": {"hbm|i1|a": self._state("CANCELLED", "RUNNING", 1, old),
                        "hbm|i1|b": self._state("FAIL", None, 2, old)}}
        out = ac.reduce_kitwave(st, [])
        a1 = out["attempts"]["hx:/srv/s/claude/w/kit-wave/hbm/ev1/items/i1/attempt_1"]
        self.assertFalse(a1["active"], a1)
        self.assertFalse([k for k in out["keep"] if "attempt_1" in k], out["keep"])

    def test_stale_queue_status_newest_or_young_attempt_stays_active(self):
        old, now = time.time() - 40 * 3600, time.time()
        st = {"items": {"hbm|i1|a": self._state("CANCELLED", "RUNNING", 1, old),            # newest attempt: keep
                        "hbm|i2|a": self._state("CANCELLED", "RUNNING", 1, now, "i2"),      # young: keep
                        "hbm|i2|b": self._state("FAIL", None, 2, now, "i2")}}
        out = ac.reduce_kitwave(st, [])
        self.assertTrue(out["attempts"]["hx:/srv/s/claude/w/kit-wave/hbm/ev1/items/i1/attempt_1"]["active"])
        self.assertTrue(out["attempts"]["hx:/srv/s/claude/w/kit-wave/hbm/ev1/items/i2/attempt_1"]["active"])

    def test_running_status_never_expires(self):
        old = time.time() - 400 * 3600
        st = {"items": {"hbm|i1|a": self._state("RUNNING", "RUNNING", 1, old),
                        "hbm|i1|b": self._state("FAIL", None, 2, old)}}
        out = ac.reduce_kitwave(st, [])
        self.assertTrue(out["attempts"]["hx:/srv/s/claude/w/kit-wave/hbm/ev1/items/i1/attempt_1"]["active"])

    def test_keep_expires_after_n_hours_only_when_set(self):
        d = self.attempt("item_kp", 1)
        keep = os.path.join(d, ".keep")
        touch(keep, 10, mtime=time.time() - 9 * 86400)
        age_tree(d)
        os.utime(keep, (time.time() - 9 * 86400,) * 2)
        self.kw = {"attempts": {"hx:" + d: {"active": False, "signed": False, "terminal": ["FAIL/None"]}},
                   "latest": {}, "keep": []}
        self.run_job("--classes", "a")                        # default: .keep holds
        self.assertTrue(os.path.isdir(d))
        self.assertTrue(self.row(d)[4].startswith("keep"), self.row(d))
        self.run_job("--classes", "a", "--keep-expire-h", "168")
        # ROMW-LOSS-1124 (01a61a3ddd): the delete guard refuses any path under a .keep whatever its age; expiry only selects it
        self.assertTrue(os.path.isdir(d), self.row(d))
        self.assertNotEqual(self.row(d)[3], "DELETED", self.row(d))
        self.assertIn(".keep file keeps it", self.row(d)[4], self.row(d))

    def test_young_keep_still_holds_with_expiry_on(self):
        d = self.attempt("item_ky", 1)
        touch(os.path.join(d, ".keep"), 10, mtime=time.time() - 2 * 86400)
        age_tree(d)
        os.utime(os.path.join(d, ".keep"), (time.time() - 2 * 86400,) * 2)
        self.kw = {"attempts": {"hx:" + d: {"active": False, "signed": False, "terminal": ["FAIL/None"]}},
                   "latest": {}, "keep": []}
        self.run_job("--classes", "a", "--keep-expire-h", "168")
        self.assertTrue(os.path.isdir(d))

    def test_archive_pool_runs_units_in_parallel(self):
        import threading
        seen, lock, peak = [], threading.Lock(), [0]
        cur = [0]
        def work(u):
            with lock:
                cur[0] += 1
                peak[0] = max(peak[0], cur[0])
            time.sleep(0.05)
            with lock:
                cur[0] -= 1
            return u, True
        res = ac.run_pool(work, list(range(8)), 4)
        self.assertEqual(sorted(u for u, _ in res), list(range(8)))
        self.assertGreater(peak[0], 1)
        self.assertEqual(ac.run_pool(work, [1, 2], 1), [(1, True), (2, True)])


class TestAggressive(Base):
    """OWNER 11-12 aggressive mode: only live jobs, referenced trees, unarchived signed units and protected lists stay"""
    attempt = TestClasses.attempt

    def test_no_state_row_attempt_is_never_deleted(self):
        """FLEET-2 11-12 RUN-DIR LOSS (reverses the 11-12 aggressive rule): an attempt with no kit-wave state row is kept in
        EVERY mode; only a terminal / superseded row releases it (a queue path hold still lets a terminal aggressive attempt go)"""
        d = self.attempt("item_nr", 1)
        self.kw = {"attempts": {}, "latest": {}, "keep": []}
        self.qpaths = [d]
        self.run_job("--classes", "a")
        self.assertTrue(os.path.isdir(d))
        self.run_job("--classes", "a", "--aggressive")
        self.assertTrue(os.path.isdir(d), self.row(d))
        self.assertEqual(self.row(d)[4], "kit-wave unknown")
        self.kw = {"attempts": {"hx:" + d: {"active": False, "signed": False, "terminal": ["FAIL/None"]}}, "latest": {}, "keep": []}
        self.run_job("--classes", "a", "--aggressive")
        self.assertFalse(os.path.exists(d), self.row(d))     # a terminal row (with the queue path hold) still goes in aggressive

    def test_young_attempt_stays_for_grace_only(self):
        d = self.attempt("item_yg", 1)
        touch(os.path.join(d, "new.log"), mtime=time.time() - 3600)
        self.kw = {"attempts": {"hx:" + d: {"active": False, "signed": False, "terminal": ["FAIL/None"]}}, "latest": {}, "keep": []}
        self.run_job("--classes", "a", "--aggressive")
        self.assertTrue(os.path.isdir(d))
        self.assertEqual(self.row(d)[4], "lt2h")
        age_tree(d)
        self.run_job("--classes", "a", "--aggressive")
        self.assertFalse(os.path.exists(d))

    def test_active_and_kitwave_keep_attempts_stay(self):
        act = self.attempt("item_ac", 1)
        kp = self.attempt("item_kp", 1)
        self.kw = {"attempts": {"hx:" + act: {"active": True, "signed": False, "terminal": []}},
                   "latest": {}, "keep": ["hx:" + os.path.join(kp, "gen/item_kp_abc/run_kit.sh")]}
        self.run_job("--classes", "a", "--aggressive")
        self.assertTrue(os.path.isdir(act))
        self.assertTrue(os.path.isdir(kp))

    def test_class_d_prunes_lane_tree_but_keeps_protected_path(self):
        lane = os.path.join(self.root, "oldlane")
        keepdb = os.path.join(lane, "sub/results/d/base")
        touch(os.path.join(keepdb, "6_final.odb"))
        junk = os.path.join(lane, "sub/scratch/junk.bin")
        touch(junk)
        other = os.path.join(lane, "other/big.bin")
        touch(other)
        young = os.path.join(lane, "young/f.bin")
        touch(young, mtime=time.time())
        for q in (keepdb, junk, other):
            age_tree(os.path.dirname(q))
        age_tree(os.path.join(lane, "sub"))
        self.prot.append((keepdb, "test protected"))
        self.run_job("--classes", "d", "--aggressive", "--d-any-root")
        self.assertTrue(os.path.exists(os.path.join(keepdb, "6_final.odb")))
        self.assertFalse(os.path.exists(junk))
        self.assertFalse(os.path.exists(os.path.join(lane, "other")))
        self.assertTrue(os.path.exists(young))
        self.assertIn("PROTECTED/COUNTED HITS AT RECHECK: 0", self.out)

    def test_recent_src_copy_and_referenced_src_stay(self):
        lane = os.path.join(self.root, "lane9")
        fresh = os.path.join(lane, "src_fresh/tools/t.py")        # old mtimes, just landed (ctime now): kept by the ctime grace
        refd = os.path.join(lane, "src_used/tools/t.py")          # named by a live row's keep path: kept
        touch(fresh)
        touch(refd)
        age_tree(os.path.join(lane, "src_fresh"))
        age_tree(os.path.join(lane, "src_used"))
        self.kw = {"attempts": {}, "latest": {}, "keep": ["hx:" + os.path.join(lane, "src_used")]}
        self.run_job("--classes", "d", "--aggressive", "--d-any-root")
        self.assertTrue(os.path.exists(fresh))
        self.assertTrue(os.path.exists(refd))

    def test_class_d_skips_lane_with_running_process(self):
        """COORD 11-12: a lane whose files are the cwd or argv script of a running process is not pruned at all"""
        lane = os.path.join(self.root, "proto-lane")
        script = os.path.join(lane, "proto_die.sh")
        touch(script, 10)
        touch(os.path.join(lane, "scripts/x.sh"))
        touch(os.path.join(lane, "s81/y.bin"))
        age_tree(lane)
        other = os.path.join(self.root, "idle-lane/f.bin")
        touch(other)
        age_tree(os.path.dirname(other))
        p = subprocess.Popen(["sleep", "60"], cwd=lane)
        try:
            self.run_job("--classes", "d", "--aggressive", "--d-any-root")
        finally:
            p.kill()
            p.wait()
        self.assertTrue(os.path.exists(script))
        self.assertTrue(os.path.exists(os.path.join(lane, "scripts/x.sh")))
        self.assertTrue(os.path.exists(os.path.join(lane, "s81/y.bin")))
        self.assertFalse(os.path.exists(other))              # the idle lane still goes
        self.assertIn("live lane", self.row(lane)[4])

    def test_class_d_skips_lane_named_in_argv(self):
        lane = os.path.join(self.root, "argv-lane")
        script = os.path.join(lane, "run.sh")
        touch(script, 10)
        age_tree(lane)
        p = subprocess.Popen(["bash", "-c", "sleep 60; true", script])
        try:
            self.run_job("--classes", "d", "--aggressive", "--d-any-root")
        finally:
            p.kill()
            p.wait()
        self.assertTrue(os.path.exists(script))

    def test_class_d_off_without_aggressive_and_keeps_git_and_never_touch(self):
        lane = os.path.join(self.root, "gitlane")
        touch(os.path.join(lane, "wt/.git"), n=10)
        touch(os.path.join(lane, "wt/f.bin"))
        age_tree(os.path.join(lane, "wt"))
        junk = os.path.join(lane, "junk/f.bin")
        touch(junk)
        age_tree(os.path.dirname(junk))
        self.run_job("--classes", "d")
        self.assertTrue(os.path.exists(junk))                   # not aggressive: class d does nothing
        self.run_job("--classes", "d", "--aggressive", "--d-any-root")
        self.assertFalse(os.path.exists(junk))
        self.assertTrue(os.path.exists(os.path.join(lane, "wt/f.bin")))   # a git checkout is the worktree reaper's


class TestBindRefs(Base):
    """COORD 11-12: autoclean emptied die-hbm-92-su/ab, which only bind.f of live HBM rows named"""
    def test_bind_f_names_outside_dir_and_emergency_hold(self):
        # live row's bind dir holds bind.f naming an outside source dir
        bind = os.path.join(self.root, "wave-x/bind_p2")
        src = os.path.join(self.root, "srcowner/shared_srcs/p37su1_sources")
        touch(os.path.join(src, "a.sv"))
        touch(os.path.join(src, "b.sv"))
        with open(os.path.join(bind, "bind.f") if os.makedirs(bind, exist_ok=True) is None else "", "w") as f:
            f.write(f"{src}/a.sv\n{src}/b.sv\n")
        age_tree(bind)
        age_tree(os.path.join(self.root, "srcowner"))
        junk = os.path.join(self.root, "srcowner/old_scratch/x.bin")
        touch(junk)
        age_tree(os.path.dirname(junk))
        # emergency pattern dir: die-hbm-9/ab and a src_ tree, nothing names them
        ab = os.path.join(self.root, "die-hbm-9/ab/p37su9_sources/z.sv")
        srct = os.path.join(self.root, "lane7/src_abc/tools/t.py")
        touch(ab)
        touch(srct)
        other = os.path.join(self.root, "die-hbm-9/old/y.bin")
        touch(other)
        for q in (ab, srct, other):
            age_tree(os.path.dirname(q))
        age_tree(os.path.join(self.root, "die-hbm-9"))
        age_tree(os.path.join(self.root, "lane7"))
        self.kw = {"attempts": {}, "latest": {}, "keep": ["hx:" + bind]}
        saved = ac.CTIME_GRACE
        ac.CTIME_GRACE = False                      # test files are all created now; real src copies are judged by ctime too
        try:
            self.run_job("--classes", "d", "--aggressive", "--d-any-root")
        finally:
            ac.CTIME_GRACE = saved
        self.assertTrue(os.path.exists(os.path.join(src, "a.sv")), "bind.f named dir must stay")
        self.assertTrue(os.path.exists(os.path.join(src, "b.sv")))
        self.assertFalse(os.path.exists(junk), "unreferenced sibling goes")
        self.assertTrue(os.path.exists(ab), "die-hbm-*/ab emergency hold")
        self.assertFalse(os.path.exists(srct), "an unreferenced old src_* tree goes (COORD 11-12)")
        self.assertFalse(os.path.exists(other), "rest of the lane goes")
        self.assertIn("bind/filelist/manifest/json files parsed", self.out)


if __name__ == "__main__":
    unittest.main()

class TestFleetOpsREmergencyExemptions1212(Base):
    """FLEET-OPS-R 12-12 (COORD): same mechanism as TestBindRefs' die-hbm-92/ab case, for 2 more named lanes' live, confirmed-with-owner
    paths that the general no-lease-checking cleanup policy would otherwise be free to sweep."""
    def test_kv_area_varF_and_congfix_survive_an_aggressive_sweep(self):
        for sub in ("varF7/x.json", "varF8/y.json", "congestion_fix/z.json", "varCongFix/a.json"):
            touch(os.path.join(self.root, "KV-AREA/hgiland/c5land", sub))
        junk = os.path.join(self.root, "KV-AREA/hgiland/c5land/varF99/old.bin")   # a similarly-named but NOT exempt dir still goes
        touch(junk)
        age_tree(os.path.join(self.root, "KV-AREA"))
        self.kw = {"attempts": {}, "latest": {}, "keep": []}
        saved = ac.CTIME_GRACE
        ac.CTIME_GRACE = False
        try:
            self.run_job("--classes", "d", "--aggressive", "--d-any-root")
        finally:
            ac.CTIME_GRACE = saved
        for sub in ("varF7/x.json", "varF8/y.json", "congestion_fix/z.json", "varCongFix/a.json"):
            self.assertTrue(os.path.exists(os.path.join(self.root, "KV-AREA/hgiland/c5land", sub)), sub + " emergency hold")
        self.assertFalse(os.path.exists(junk), "a non-exempt sibling still goes")

    def test_die_s1_others_chainSb_tiles_and_ck_survive_an_aggressive_sweep(self):
        touch(os.path.join(self.root, "DIE-S1-OTHERS/t3sb/chainSb/tiles/t1_1/routed.odb"))
        touch(os.path.join(self.root, "DIE-S1-OTHERS/t3sb/chainSb/ck/ckpt_drt.odb"))
        junk = os.path.join(self.root, "DIE-S1-OTHERS/t3sb/chainSb/other/old.bin")   # a sibling outside tiles/ck still goes
        touch(junk)
        age_tree(os.path.join(self.root, "DIE-S1-OTHERS"))
        self.kw = {"attempts": {}, "latest": {}, "keep": []}
        saved = ac.CTIME_GRACE
        ac.CTIME_GRACE = False
        try:
            self.run_job("--classes", "d", "--aggressive", "--d-any-root")
        finally:
            ac.CTIME_GRACE = saved
        self.assertTrue(os.path.exists(os.path.join(self.root, "DIE-S1-OTHERS/t3sb/chainSb/tiles/t1_1/routed.odb")), "chainSb/tiles emergency hold")
        self.assertTrue(os.path.exists(os.path.join(self.root, "DIE-S1-OTHERS/t3sb/chainSb/ck/ckpt_drt.odb")), "chainSb/ck emergency hold")
        self.assertFalse(os.path.exists(junk), "a non-exempt sibling still goes")

    def test_die_qc_qc8r_whole_tree_survives_an_aggressive_sweep(self):
        touch(os.path.join(self.root, "DIE-QC/qc8r/tiles/t1_1/routed.odb"))
        touch(os.path.join(self.root, "DIE-QC/qc8r/swap_ledger.tsv"))
        touch(os.path.join(self.root, "DIE-QC/qc8r/kit/tree.json"))
        junk = os.path.join(self.root, "DIE-QC/other_lane_dir/old.bin")   # a sibling outside qc8r still goes
        touch(junk)
        age_tree(os.path.join(self.root, "DIE-QC"))
        self.kw = {"attempts": {}, "latest": {}, "keep": []}
        saved = ac.CTIME_GRACE
        ac.CTIME_GRACE = False
        try:
            self.run_job("--classes", "d", "--aggressive", "--d-any-root")
        finally:
            ac.CTIME_GRACE = saved
        self.assertTrue(os.path.exists(os.path.join(self.root, "DIE-QC/qc8r/tiles/t1_1/routed.odb")), "qc8r/tiles emergency hold")
        self.assertTrue(os.path.exists(os.path.join(self.root, "DIE-QC/qc8r/swap_ledger.tsv")), "qc8r/swap_ledger.tsv emergency hold")
        self.assertTrue(os.path.exists(os.path.join(self.root, "DIE-QC/qc8r/kit/tree.json")), "qc8r/kit emergency hold")
        self.assertFalse(os.path.exists(junk), "a non-exempt sibling lane dir still goes")
