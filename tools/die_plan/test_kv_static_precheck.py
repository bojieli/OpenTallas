"""KV-STRUCT-TOOLS 12-13: static pre-run checks (stations, latch table, die area, memory cap, hook replacement).
Fixtures reproduce the real failing spellings found in the 2026-12-13 diagnosis."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_static_precheck as K  # noqa: E402


def kit(files):
    d = Path(tempfile.mkdtemp())
    for name, text in files.items():
        (d / name).write_text(text)
    return d


ISTA = """set is_n 0
is_place {*u_lpad_i_pvw__u_ctl_req_t_p[./]*} 64.8 241.92 ist:a
is_place {*u_lpad_i_pvw__u_ctl_req_valid_p[./]*} 64.8 241.92 ist:b
is_place {*u_lpad_i_kvs_ctl_dcfg__age_vport__N_N_p[./]*} 64.8 241.92 ist:c
is_place_alt {*u_lpad_x[./]r\\[0\\]\\[*} {*u_lpad_x[./]q\\[*} {*u_lpad_x[./]*} 300.0 400.0 ist:d
is_place {*u_ist_y_0[./]*} 300.0 400.0 ist:e
is_place {*u_ist_z[./]*} 900.0 900.0 ist:f
"""
LAND = """set cland_groups {
  {u_cland_reader_start_a {900.00000 900.00000 904.32000 904.32000} reader-start:a}
  {u_cland_reader_start_b {10.00000 10.00000 14.32000 14.32000} reader-start:b}
}
"""


class Stations(unittest.TestCase):
    def test_parse_words_and_alt(self):
        st = K.parse_stations(ISTA)
        self.assertEqual(len(st), 6)
        self.assertEqual(st[3][1:3], (300.0, 400.0))          # is_place_alt: x y after the three pattern words

    def test_advisory_by_default(self):
        d = kit({"istations.tcl": ISTA, "landing_placement.tcl": LAND})
        err, info = K.stations(d)
        self.assertEqual(err, [])
        self.assertEqual(info["deepest_stack"], 3)
        self.assertEqual(info["stacks_by_depth"], {3: 1, 2: 1})
        self.assertEqual(info["inside_landing"], 1)
        self.assertTrue(info["advisory"])
        self.assertEqual(len(info["warnings"]), 3)

    def test_gate_modes(self):
        d = kit({"istations.tcl": ISTA, "landing_placement.tcl": LAND})
        err, _ = K.stations(d, fail_depth=3)
        self.assertEqual(len(err), 1)
        self.assertIn("3 stations on (64.8, 241.92)", err[0])
        err, _ = K.stations(d, fail_inside=True)
        self.assertEqual(len(err), 1)
        self.assertIn("inside landing rect u_cland_reader_start_a", err[0])

    def test_no_rows_fails_closed(self):
        d = kit({"istations.tcl": "# empty\n"})
        self.assertTrue(K.stations(d)[0])
        self.assertFalse(K.stations(kit({}))[1]["applies"])


NET = """module m (clk);
  DFFHQNx1_ASAP7_75t_R \\u_bound.u_pd4_ram_pdram_3_107_sg0.r[0]$_DFF_P_  (.CLK(clk),
    .QN(n1));
  DFFHQNx1_ASAP7_75t_R \\u_bound.u_pd4_ram_pdram_3_107_sg1.r[0]$_DFF_P_  (.CLK(clk),
    .QN(n2));
  DLLx1_ASAP7_75t_R \\u_bound.u_fl_pd4_ram_pdram_3_107_sg1/q$_DLATCH_N_  (.CLK(clk),
    .Q(n3));
endmodule
"""


def row(src, dst):
    return "\t".join(["u_bound.u_fl_pd4_ram_pdram_3_107_sg1/q$_DLATCH_N_", "DLLx1_ASAP7_75t_R", src, dst, "clk_t7", "clk_t119",
                      "2081.214", "301.860"]) + "\n"


class Latch(unittest.TestCase):
    def go(self, src, dst, **kw):
        d = kit({"1_synth_odb.v": NET, "dly_latch_sites.tsv": row(src, dst)})
        return K.latch(d, **kw)

    def test_escaped_names_pass(self):
        err, info = self.go("u_bound.u_pd4_ram_pdram_3_107_sg0.r\\[0\\]$_DFF_P_", "u_bound.u_pd4_ram_pdram_3_107_sg1.r\\[0\\]$_DFF_P_")
        self.assertEqual(err, [])
        self.assertEqual(info["absent"], 0)

    def test_q_spelling_resolves_to_r0(self):
        """DLY-SITE-SPELL: dly_latch_sites.tcl resolve() maps .q to the netlist's .r[0]; the precheck judges the same way."""
        err, info = self.go("u_bound.u_pd4_ram_pdram_3_107_sg0.q$_DFF_P_", "u_bound.u_pd4_ram_pdram_3_107_sg1.q$_DFF_P_")
        self.assertEqual((err, info["absent"]), ([], 0))

    def test_unresolvable_names_are_named(self):
        err, info = self.go("u_bound.u_pd4_ram_pdram_3_999_sg0.q$_DFF_P_", "u_bound.u_pd4_ram_pdram_3_107_sg1.q$_DFF_P_")
        self.assertEqual(info["absent"], 1)
        self.assertIn("3_999_sg0.q$_DFF_P_ is not an instance", err[0])

    def test_both_spellings_present_is_error(self):
        net = NET + "  DFFHQNx1_ASAP7_75t_R \\u_bound.u_pd4_ram_pdram_3_107_sg0.q$_DFF_P_  (.CLK(clk));\n"
        d = kit({"1_synth_odb.v": net, "dly_latch_sites.tsv": row("u_bound.u_pd4_ram_pdram_3_107_sg0.r\\[0\\]$_DFF_P_",
                                                                  "u_bound.u_pd4_ram_pdram_3_107_sg1.r\\[0\\]$_DFF_P_")})
        self.assertEqual(K.latch(d)[0], [])        # the exact spelling is preferred
        d = kit({"1_synth_odb.v": net, "dly_latch_sites.tsv": row("u_bound.u_pd4_ram_pdram_3_107_sg0.q$_DFF_P_",
                                                                  "u_bound.u_pd4_ram_pdram_3_107_sg1.q$_DFF_P_")})
        self.assertEqual(K.latch(d)[0], [])

    def test_unescaped_brackets(self):
        err, _ = self.go("u_bound.u_pd4_ram_pdram_3_107_sg0.r[0]$_DFF_P_", "u_bound.u_pd4_ram_pdram_3_107_sg1.r[0]$_DFF_P_")
        self.assertTrue(err and all("unescaped" in e for e in err))
        err, _ = self.go("u_bound.u_pd4_ram_pdram_3_107_sg0.r[0]$_DFF_P_", "u_bound.u_pd4_ram_pdram_3_107_sg1.r[0]$_DFF_P_",
                         bracket_odb=False)
        self.assertEqual(err, [])

    def test_missing_netlist_and_table(self):
        d = kit({"dly_latch_sites.tsv": row("a", "b")})
        self.assertIn("missing", K.latch(d)[0][0])
        self.assertFalse(K.latch(kit({}))[1]["applies"])

    def test_malformed_row(self):
        d = kit({"1_synth_odb.v": NET, "dly_latch_sites.tsv": "a\tb\n"})
        self.assertIn("8 expected", K.latch(d)[0][0])


CFG = "export DIE_AREA = 0 0 2160 1520.64\nexport CORE_AREA = 4.32 4.32 2155.68 1516.32\n"


class DieArea(unittest.TestCase):
    def test_hub_c_class(self):
        d = kit({"config.mk": CFG, "freeze.json": json.dumps({"outline_um": [2160.0, 1520.64]})})
        self.assertEqual(K.die_area(d)[0], [])
        err, _ = K.die_area(d, (4320.0, 1520.64))
        self.assertIn("x2.00 wide", err[0])

    def test_freeze_mismatch_and_unverified(self):
        d = kit({"config.mk": CFG, "freeze.json": json.dumps({"outline_um": [4320.0, 1520.64]})})
        self.assertTrue(K.die_area(d)[0])
        self.assertIn("unverified", K.die_area(kit({"config.mk": CFG}))[0][0])

    def test_core_outside_die(self):
        d = kit({"config.mk": "export DIE_AREA = 0 0 100 100\nexport CORE_AREA = 4 4 101 96\n"})
        self.assertTrue(any("CORE_AREA" in e for e in K.die_area(d, (100.0, 100.0))[0]))

    def test_parse_outline(self):
        self.assertEqual(K.parse_outline("4320x1520.64"), (4320.0, 1520.64))
        with self.assertRaises(ValueError):
            K.parse_outline("big")


class Mem(unittest.TestCase):
    HG = (3818.88, 1520.64)
    V1N = (4320.0, 1520.64)

    def test_hg_3_5_16gb_cap_fails(self):
        err, info = K.mem(None, "3_5", 16, dims=self.HG)
        self.assertTrue(err and "16 GB" in err[0])
        self.assertGreater(info["need_gb"], 16.77)
        self.assertEqual(K.mem(None, "3_5", 64, dims=self.HG)[0], [])

    def test_v1n_grt(self):
        self.assertTrue(K.mem(None, "5_1_grt", 64, dims=self.V1N)[0])
        self.assertTrue(K.mem(None, "grt", 91, dims=self.V1N)[0])        # equals the killed peak: no headroom
        self.assertEqual(K.mem(None, "grt", 128, dims=self.V1N)[0], [])

    def test_unknown_declaration_and_step(self):
        self.assertIn("unknown", K.mem(None, "3_5", None, dims=self.HG)[0][0])
        self.assertFalse(K.mem(None, "4_1_cts", 8, dims=self.HG)[1]["applies"])

    def test_declared_mem_parser(self):
        self.assertEqual(K.declared_mem_gb("ot-run --priority die --mem 80 --disk 16 -- x"), 80)
        self.assertEqual(K.declared_mem_gb("docker run --memory=16g --memory-swap=16g img"), 16)
        self.assertEqual(K.declared_mem_gb("ot-run --mem 64 docker --memory 32g"), 32)
        self.assertIsNone(K.declared_mem_gb("ot-run --mem-foo 3"))

    def test_scales_with_area(self):
        self.assertGreater(K.mem_floor_gb("3_5", 4320, 1520.64), K.mem_floor_gb("3_5", 2160, 1520.64))


S81 = """export PRE_DETAIL_PLACE_TCL = /work/pre_dp_hotblk.tcl
export POST_DETAIL_PLACE_TCL = /work/post.tcl
export TECH_LEF = /work/a.lef
override export TECH_LEF = /work/stack13.lef
override export PRE_DETAIL_PLACE_TCL = /work/dpl_unstick_chain.tcl
export PRE_DETAIL_PLACE_TCL = /work/ignored_after_override.tcl
"""


class Hooks(unittest.TestCase):
    def test_make_precedence(self):
        eff = K.effective(K.parse_config_mk(S81))
        self.assertEqual(eff["PRE_DETAIL_PLACE_TCL"]["value"], "/work/dpl_unstick_chain.tcl")
        self.assertEqual(eff["PRE_DETAIL_PLACE_TCL"]["line"], 5)
        self.assertEqual(eff["TECH_LEF"]["value"], "/work/stack13.lef")

    def test_s81_line_179_class(self):
        d = kit({"config.mk": S81, "dpl_unstick_chain.tcl": "source /work/face_flops_release.tcl\nsource /work/dpl_unstick.tcl\n"})
        err, info = K.hooks(d)
        self.assertEqual(len(err), 1)
        self.assertIn("never sources pre_dp_hotblk.tcl", err[0])
        self.assertIn("line 1", err[0])
        self.assertEqual(info["replaced"], 1)

    def test_chained_replacement_passes(self):
        d = kit({"config.mk": S81, "dpl_unstick_chain.tcl": "source /work/pre_dp_hotblk.tcl\nsource /work/x.tcl\n"})
        self.assertEqual(K.hooks(d)[0], [])

    def test_transitive_chain(self):
        d = kit({"config.mk": S81, "dpl_unstick_chain.tcl": "source /work/mid.tcl\n", "mid.tcl": "source /work/pre_dp_hotblk.tcl\n"})
        self.assertEqual(K.hooks(d)[0], [])

    def test_unstaged_chain_file_is_unverifiable(self):
        d = kit({"config.mk": S81})
        self.assertIn("unverifiable", K.hooks(d)[0][0])

    def test_allow_and_continuation(self):
        d = kit({"config.mk": S81})
        self.assertEqual(K.hooks(d, allow=("PRE_DETAIL_PLACE_TCL",))[0], [])
        rows = K.parse_config_mk("export A_TCL = /work/a.tcl \\\n   /work/b.tcl\n# export A_TCL = /work/c.tcl\n")
        self.assertEqual(rows[0]["value"].split(), ["/work/a.tcl", "/work/b.tcl"])
        self.assertEqual(len(rows), 1)

    def test_conditional_assignment_keeps_first(self):
        eff = K.effective(K.parse_config_mk("export X_TCL = /work/a.tcl\nexport X_TCL ?= /work/b.tcl\n"))
        self.assertEqual(eff["X_TCL"]["value"], "/work/a.tcl")


TAPNET = """module m (clk);
  DFFHQNx1_ASAP7_75t_R \\u_bound.u_pd3_x_p_2_512_pvg2_p3_67_sg0.r[0]$_DFF_P_  (.CLK(clk),
    .QN(n1));
  DFFHQNx1_ASAP7_75t_R \\u_bound.u_pd3_x_p_2_513_pvg2_p3_67_sg0.r[0]$_DFF_P_  (.CLK(clk),
    .QN(n2));
  DFFHQNx1_ASAP7_75t_R \\u_bound.other.r[0]$_DFF_P_  (.CLK(clk),
    .QN(n3));
  BUFx2_ASAP7_75t_R \\u_bound.u_pd3_x_p_2_514_pvg2_p3_67_sg0.q  (.A(a));
endmodule
"""
BAD_RE = "(u_pd3_x_p_2)_(?:51[2-9]|5[2-9][0-9])_pvg2_p3_67_sg0[/.]q"
GOOD_RE = "(u_pd3_x_p_2)_(?:51[2-9]|5[2-9][0-9])_pvg2_p3_67_sg0[/.](?:q|r)[^A-Za-z0-9_]"


class TapGroups(unittest.TestCase):
    def go(self, rx, fixed="u_pd3_x_p_2:clk_t109", extra=""):
        d = kit({"config.mk": "export OT_TAP_GROUP_RE = %s\nexport OT_TAP_GROUP_FIXED = %s\n%s" % (rx, fixed, extra),
                 "1_synth_odb.v": TAPNET})
        return K.tap_groups(d)

    def test_failing_regex_gives_zero_groups(self):
        err, info = self.go(BAD_RE)
        self.assertEqual(info["groups"], 0)
        self.assertTrue(any("0 groups" in e for e in err))
        self.assertTrue(any("has no sinks: u_pd3_x_p_2" in e for e in err))

    def test_fixed_regex_passes_only_sequential_cells(self):
        err, info = self.go(GOOD_RE)
        self.assertEqual(err, [])
        self.assertEqual((info["groups"], info["grouped_sinks"], info["sequential_cells"]), (1, 2, 3))   # BUF .q is not a sink

    def test_fixed_key_must_equal_captured_key(self):
        err, _ = self.go(GOOD_RE, fixed="u_pd3_x_p_3:clk_t1")
        self.assertIn("has no sinks: u_pd3_x_p_3", err[0])

    def test_plain_only_spelling_is_flagged(self):
        rx = "(u_pd3_x_p_2)_5[0-9]+_pvg2_p3_67_sg0[.]r[[]0[]]"       # matches r[0] but not the odb spelling r\\[0\\]
        err, info = self.go(rx)
        self.assertTrue(err and "unescaped spelling only" in err[0], err)

    def test_misc_failures(self):
        self.assertIn("compile", self.go("(unclosed")[0][0])
        self.assertIn("no capture group", self.go("u_pd3")[0][0])
        self.assertIn("without OT_TAP_GROUP_RE", K.tap_groups(kit({"config.mk": "export OT_TAP_GROUP_FIXED = a:b\n"}))[0][0])
        self.assertFalse(K.tap_groups(kit({"config.mk": "export X = 1\n"}))[1]["applies"])
        self.assertIn("missing", K.tap_groups(kit({"config.mk": "export OT_TAP_GROUP_RE = (a)\n"}))[0][0])

    def test_reset_split_key_needs_fixed_port(self):
        err, _ = self.go(GOOD_RE, extra="export OT_TAP_FIXED_BEFORE_RESET_SPLIT = zzz\n")
        self.assertIn("zzz", err[0])

    def test_in_all(self):
        d = kit({"config.mk": "export OT_TAP_GROUP_RE = %s\nexport OT_TAP_GROUP_FIXED = u_pd3_x_p_2:t\n" % BAD_RE, "1_synth_odb.v": TAPNET})
        self.assertEqual(K.check_kit(d)["tap_groups"]["verdict"], "FAIL")
        self.assertEqual(K.main(["tap-groups", str(d)]), 1)


class Driver(unittest.TestCase):
    def test_all_and_exit_code(self):
        d = kit({"config.mk": CFG + S81, "freeze.json": json.dumps({"outline_um": [2160.0, 1520.64]}), "istations.tcl": ISTA})
        res = K.check_kit(d, step="3_5", mem_gb=8)
        self.assertEqual(res["stations"]["verdict"], "PASS")
        self.assertEqual(res["latch"]["verdict"], "NA")
        self.assertEqual(res["mem"]["verdict"], "FAIL")
        self.assertEqual(res["hooks"]["verdict"], "FAIL")
        self.assertEqual(K.main(["all", str(d), "--step", "3_5", "--mem", "8"]), 1)
        self.assertEqual(K.main(["die-area", str(d)]), 0)

    def test_check_that_cannot_run_fails_closed(self):
        d = kit({"config.mk": CFG, "freeze.json": "{not json"})
        self.assertEqual(K.check_kit(d)["die_area"]["verdict"], "FAIL")


if __name__ == "__main__":
    unittest.main()
