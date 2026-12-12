import os, shutil, subprocess, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIXTURE_HOLD = ("# test fixture hold list (decoupled from the live stage2_hold.txt, which reflects today's owner decision, not the mechanism)\n"
                "HOLD ot_s81sl_|/s81/|/col_h[0-9]|S81-|dsdv|serdes__|LEAF-REFUSED|CODEX3-HICHAIN|ATTEND/svc\n"
                "HOLD kv3_|qwen_kvsys|/KV-|PLACE-KV|PC-REBUILD|KV-PVPC|KV-AREA|KV-DISPATCH\n"
                "KEEP qwen_compute|s81_head|/hd_|HEAD|QC-|/qc[0-9a-z]*/|sle_s|slw_s|cb[fnx]_|cl19|SIGN-QC\n")


class Stage2QueueHold(unittest.TestCase):
    def run_q(self, kit_rel, hold_text=FIXTURE_HOLD):
        d = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d, True)
        tools = d / "tools"
        tools.mkdir()
        shutil.copy(HERE / "stage2_queue.sh", tools / "stage2_queue.sh")
        if hold_text is not None:
            (tools / "stage2_hold.txt").write_text(hold_text)
        kit = d / kit_rel
        kit.mkdir(parents=True)
        env = dict(os.environ, OT_S2Q_SCOPED="1", OT_S2Q_SG="1", OT_STAGE2_POLL_S="1")
        r = subprocess.run(["bash", str(tools / "stage2_queue.sh"), str(kit)], capture_output=True, text=True, env=env, timeout=60)
        return r

    def test_s81_and_kv_kits_are_held_and_exit_zero(self):
        """mechanism test, against a FIXTURE hold file (independent of whatever today's live stage2_hold.txt says)"""
        for rel in ("PLACE-S81-LEAF/a37/ot_s81sl_leaf__t37/kit", "x/qwen_kvsys/kv3_pc_v1__cl7f/gen", "AUTO-CLOSE/snap/col_h9_r0_p2__t1__cl9f"):
            r = self.run_q(rel)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("HELD by", r.stdout, rel)

    def test_head_and_qc_kits_are_never_held(self):
        for rel in ("kw43/runs/qwen_compute/kit-wave/sle_st_a_v1__cl1/gen", "HEAD-FIX/clkspot/hd_host_e/kit", "AUTO-CLOSE/qc1d/sle_stm_v1__clbe/kit",
                    "kw43/runs/s81_head/kit/head_x"):
            r = self.run_q(rel)
            self.assertNotIn("HELD by", r.stdout, rel)   # goes on to 'no routed database' (exit 2) in the empty test kit
            self.assertEqual(r.returncode, 2, rel + r.stdout + r.stderr)

    def test_without_the_hold_file_nothing_is_held(self):
        d = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, d, True)
        shutil.copy(HERE / "stage2_queue.sh", d / "stage2_queue.sh")
        kit = d / "x/ot_s81sl_leaf__t1/kit"
        kit.mkdir(parents=True)
        r = subprocess.run(["bash", str(d / "stage2_queue.sh"), str(kit)], capture_output=True, text=True,
                           env=dict(os.environ, OT_S2Q_SCOPED="1", OT_S2Q_SG="1"), timeout=60)
        self.assertNotIn("HELD by", r.stdout)

    def test_live_hold_file_has_no_active_HOLD_lines(self):
        """FLEET-OPS-R 12-12: owner released the 12-12 04:05 stage-2 stop -- the live stage2_hold.txt must carry
        no active 'HOLD ' line (S81/KV admission open again); regression guard against a stale re-hold creeping back."""
        text = (HERE / "stage2_hold.txt").read_text()
        holds = [ln for ln in text.splitlines() if ln.startswith("HOLD ")]
        self.assertEqual(holds, [], "stage2_hold.txt still has an active HOLD line: %r" % holds)


if __name__ == "__main__":
    unittest.main()
