#!/usr/bin/env python3
"""tests for VIS-REOWN agg.py merge_rows / vq_pending (COORD 11-25 06:5x: one tag per type+stage, idempotent)"""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import agg

HDR = "die\ttype\tfamily\tvis_lane\trender_paths\tverdict\tcause_class\tstructural_row\trow_status\tupdated\tstage"
def row(die, ty, verdict="old note", stage="-"):
    return "\t".join([die, ty, ty.split("__")[0], "VIS", "-", verdict, "-", "-", "PROBE-THROUGH", "x", stage])
def vq(t, ty, die, cp, status, kit):
    return [str(t), ty, die, cp, "h:/r", status, "OWN", kit, "LOG"]

class T(unittest.TestCase):
    def setUp(self):
        self.lines = ["# c", HDR, row("S81", "slice_station__t42"), row("KV", "kv3_pv_v3n", stage="PLACE"), row("HEAD", "hd_lep0N")]
        self.vqr = [vq(100, "slice_station__t42__cl4bd", "S81", "PLACE-GP", "RENDERED", "/k/a"),
                    vq(200, "slice_station__t42__cl4bd", "S81", "PLACE-GP", "SMELL-MINOR", "/k/a"),
                    vq(300, "slice_station__t42__cl4bd", "S81", "PLACE-GP", "VERDICT-SMELL-STRUCTURAL", "/k/a/"),
                    vq(300, "slice_station__t42__cl4bd", "S81", "GRT", "FIX-STRUCTURAL", "/k/a"),
                    vq(150, "kv3-pv-v3n-grt", "KV", "PLACE-GP", "SMELL-CONFIRMED", "/k/b"),
                    vq(160, "kv3_pv_v3n", "KV", "PLACE-GP", "SMELL-CONFIRMED", "/k/c"),
                    vq(170, "x", "KV", "PLACE-GP", "RENDERED", "/k/d")]
        self.fp = [dict(die="HEAD", type="hd_lep0N", fails=["taps"], warns=[], visual="PENDING", basis="", src="FP-HEAD.tsv")]

    def test_one_tag_per_stage_merged(self):
        out, n, _ = agg.merge_rows(self.lines, self.fp, self.vqr)
        f = out[2].split("\t")
        self.assertEqual(f[5].count("[VIS-QUEUE GP"), 1)
        self.assertIn("[VIS-QUEUE GP VERDICT-SMELL-STRUCTURAL+SMELL-MINOR]", f[5])     # newest first, both kept
        self.assertIn("[VIS-QUEUE GRT FIX-STRUCTURAL]", f[5])
        self.assertEqual(f[10], "GRT")
        kv = out[3].split("\t")
        self.assertEqual(kv[5].count("SMELL-CONFIRMED"), 1)                           # two rows, same verdict -> deduped
        self.assertEqual(kv[10], "PLACE")                                            # GP < PLACE: never lowered
        self.assertTrue(out[4].split("\t")[5].startswith("[FP-HEAD.tsv plan-check FAIL taps; visual PENDING]"))
        self.assertTrue(out[2].split("\t")[5].endswith("old note"))

    def test_idempotent(self):
        out, n, _ = agg.merge_rows(self.lines, self.fp, self.vqr)
        self.assertEqual(n, 3)
        out2, n2, _ = agg.merge_rows(out, self.fp, self.vqr)
        self.assertEqual((out2, n2), (out, 0))

    def test_stage_never_lowered(self):
        lines = list(self.lines); lines[3] = row("KV", "kv3_pv_v3n", stage="ROUTE")
        out, _, _ = agg.merge_rows(lines, [], self.vqr)
        self.assertEqual(out[3].split("\t")[10], "ROUTE")

    def test_pending_resolved_by_verdict_row(self):
        pend = agg.vq_pending(self.vqr, 4000)
        self.assertEqual([q[7] for q, age in pend], ["/k/d"])                         # /k/a RENDERED has verdict rows (trailing / ignored)
        self.assertEqual(pend[0][1], 3830)

    def test_map_kit_names_to_types(self):
        lines = ["# c", HDR, row("QC", "sle_fw_v2__cl69f5e854"), row("QC", "sle_st_b_v1__pv0e7b1dcc"),
                 row("S81", "col_h9_r2__t1__cl774acf45__pve3ab90e7"), row("S81", "col_h9_r2__t1__clb8d86cd5__pv6a2b031b"),
                 row("S81", "slice_station"), row("KV", "kv3_pc_v1__cl4ea58a5c")]
        def q(ty, die, render, kit, text):
            return ["1", ty, die, "GRT", "h:" + render, "VERDICT-SMELL-MINOR", "O", kit, "REVIEWED: " + text]
        idx, base = agg.build_index(lines)
        cases = [(q("fw", "?", "/x/QC-DRT-LAYERS/fw/vis_review/grt-1", "/x/QC-DRT-LAYERS/fw", "copy of sle_fw_v2 GRT db"), 2, False),
                 (q("work", "?", "/s/ot-jobs/sle_st_b_v1__pvc5a85fd4__pv38472fb8-route-dear-crayfish-1-2/work/vis_review/p", "/s/ot-jobs/x/work", "x"), 3, False),
                 (q("col_h9_r2__t1__cl774acf45__pv11b6518d", "S81", "/k/gen/col_h9_r2__t1__cl774acf45__pv11b6518d/vis_review/a", "/k", ""), 4, False),
                 (q("s81_8d52eab84_1125_043031_915440", "S81", "/c/runs/s81_8d52eab84_1125_043031_915440/gen/slice_station__t12/vis_review/p", "/c", ""), 6, True),
                 (q("kv3_pc_v1__cl4ea58a5c", "KV", "/k/gen/kv3_pc_v1__cl4ea58a5c__r828e1c2a5/vis_review/a", "/k/kv3_pc_v1__cl4ea58a5c__r828e1c2a5_1125004944", ""), 7, True)]
        for qq, want, exact in cases:
            hit, ex, _ = agg.vq_map(lines, idx, base, qq)
            self.assertEqual((hit, ex), ([want], exact), qq[1])
        out, _, m = agg.merge_rows(lines, [], [c[0] for c in cases])
        self.assertEqual(m, 5)
        self.assertIn("@col_h9_r2__t1__cl774acf45__pv11b6518d", out[4].split("\t")[5])

    def test_missing_type_row_added_once(self):
        vqr = [["1", "eco_20261125_082653_3900765", "QC", "GRT", "h:/k/gen/slw_hc2__cla3497502__cl16607c7a/eco_1/i1/vis_review/g", "FIX-STRUCTURAL", "O", "/k", "R"],
               ["2", "hd_serdes", "HEAD", "PLACE-GP", "h:/k/gen/hd_serdes/vis_review/g", "SMELL-MINOR", "O", "/k2", "R"],
               ["3", "hd_serdes", "HEAD", "PLACE-GP", "h:/k/gen/hd_serdes/vis_review/g", "RENDERED", "O", "/k2", "LOG"]]
        add = agg.missing_rows(self.lines, vqr, "11-25 08:10")
        self.assertEqual(sorted(a.split("\t")[1] for a in add), ["hd_serdes", "slw_hc2"])
        self.assertTrue(all(a.split("\t")[8] == "PROBE-THROUGH" and len(a.split("\t")) == 11 for a in add))
        out, _, m = agg.merge_rows(self.lines + add, [], vqr)
        self.assertEqual(m, 2)
        self.assertEqual(agg.missing_rows(out, vqr, "x"), [])

    def test_stale_tag_removed(self):
        lines = list(self.lines); lines[4] = row("HEAD", "hd_lep0N", verdict="[VIS-QUEUE GP SMELL-MINOR] note")
        out, n, _ = agg.merge_rows(lines, [], [])
        self.assertEqual(out[4].split("\t")[5], "note")
        self.assertEqual(agg.merge_rows(out, [], [])[1], 0)

    def test_owner_lists_reown_coord(self):
        vqr = [["0", "hd_serdes", "HEAD", "PLACE-GP", "h:/k/gen/hd_serdes/vis_review/g", "RENDERED", "COORD", "/k1", "LOG"],
               ["0", "fw", "?", "GRT", "h:/x/fw/vis_review/g", "RENDERED", "COORD", "/k2", "LOG"],
               ["0", "kv3_hg", "KV", "GRT", "h:/k3/vis_review/g", "RENDERED", "KV-ALLFIX", "/k3", "LOG"],
               ["9000", "kv3_hg", "KV", "GRT", "h:/k4/vis_review/g", "RENDERED", "KV-ALLFIX", "/k4", "LOG"],
               ["10", "kv3_pv", "KV", "GRT", "h:/k5/vis_review/g", "RENDERED", "KV-ALLFIX", "/k5", "LOG"],
               ["20", "kv3_pv", "KV", "GRT", "h:/k5/vis_review/g", "SMELL-MINOR", "KV-ALLFIX", "/k5", "R"]]
        l = agg.vq_owner_lists(vqr, 10000)
        self.assertEqual(sorted(l), ["FP-CONVERGE-HEAD", "FP-CONVERGE-S81", "KV-ALLFIX"])     # fw: die '?' and no type -> S81 by default
        self.assertEqual(len(l["KV-ALLFIX"]), 1)                                              # /k4 < 1 h, /k5 has a verdict

    def test_db_stage(self):
        self.assertEqual(agg.odb_stage("5_1_grt.odb"), "GRT")
        self.assertEqual(agg.odb_stage("6_final.odb"), "ROUTE")
        self.assertEqual(agg.odb_stage("3_3_place_gp.odb"), "GP")
        self.assertEqual(agg.odb_stage("4_cts.odb"), "PLACE")
        self.assertEqual(agg.db_path_key("/srv/s/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/891/private/L/serdes__t1__clfe1f0815_1122194602/gen/serdes__t1__clfe1f0815/run/results/asap7/x/base/5_1_grt.odb"),
                         ("S81", "serdes__t1__clfe1f0815"))
        self.assertEqual(agg.db_path_key("/srv/s/claude/ot-jobs/hd_ctl-place-tolerant-swine-1-2/work/run/results/asap7/dp_hd_ctl/base/3_place.odb"), ("?", "hd_ctl"))
        self.assertEqual(agg.die_of("hd_ctl"), "HEAD")

