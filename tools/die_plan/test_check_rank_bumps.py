#!/usr/bin/env python3
"""The die rank must reach coll_core from the package: row and as-built rule arrive together, constant model refused in emitted RTL."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import check_rank_bumps as C

QC = Path(__file__).resolve().parents[2] / "physical/die_plan/qwen_compute"
OLD = QC / "bind/bound_r8/rtl/qfd_qc_coll_core_part.sv"      # a real earlier bind, emitted with the constant model


def with_inputs(text):
    """the same emitted RTL as the binder writes it with the rule and the row's bump_ports"""
    ports = "".join(f"    input wire bump_{r}_pad_i,\n" for r in C.RANK)
    text = re.sub(r"(\nmodule \w+ \(\n)", lambda m: m.group(1) + ports, text, count=1)
    for r in C.RANK:
        text, n = re.subn(rf"qfd_sigbump u_{r} \(\n(\s*)\.o\((\w+)\)\n",
                          lambda m: f"qfd_sigbump_input u_{r} (\n{m[1]}.o({m[2]}),\n{m[1]}.pad_i(bump_{r}_pad_i)\n", text)
        assert n == 1, r
    return text


class RankBumps(unittest.TestCase):
    def delta(self, outline, insts=C.RANK, asbuilt="asbuilt_pad.json"):
        """run the delta on a small plan and a copy of a real as-built file; (exit code, plan, as-built, both unchanged)"""
        plan = {"partition_types": {"coll_core": {"outline_um": outline, "pads": [{"name": "other"}],
                                                  "contents": [{"inst": "u_" + r, "module": "qfd_sigbump"} for r in insts]}}}
        with tempfile.TemporaryDirectory() as d:
            p, a = Path(d) / "plan.json", Path(d) / "asbuilt.json"
            p.write_text(json.dumps(plan))
            a.write_text((QC / "plan_of_record" / asbuilt).read_text())
            old = p.read_text(), a.read_text()
            rc = subprocess.run([sys.executable, str(QC / "delta_rank_pads_1226.py"), str(p), str(a)], capture_output=True).returncode
            return rc, json.loads(p.read_text()), json.loads(a.read_text()), old == (p.read_text(), a.read_text())

    def test_delta_writes_row_and_rule_together(self):
        for f in ("asbuilt_pad.json", "asbuilt_pad_glue_rr.json"):
            rc, plan, ab, _ = self.delta([1131.84, 1589.76], asbuilt=f)
            self.assertEqual(rc, 0)
            t = plan["partition_types"]["coll_core"]
            self.assertEqual({e["module"] for e in t["contents"]}, {"qfd_sigbump_input"})
            self.assertTrue(all(e["bump_ports"][0]["pin"] == "pad_i" for e in t["contents"]))
            self.assertEqual(sorted(q["name"] for q in t["pads"]), sorted(["other"] + [f"bump_{r}_pad_i" for r in C.RANK]))
            before = json.loads((QC / "plan_of_record" / f).read_text())["substitute_inst"]
            for r in C.RANK:
                got = [x["module"] for x in ab["substitute_inst"] if re.fullmatch(x["inst"], r)]
                self.assertEqual(got, ["qfd_sigbump_input"], f"{f}: {r}")
            self.assertEqual([x for x in ab["substitute_inst"] if not re.fullmatch(x["inst"], C.RANK[0])],
                             [x for x in before if not re.fullmatch(x["inst"], C.RANK[0])])

    def test_delta_leaves_both_files_alone_when_it_refuses(self):
        for outline, insts in (([786.24, 1589.76], C.RANK), ([1131.84, 1589.76], C.RANK[:2])):
            rc, _, _, same = self.delta(outline, insts)
            self.assertNotEqual(rc, 0)
            self.assertTrue(same)

    def test_real_earlier_bind_is_refused(self):
        bad = C.check(OLD.read_text())
        self.assertEqual(sum("constant model" in b for b in bad), 3, bad)

    def test_rank_from_die_inputs_passes(self):
        self.assertEqual(C.check(with_inputs(OLD.read_text())), [])

    def test_one_constant_left_is_refused(self):
        good = with_inputs(OLD.read_text())
        one = re.sub(r"qfd_sigbump_input u_bump_die_ps \((.*?),\s*\.pad_i\(\w+\)", r"qfd_sigbump u_bump_die_ps (\1", good, flags=re.S)
        self.assertNotEqual(one, good)
        self.assertEqual(len(C.check(one)), 1)

    def test_tied_or_open_pad_is_refused(self):
        good = with_inputs(OLD.read_text())
        self.assertEqual(len(C.check(good.replace(".pad_i(bump_bump_pkg_s1_pad_i)", ".pad_i(1'b0)"))), 1)
        self.assertEqual(len(C.check(good.replace("    input wire bump_bump_pkg_s1_pad_i,\n", "", 1))), 1)

    def test_one_bit_range_on_the_input_passes(self):
        """the emitted form is `input  wire [0:0] bump_..._pad_i,`; a wider port is not a rank strap"""
        ranged = with_inputs(OLD.read_text()).replace("    input wire bump_bump_", "    input  wire [0:0] bump_bump_")
        self.assertIn("[0:0] bump_bump_die_ps_pad_i", ranged)
        self.assertEqual(C.check(ranged), [])
        self.assertEqual(len(C.check(ranged.replace("[0:0] bump_bump_pkg_s1", "[3:0] bump_bump_pkg_s1"))), 1)

    def test_missing_bump_is_refused(self):
        self.assertEqual(len(C.check(with_inputs(OLD.read_text()).replace("u_bump_pkg_s0 (", "u_other ("))), 1)


if __name__ == "__main__":
    unittest.main()
