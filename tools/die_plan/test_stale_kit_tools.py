"""STALE-KIT-TOOL: a stale kit-local tool copy warns (default warn only); a current one is silent; replacement only with the explicit opt-in, atomic,
old file kept as .stale-<date>; the run_kit.sh block runs it as an advisory that never stops the run."""
import os
import re
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stale_kit_tools as S  # noqa: E402

NEW = b"#!/bin/bash\n# rt version with the GRT-0116 retry\n" + b"x" * 400 + b"\n"
OLD = b"#!/bin/bash\n# 11-12 version\n"


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.ref = Path(self.tmp.name) / "ref"
        self.kit = Path(self.tmp.name) / "kit"
        self.ref.mkdir()
        self.kit.mkdir()
        (self.ref / "grt183_make.sh").write_bytes(NEW)
        (self.ref / "failfast_rules.py").write_bytes(b"print(1)\n")
        self.env = {"OT_STALE_KIT_REF": str(self.ref)}

    def run_check(self, env=None):
        lines = []
        rc = S.check([str(self.kit)], env=dict(self.env, **(env or {})), out=lines.append)
        return rc, lines


class AbcScript(Base):
    def setUp(self):
        super().setUp()
        self.script = self.kit / "abc_kit.script"
        self.cfg = self.kit / "config.mk"
        template = (HERE.parents[1] / "physical/common_flow/abc_kit.script").read_text()
        (self.ref / self.script.name).write_text(template)
        self.expected = "".join(line for line in template.splitlines(True)
                                if not line.lstrip().startswith("#")).replace("@D@", "575.5")
        self.config = "export OT_ABC_RECIPE = kit\nexport OT_ABC_TARGET_PS = 575.5\n"
        self.cfg.write_text(self.config)

    def test_generated_and_changed(self):
        self.script.write_text(self.expected)
        self.assertEqual(self.run_check(), (0, []))
        bad = self.expected.replace("-D 575.5", "-D 400")
        self.script.write_text(bad)
        self.assertEqual(len(self.run_check()[1]), 1)
        self.assertEqual(self.script.read_text(), bad)
        self.run_check({"OT_STALE_KIT_TOOLS": "replace"})
        self.assertEqual(self.script.read_text(), self.expected)
        self.assertEqual(next(self.kit.glob("*.stale-*")).read_text(), bad)

    def test_unresolved_never_installs_template(self):
        self.script.write_bytes(OLD)
        for cfg in ("ifeq (1,0)\n" + self.config + "endif\n",
                    "define inactive\n" + self.config + "endef\n",
                    "a = b " + chr(92) + "\n" + self.config,
                    self.config + "include other.mk\n",
                    self.config + "a := $(eval foo)\n",
                    self.config.replace("575.5", "0575.5"), "", self.config * 2, self.config.replace("kit", "stock"),
                    self.config.replace("575.5", "0"), self.config.replace("575.5", "$(X)")):
            self.cfg.write_text(cfg)
            self.assertTrue(self.run_check({"OT_STALE_KIT_TOOLS": "replace"})[1])
            self.assertEqual(self.script.read_bytes(), OLD)
        self.cfg.unlink()
        self.cfg.symlink_to(self.ref / self.script.name)
        self.run_check({"OT_STALE_KIT_TOOLS": "replace"})
        self.assertEqual(self.script.read_bytes(), OLD)
        self.assertFalse(list(self.kit.glob("*.stale-*")))


