#!/usr/bin/env python3
"""KV-PC-LDPR 12-25: kit_gen_lint attn_cal_p1 refuses a KV kit whose attention calendar gives PV pair 1 its own slot."""
import re
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_gen_lint as L  # noqa: E402

RTL = HERE.parents[1] / "rtl/qwen_sys"
OLD = {"split_20261014/qkd_attn_cal_gen.sv": "qkd_attn_cal_gen", "kv_bootage_20261019/qkd_attn_cal_gen_b.sv": "qkd_attn_cal_gen_b",
       "kv_bootage_20261019/qkd_attn_cal_gen_bw.sv": "qkd_attn_cal_gen_bw", "kv_bootage_20261019/qkd_kvs_attn_r16.sv": "qkd_kvs_attn_r16",
       "kv_bootage_20261019/qkd_kvs_attn_r17.sv": "qkd_kvs_attn_r17", "kv_bootage_20261019/qkd_kvs_attn_rv.sv": "qkd_kvs_attn_rv"}
OLD_P1 = "big1?12'(k_po0+{c1_2,4'd0}):k_po1"
NEW_P1 = f"(MUT==18)?({OLD_P1}):12'(k_po0+{{c0_2,4'd0}})"


def cal(name, p1):
    return f"module {name} #(parameter MUT=0)(input ck);\n always @(posedge ck) if(0) begin po1_3<=0; end else begin\n  po1_3<={p1};\n end\nendmodule\n"


class AttnCalP1(unittest.TestCase):
    def kit(self, files, top="top_part"):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        kd = Path(d.name)
        (kd / "rtl").mkdir()
        for n, t in files.items():
            (kd / "rtl" / n).write_text(t)
        (kd / "config.mk").write_text(f"export DESIGN_NAME = {top}\nexport VERILOG_FILES = " + " ".join(f"/work/rtl/{n}" for n in files) + "\n")
        return kd

    def top(self, child):
        return {"top.sv": f"module top_part(input ck);\n {child} u(.ck(ck));\nendmodule\n"}

    def test_every_old_file_on_main_is_refused(self):
        for rel, child in OLD.items():
            errs, on = L.attn_cal_p1(self.kit({**self.top(child), Path(rel).name: (RTL / rel).read_text()}))
            self.assertTrue(on, rel)
            self.assertEqual(len(errs), 1, rel)
            self.assertIn("pair 0's count", errs[0])

    def test_lint_verdict_is_fail(self):
        r = L.lint(self.kit({**self.top("qkd_attn_cal_gen_r17"), "a.sv": cal("qkd_attn_cal_gen_r17", OLD_P1)}), yosys=False)
        self.assertEqual((r["checks"]["attn_cal_p1"]["verdict"], r["verdict"]), ("FAIL", "FAIL"))

    def test_new_calendar_passes_with_the_old_module_unused_beside_it(self):
        old, new = cal("qkd_attn_cal_gen_r17", OLD_P1), cal("qkd_attn_cal_gen_r18", NEW_P1)
        self.assertEqual(L.attn_cal_p1(self.kit({**self.top("qkd_attn_cal_gen_r18"), "a.sv": old, "b.sv": new})), ([], True))
        self.assertEqual(len(L.attn_cal_p1(self.kit({**self.top("qkd_attn_cal_gen_r17"), "a.sv": old, "b.sv": new}))[0]), 1)

    def test_old_form_outside_the_bench_branch_is_refused(self):
        swapped = f"(MUT==18)?(12'(k_po0+{{c0_2,4'd0}})):({OLD_P1})"
        always = NEW_P1.replace("MUT==18", "MUT==0")
        for p1 in (swapped, always):
            self.assertEqual(len(L.attn_cal_p1(self.kit({**self.top("qkd_attn_cal_gen_x"), "a.sv": cal("qkd_attn_cal_gen_x", p1)}))[0]), 1, p1)

    def test_unknown_form_and_missing_top_fail_closed(self):
        odd = "module qkd_attn_cal_gen_z(input ck);\nendmodule\n"
        self.assertIn("cannot be checked", L.attn_cal_p1(self.kit({**self.top("qkd_attn_cal_gen_z"), "a.sv": odd}))[0][0])
        self.assertEqual(len(L.attn_cal_p1(self.kit({"a.sv": cal("qkd_attn_cal_gen_r17", OLD_P1)}, top="absent"))[0]), 1)

    def test_comments_and_other_kits_do_not_count(self):
        t = {"top.sv": "module top_part(input ck);\n // qkd_attn_cal_gen_r17 was here\nendmodule\n"}
        self.assertEqual(L.attn_cal_p1(self.kit(t)), ([], False))
        self.assertEqual(L.attn_cal_p1(self.kit({**t, "a.sv": cal("qkd_attn_cal_gen_r17", OLD_P1)})), ([], False))


if __name__ == "__main__":
    unittest.main()