class DieResolve(unittest.TestCase):
    def q(self, name, die, lane, path, kit):
        return ["1795942804", name, die, "PLACE-GP", path, "RENDERED", lane, kit, "LOG"]

    def test_kv_v8_and_gcd_not_s81(self):
        v8 = self.q("v8", "?", "FABLE-KV-PV-CLKRST", "epyc9:/srv/x/claude/FABLE-KV-PV-CLKRST/v8/vis_review/place-gp-1", "/srv/x/claude/FABLE-KV-PV-CLKRST/v8")
        gcd = self.q("gcd", "?", "TOOL-MULTIVT", "epyc9:/srv/x/claude/TOOL-MULTIVT/gcd/vis_review/place-gp-2", "/srv/x/claude/TOOL-MULTIVT/gcd")
        self.assertEqual(agg.vq_die_any(v8), "KV")
        self.assertEqual(agg.vq_die(v8, "v8"), "KV")
        self.assertIsNone(agg.resolve_die(gcd, table={})[0])            # SHARED-GATES 2.27: a tool lane name never stands for a die (gcd is a pilot design)
        self.assertEqual(agg.eff_owner(v8), "FABLE-KV-PV-CLKRST")

    def test_tool_lane_die_comes_from_type_not_lane(self):
        """2.27: TOOL-MULTIVT renders go to the die of their type; the lane name carries no die"""
        table = {"slice_station__t12": {"S81"}, "slice_station": {"S81"}, "sle_su_l1": {"QC"}, "hd_ctl": {"HEAD", "S81"}}
        s81 = self.q("slice_station__t12", "?", "TOOL-MULTIVT", "epyc9:/srv/x/claude/TOOL-MULTIVT/slice_station__t12/vis_review/p", "/srv/x/claude/TOOL-MULTIVT/s")
        qc = self.q("sle_su_l1__cl5ea486db", "?", "TOOL-MULTIVT", "epyc9:/srv/x/claude/TOOL-MULTIVT/x/vis_review/p", "-")
        self.assertEqual(agg.resolve_die(s81, table=table), ("S81", "type slice_station__t12"))
        self.assertEqual(agg.resolve_die(qc, table=table)[0], "QC")                   # variant base of the type
        self.assertIsNone(agg.lane_die("TOOL-MULTIVT"))
        amb = self.q("hd_ctl", "?", "TOOL-MULTIVT", "h:/p", "-")
        self.assertIsNone(agg.resolve_die(amb, table=table)[0])                     # listed under two dies: no guess from the lane
        self.assertEqual(agg.resolve_die(self.q("x", "KV", "TOOL-MULTIVT", "h:/p", "-"), table=table)[0], "KV")   # explicit column still first

    def test_type_die_reads_the_tracker(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(d + "/lanes")
            open(d + "/lanes/VIS-COVERAGE.tsv", "w").write("# c\ndie\ttype\nS81\tot_s81sl_leaf__t12\nQC\tsle_fw_v2__cl1234567a\nHEAD\tdup\nKV\tdup\n")
            t = agg.type_dies(coord=d)
            self.assertEqual(agg.type_die("ot_s81sl_leaf__t12", t), "S81")
            self.assertEqual(agg.type_die("sle_fw_v2", t), "QC")
            self.assertIsNone(agg.type_die("dup", t))

    def test_rule_order(self):
        self.assertEqual(agg.resolve_die(self.q("x", "S81", "KV-INT-R3", "h:/p", "/k"))[1], "die-column")     # explicit column first
        self.assertEqual(agg.resolve_die(self.q("x", "?", "KV-INT-R3", "h:/runs/s81/p", "/k")), ("KV", "owning-lane KV-INT-R3"))   # lane beats path
        for lane, die in (("S81-INT-R2", "S81"), ("HEAD-W9", "HEAD"), ("QC-CB-REFLOOR", "QC"), ("FAM-QC-CB-R4", "QC"), ("FP-CONVERGE-HEAD", "HEAD")):
            self.assertEqual(agg.lane_die(lane), die)
        self.assertEqual(agg.resolve_die(self.q("v8", "?", "COORD", "h:/c/kv-int-r3/v8/vis", "/c/kv-int-r3/v8"))[0], "KV")   # path next
        self.assertEqual(agg.resolve_die(self.q("v8", "?", "-", "h:/c/qwen_kvsys/v8", "-"))[0], "KV")
        d, rule = agg.resolve_die(self.q("hd_x", "?", "-", "h:/c/w/hd_x", "-"))
        self.assertEqual(d, "HEAD")

    def test_name_guess_last_fallback(self):
        q = self.q("kv3_pv_v3n", "?", "-", "h:/p/zzz", "/k")
        self.assertEqual(agg.resolve_die(q, table={}), (None, ""))   # empty type table: the host's live tracker must not decide
        self.assertEqual(agg.vq_die_any(q), "KV")                  # old name guess still answers when nothing else does
        self.assertEqual(agg.vq_die_any(self.q("slice_station__t1", "?", "-", "h:/p", "/k")), "S81")


class FpLedgerAbsent(unittest.TestCase):
    def test_absent_ledgers_tolerated(self):
        import tempfile, subprocess
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "lanes"))
            subprocess.run(["git", "init", "-q", d], check=True)
            old = agg.COORD
            agg.COORD = d
            try:
                self.assertEqual(agg.fp_rows(), [])                  # glob finds no FP-<die>.tsv
                self.assertEqual(agg.fp_stale(False), [])            # absent ledger: no stale nag, no error
            finally:
                agg.COORD = old


if __name__ == "__main__":
    unittest.main()