class Warn(Base):
    def test_a_stale_copy_warns_with_both_md5s_and_sizes_and_changes_nothing(self):
        (self.kit / "grt183_make.sh").write_bytes(OLD)
        rc, lines = self.run_check()
        self.assertEqual(rc, 0)
        self.assertEqual(len(lines), 1)
        self.assertRegex(lines[0], r"^STALE-KIT-TOOL grt183_make.sh md5 [0-9a-f]{32} != rt [0-9a-f]{32} \(kit %d B, rt %d B\)" % (len(OLD), len(NEW)))
        self.assertEqual((self.kit / "grt183_make.sh").read_bytes(), OLD)
        self.assertEqual(sorted(p.name for p in self.kit.iterdir()), ["grt183_make.sh"])

    def test_a_stale_kit_resume_copy_warns_and_is_never_replaced(self):
        rr = self.ref / "rt_kit_resume.py"
        rr.write_bytes(NEW)
        (self.kit / "kit_resume.py").write_bytes(OLD)
        rc, lines = self.run_check({"OT_STALE_KIT_RESUME_REF": str(rr)})
        self.assertEqual(rc, 0)
        self.assertEqual(len(lines), 1)
        self.assertRegex(lines[0], r"^STALE-KIT-TOOL kit_resume.py md5 [0-9a-f]{32} != rt [0-9a-f]{32}")
        rc, lines = self.run_check({"OT_STALE_KIT_RESUME_REF": str(rr), "OT_STALE_KIT_TOOLS": "replace"})
        self.assertTrue(any("NOT replaced: warn only" in x for x in lines))
        self.assertEqual((self.kit / "kit_resume.py").read_bytes(), OLD)
        (self.kit / "kit_resume.py").write_bytes(NEW)
        self.assertEqual(self.run_check({"OT_STALE_KIT_RESUME_REF": str(rr)}), (0, []))
        (self.kit / "kit_resume.py").write_bytes(OLD)
        self.assertEqual(self.run_check(), (0, []))          # no resume reference named and OT_STALE_KIT_REF set: kit_resume.py is not compared

    def test_default_resume_reference_is_the_autopilot_copy_and_the_line_says_differs(self):
        self.assertEqual(S.resume_reference({}), HERE.parent / "autopilot" / "kit_resume.py")
        self.assertIsNone(S.resume_reference({"OT_STALE_KIT_REF": "/x"}))
        rr = self.ref / "rt_kit_resume.py"
        rr.write_bytes(NEW)
        (self.kit / "kit_resume.py").write_bytes(OLD)
        rc, lines = self.run_check({"OT_STALE_KIT_RESUME_REF": str(rr)})
        self.assertIn("differs from rt; the kit copy may be newer", lines[0])
        (self.kit / "grt183_make.sh").write_bytes(OLD)
        self.assertNotIn("may be newer", [x for x in self.run_check()[1] if "grt183" in x][0])

    def test_a_current_copy_is_silent(self):
        (self.kit / "grt183_make.sh").write_bytes(NEW)
        (self.kit / "failfast_rules.py").write_bytes(b"print(1)\n")
        self.assertEqual(self.run_check(), (0, []))

    def test_a_kit_only_file_is_never_reported(self):
        (self.kit / "my_private_tool.sh").write_bytes(b"x")
        (self.kit / "config.mk").write_bytes(b"x")
        self.assertEqual(self.run_check(), (0, []))

    def test_missing_reference_is_said_not_silently_clean(self):
        rc, lines = self.run_check({"OT_STALE_KIT_REF": str(Path(self.tmp.name) / "nope")})
        self.assertEqual(rc, 0)
        self.assertIn("not checked", lines[0])

    def test_only_names_limits_the_report(self):
        (self.kit / "grt183_make.sh").write_bytes(OLD)
        (self.kit / "failfast_rules.py").write_bytes(b"print(2)\n")
        _, lines = self.run_check({"OT_STALE_KIT_TOOLS_ONLY": "failfast_rules.py"})
        self.assertEqual(len(lines), 1)
        self.assertIn("failfast_rules.py", lines[0])


class Replace(Base):
    def test_default_and_other_words_never_replace(self):
        (self.kit / "grt183_make.sh").write_bytes(OLD)
        for v in ("", "1", "yes", "REPLACE", "replace "):
            self.run_check({"OT_STALE_KIT_TOOLS": v})
            self.assertEqual((self.kit / "grt183_make.sh").read_bytes(), OLD, v)
        self.assertEqual(sorted(p.name for p in self.kit.iterdir()), ["grt183_make.sh"])

    def test_opt_in_replaces_atomically_and_keeps_the_old_copy(self):
        f = self.kit / "grt183_make.sh"
        f.write_bytes(OLD)
        os.chmod(f, 0o750)
        rc, lines = self.run_check({"OT_STALE_KIT_TOOLS": "replace"})
        self.assertEqual(rc, 0)
        self.assertEqual(f.read_bytes(), NEW)
        self.assertEqual(f.stat().st_mode & 0o777, 0o750)
        kept = list(self.kit.glob("grt183_make.sh.stale-*"))
        self.assertEqual(len(kept), 1)
        self.assertRegex(kept[0].name, r"^grt183_make\.sh\.stale-\d{8}$")
        self.assertEqual(kept[0].read_bytes(), OLD)
        self.assertEqual([p.name for p in self.kit.iterdir() if p.name.startswith(".")], [])      # no temporary left behind
        self.assertTrue(any("REPLACED" in x for x in lines))
        self.assertEqual(self.run_check({"OT_STALE_KIT_TOOLS": "replace"})[1], [])               # now current: silent, nothing more kept
        self.assertEqual(len(list(self.kit.glob("grt183_make.sh.stale-*"))), 1)

    def test_a_second_stale_copy_the_same_day_does_not_overwrite_the_kept_one(self):
        f = self.kit / "grt183_make.sh"
        f.write_bytes(OLD)
        S.replace_atomic(self.kit, self.ref, "grt183_make.sh", now=time.localtime(1797000000))
        f.write_bytes(b"older still\n")
        S.replace_atomic(self.kit, self.ref, "grt183_make.sh", now=time.localtime(1797000000))
        kept = sorted(p.name for p in self.kit.glob("grt183_make.sh.stale-*"))
        self.assertEqual(len(kept), 2)
        self.assertEqual(sorted(p.read_bytes() for p in self.kit.glob("grt183_make.sh.stale-*")), sorted([OLD, b"older still\n"]))

    def test_a_failure_before_the_swap_leaves_the_kit_file_untouched(self):
        f = self.kit / "grt183_make.sh"
        f.write_bytes(OLD)
        with self.assertRaises(OSError):
            S.replace_atomic(self.kit, Path(self.tmp.name) / "no-such-ref", "grt183_make.sh")
        self.assertEqual(f.read_bytes(), OLD)
        self.assertEqual([p.name for p in self.kit.iterdir()], ["grt183_make.sh"])


