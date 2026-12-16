#!/usr/bin/env python3
"""CLK-REBAL adapter test: writes the SINKLAT files, chains the existing post-CTS hook, patches the balancer, never writes through a hardlink."""
import importlib.util, json, os, shutil, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clk_rebal_adapt as A
REF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "clk_rebal_ref")
_S = importlib.util.spec_from_file_location(
    "stage1_fast", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "autopilot", "stage1_fast.py"))
S1F = importlib.util.module_from_spec(_S); _S.loader.exec_module(S1F)

class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(); src = os.path.join(self.d, "src"); os.makedirs(src)
        ref = open(REF + "/subtree_balance.tcl").read().splitlines(True)
        i = [n for n, l in enumerate(ref) if 'string match "sinklat_*"' in l][0]
        open(src + "/subtree_balance.tcl", "w").write("".join(ref[:i] + ref[i + 7:]))   # a kit balancer without the hunk
        open(src + "/config.mk", "w").write("export DESIGN_NAME = x\nexport POST_CTS_TCL = /work/cts_post.tcl\n")
        self.K = os.path.join(self.d, "k"); shutil.copytree(src, self.K, copy_function=os.link)   # hardlink copy like the adapter's cp -al
        self.src = src
        self.g = os.path.join(self.d, "g.json")
        json.dump([{"name": "rb60", "delay_ps": 60.0, "tol_ps": 6.0, "corner": "ff", "sinks": "^(a)$"}], open(self.g, "w"))
    def tearDown(self): shutil.rmtree(self.d)
    def test_writes_and_chains(self):
        prev = A.adapt(self.K, self.g, REF)
        self.assertEqual(prev, "/work/cts_post.tcl")
        self.assertIn("rb60\t60\t6\tff\tsinks\t^(a)$", open(self.K + "/sink_latency.txt").read())
        hook = open(self.K + "/post_cts_sinklat.tcl").read()
        self.assertLess(hook.index("source {/work/cts_post.tcl}"), hook.index("source /work/sink_latency.tcl"))
        cfg = open(self.K + "/config.mk").read()
        self.assertIn("override export POST_CTS_TCL = /work/post_cts_sinklat.tcl", cfg); self.assertIn("OT_SINKLAT_FILE", cfg)
        bal = open(self.K + "/subtree_balance.tcl").read()
        self.assertIn("sinklat_*", bal)
        # subtree_balance.tcl is an OPTIONAL stage-1 step for stage1_fast.py and the rebalance is not: without the
        # marker the guard at the top of the file skips the rebalance too and the run reports the baseline as a result
        self.assertLess(bal.index("STAGE1-MANDATORY TOOL-SINKLAT"), bal.index('string match "sinklat_*"'))
        self.assertEqual(S1F.mandatory_steps("subtree_balance.tcl", bal),
                         ["TOOL-SINKLAT: CLK-REBAL sink-latency rebalance (never skipped in stage 1)"])
        self.assertTrue(os.path.getsize(self.K + "/sink_latency.tcl") > 1000)
    def test_mark_is_written_when_the_hunk_is_already_there(self):
        '''a re-run, or a kit adapted before the mark existed, must still get the mark: without it stage1_fast
        guards the top of subtree_balance.tcl and the rebalance is skipped while the run reports a baseline'''
        A.adapt(self.K, self.g, REF)
        bal = open(self.K + "/subtree_balance.tcl").read().replace(A.MARK, "")       # as a pre-mark kit looks
        open(self.K + "/subtree_balance.tcl", "w").write(bal)
        self.assertEqual(S1F.mandatory_steps("subtree_balance.tcl", bal), [])
        # a pre-mark kit is covered by its config alone (the stock balancer's own sinklat_* lines mark nothing)
        self.assertEqual(S1F.config_mandatory(self.K, "subtree_balance.tcl"),
                         ["CLK-REBAL sink-latency rebalance (TOOL-SINKLAT) (config OT_SINKLAT_FILE)"])
        mtime = os.stat(self.K + "/subtree_balance.tcl").st_mtime_ns
        A.adapt(self.K, self.g, REF)
        self.assertEqual(os.stat(self.K + "/subtree_balance.tcl").st_mtime_ns, mtime)   # a comment keeps the checkpoint
        again = open(self.K + "/subtree_balance.tcl").read()
        self.assertEqual(again.count(A.MARK), 1)
        self.assertEqual(again.count('string match "sinklat_*"'), bal.count('string match "sinklat_*"'))
        self.assertLess(again.index("STAGE1-MANDATORY"), again.index('string match "sinklat_*"'))

    def test_source_kit_untouched(self):
        A.adapt(self.K, self.g, REF)
        self.assertNotIn("sinklat", open(self.src + "/config.mk").read().lower())
        self.assertNotIn("sinklat_*", open(self.src + "/subtree_balance.tcl").read())
    def test_failing_control_no_anchor(self):
        open(self.K + "/subtree_balance.tcl.x", "w").write("")
        os.replace(self.K + "/subtree_balance.tcl.x", self.K + "/subtree_balance.tcl")      # an unrelated balancer: the patch must refuse, not guess
        with self.assertRaises(AssertionError): A.adapt(self.K, self.g, REF)

if __name__ == "__main__": unittest.main()
