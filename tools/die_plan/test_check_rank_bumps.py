#!/usr/bin/env python3
"""The die rank must reach coll_core from the package: as-built rule present, constant model refused in emitted RTL."""
import json
import re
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
    def test_asbuilt_rule_covers_every_rank_bump(self):
        for f in ("asbuilt_pad.json", "asbuilt_pad_glue_rr.json"):
            rules = json.loads((QC / "plan_of_record" / f).read_text())["substitute_inst"]
            for r in C.RANK:
                got = [x["module"] for x in rules if re.fullmatch(x["inst"], r)]
                self.assertEqual(got, ["qfd_sigbump_input"], f"{f}: {r}")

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

    def test_missing_bump_is_refused(self):
        self.assertEqual(len(C.check(with_inputs(OLD.read_text()).replace("u_bump_pkg_s0 (", "u_other ("))), 1)


if __name__ == "__main__":
    unittest.main()