class RunKitBlock(Base):
    """the exact shell block in gen_phys.py's run_kit.sh template, run in bash: advisory, never stops the run"""

    @staticmethod
    def block():
        text = (HERE / "gen_phys.py").read_text()
        m = re.search(r"(# STALE-KIT-TOOL \(FLEET-FIX 12-17.*?)# KWRS-END\n", text, re.S)
        assert m, "STALE-KIT-TOOL block missing from the run_kit.sh template"
        return m.group(1)

    def run_block(self, extra_env=None, tools_has_checker=True, goal="place"):
        rt_tools = Path(self.tmp.name) / "rt_tools"
        (rt_tools / "die_plan").mkdir(parents=True, exist_ok=True)
        if tools_has_checker:
            (rt_tools / "die_plan" / "stale_kit_tools.py").write_text((HERE / "stale_kit_tools.py").read_text())
        script = 'K="%s"; GOAL=%s\n%s\necho CONTINUED\n' % (self.kit, goal, self.block())
        env = dict(os.environ, OT_RT_TOOLS=str(rt_tools), OT_STALE_KIT_REF=str(self.ref), **(extra_env or {}))
        env.pop("OT_STALE_KIT_TOOLS", None) if not extra_env or "OT_STALE_KIT_TOOLS" not in extra_env else None
        return subprocess.run(["bash", "-c", script], capture_output=True, text=True, env=env)

    def test_stale_kit_prints_a_stage1_advisory_and_the_run_continues(self):
        (self.kit / "grt183_make.sh").write_bytes(OLD)
        r = self.run_block()
        self.assertEqual(r.returncode, 0)
        self.assertIn("CONTINUED", r.stdout)
        self.assertRegex(r.stderr, r"STAGE1-ADVISORY STALE-KIT-TOOL grt183_make.sh md5 [0-9a-f]{32} != rt [0-9a-f]{32}")
        self.assertEqual((self.kit / "grt183_make.sh").read_bytes(), OLD)

    def test_current_kit_is_silent(self):
        (self.kit / "grt183_make.sh").write_bytes(NEW)
        r = self.run_block()
        self.assertEqual((r.returncode, r.stderr), (0, ""))
        self.assertIn("CONTINUED", r.stdout)

    def test_synth_goal_and_missing_checker_are_silent(self):
        (self.kit / "grt183_make.sh").write_bytes(OLD)
        r = self.run_block(tools_has_checker=False)
        self.assertEqual((r.returncode, r.stderr), (0, ""))
        self.assertIn("CONTINUED", r.stdout)
        r = self.run_block(goal="synth")                       # a synth-only run places nothing: no GRT, no advisory
        self.assertEqual((r.returncode, r.stderr), (0, ""))
        self.assertIn("CONTINUED", r.stdout)

    def test_run_hook_never_replaces_preflighted_inputs(self):
        (self.kit / "grt183_make.sh").write_bytes(OLD)
        r = self.run_block({"OT_STALE_KIT_TOOLS": "replace"})
        self.assertEqual(r.returncode, 0)
        self.assertIn("STAGE1-ADVISORY", r.stderr)
        self.assertEqual((self.kit / "grt183_make.sh").read_bytes(), OLD)
        self.assertFalse(list(self.kit.glob("*.stale-*")))

    def test_no_unrelated_hash_or_fifo_read(self):
        from unittest.mock import patch
        (self.kit / "6_final.odb").write_bytes(OLD)
        (self.kit / "pipe").write_bytes(OLD)
        os.mkfifo(self.ref / "pipe")
        with patch.object(S, "md5", side_effect=AssertionError("unexpected hash")):
            self.assertEqual(S.stale_tools(self.kit, self.ref), [])

    def test_standalone_respects_stage_parent_and_unrelated_staging_file(self):
        f = self.kit / "grt183_make.sh"
        f.write_bytes(OLD)
        tmp = self.kit / (".grt183_make.sh.stalekit.%d" % os.getpid())
        tmp.write_bytes(b"unrelated")
        opt = {"OT_STALE_KIT_TOOLS": "replace"}
        self.run_check(dict(opt, OT_STAGE="2"))
        self.assertEqual(f.read_bytes(), OLD)
        stage = self.kit / "stage"
        stage.write_text("3")
        self.run_check(opt)
        self.assertEqual(f.read_bytes(), OLD)
        stage.write_text("1")
        parent = self.kit / "signed_parent_source.json"
        parent.write_text("{}")
        self.run_check(opt)
        self.assertEqual(f.read_bytes(), OLD)
        parent.unlink()
        self.run_check(opt)
        self.assertEqual(f.read_bytes(), NEW)
        self.assertEqual(tmp.read_bytes(), b"unrelated")



class FollowUp170(Base):
    """PR-REVIEW-170 round 2: silent-clean paths and unpinned guards"""
    def test_an_empty_reference_dir_is_not_silently_clean(self):
        for f in list(self.ref.iterdir()):
            f.unlink()
        (self.kit / "grt183_make.sh").write_bytes(OLD)
        rc, lines = self.run_check()
        self.assertEqual(rc, 0)
        self.assertEqual(len(lines), 1)
        self.assertIn("is empty or unreadable", lines[0])

    def test_empty_common_flow_still_checks_separate_resume_reference(self):
        for f in self.ref.iterdir():
            f.unlink()
        rr = self.ref.parent / "kit_resume.py"
        rr.write_bytes(NEW)
        (self.kit / "kit_resume.py").write_bytes(OLD)
        rc, lines = self.run_check({"OT_STALE_KIT_RESUME_REF": str(rr)})
        self.assertEqual(rc, 0)
        self.assertEqual(len(lines), 2)
        self.assertIn("is empty or unreadable", lines[0])
        self.assertIn("kit_resume.py md5", lines[1])

    def test_a_nonexistent_kit_path_says_so(self):
        lines = []
        S.check([str(self.kit / "nope"), str(self.kit)], env=self.env, out=lines.append)
        self.assertEqual(len(lines), 1)
        self.assertIn("is not a directory", lines[0])

    def test_a_kit_symlink_to_a_stale_file_is_not_compared(self):
        other = Path(self.tmp.name) / "other.sh"
        other.write_bytes(OLD)
        os.symlink(other, self.kit / "grt183_make.sh")
        self.assertEqual(self.run_check(), (0, []))

    def test_a_reference_symlink_is_not_compared(self):
        (self.ref / "grt183_make.sh").unlink()
        real = Path(self.tmp.name) / "real.sh"
        real.write_bytes(NEW)
        os.symlink(real, self.ref / "grt183_make.sh")
        (self.kit / "grt183_make.sh").write_bytes(OLD)
        self.assertEqual(self.run_check(), (0, []))

    def test_a_link_failure_leaves_the_kit_file_and_no_temp_file(self):
        (self.kit / "grt183_make.sh").write_bytes(OLD)
        orig = os.link
        os.link = lambda *a, **k: (_ for _ in ()).throw(OSError("link refused"))
        try:
            with self.assertRaises(OSError):
                S.replace_atomic(self.kit, self.ref, "grt183_make.sh")
        finally:
            os.link = orig
        self.assertEqual((self.kit / "grt183_make.sh").read_bytes(), OLD)
        self.assertEqual([p.name for p in self.kit.iterdir()], ["grt183_make.sh"])

    def test_a_replace_failure_keeps_the_old_file_and_removes_the_temp_file(self):
        (self.kit / "grt183_make.sh").write_bytes(OLD)
        orig = os.replace
        os.replace = lambda *a, **k: (_ for _ in ()).throw(OSError("replace refused"))
        try:
            with self.assertRaises(OSError):
                S.replace_atomic(self.kit, self.ref, "grt183_make.sh")
        finally:
            os.replace = orig
        self.assertEqual((self.kit / "grt183_make.sh").read_bytes(), OLD)
        names = sorted(p.name for p in self.kit.iterdir())
        self.assertEqual(len([n for n in names if n.startswith(".grt183_make.sh.stalekit.")]), 0, names)

    def test_check_reports_a_failed_replace_and_does_not_stop(self):
        (self.kit / "grt183_make.sh").write_bytes(OLD)
        (self.kit / "stage").write_text("1\n")
        orig = os.replace
        os.replace = lambda *a, **k: (_ for _ in ()).throw(OSError("replace refused"))
        try:
            rc, lines = self.run_check({"OT_STALE_KIT_TOOLS": "replace"})
        finally:
            os.replace = orig
        self.assertEqual(rc, 0)
        self.assertTrue(any("NOT replaced: OSError" in l for l in lines), lines)

if __name__ == "__main__":
    unittest.main()
