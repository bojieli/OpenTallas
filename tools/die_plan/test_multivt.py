"""TOOL-MULTIVT 11-29: opt-in ASAP7 LVT / SLVT for unclosed types (tools/die_plan/multivt.py)."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import multivt  # noqa: E402
import nomcap   # noqa: E402


class Parse(unittest.TestCase):
    def test_off_values(self):
        for v in ("", "0", "off", "RVT", " rvt ", None, "none"):
            self.assertEqual(multivt.parse(v), ())

    def test_choices(self):
        self.assertEqual(multivt.parse("lvt"), ("LVT",))
        self.assertEqual(multivt.parse("LVT+SLVT"), ("LVT", "SLVT"))
        self.assertEqual(multivt.parse("slvt+lvt"), ("LVT", "SLVT"))

    def test_unknown_is_an_error(self):
        for v in ("slvt", "lvt,slvt", "1", "yes"):
            with self.assertRaises(SystemExit):
                multivt.parse(v)

    def test_leakage_limit(self):
        self.assertEqual(multivt.leakage_limit({}), 1000)
        self.assertEqual(multivt.leakage_limit({"OT_MULTIVT_LEAKAGE_LIMIT": "50"}), 50)
        for bad in ("0", "-1", "x"):
            with self.assertRaises(SystemExit):
                multivt.leakage_limit({"OT_MULTIVT_LEAKAGE_LIMIT": bad})


class ConfigLines(unittest.TestCase):
    def test_off_is_empty(self):
        self.assertEqual(multivt.config_mk_lines(()), [])

    def test_lvt_lines(self):
        L = multivt.config_mk_lines(("LVT",), "/work/nomcap", 1000)
        txt = "\n".join(x for x in L if not x.startswith("#"))
        self.assertIn("export OT_MULTIVT = lvt\n", txt + "\n")
        self.assertIn("export OT_MULTIVT_LEAKAGE_LIMIT = 1000", L)
        self.assertNotIn("SLVT", txt)
        self.assertNotIn("_SL_", txt)
        for corner, key in (("TT", "TC"), ("FF", "BC"), ("SS", "WC")):
            row = [x for x in L if x.startswith(f"export {key}_NLDM_LIB_FILES += ")]
            self.assertEqual(len(row), 1)
            r = row[0]
            self.assertTrue(r.split("+= ", 1)[1].startswith("$(if $(filter 1,$(OT_MULTIVT_SYNTH)),,"), r)
            self.assertIn(f"/work/nomcap/asap7sc7p5t_INVBUF_LVT_{corner}_nldm_220122.lib.gz", r)
            self.assertIn(f"/work/nomcap/asap7sc7p5t_SEQ_LVT_{corner}_nldm_220123.lib.gz", r)
            for g, d in (("AO", "211120"), ("OA", "211120"), ("SIMPLE", "211120")):
                self.assertIn(f"$(PLATFORM_DIR)/lib/NLDM/asap7sc7p5t_{g}_LVT_{corner}_nldm_{d}.lib.gz", r)
            self.assertNotIn("_RVT_", r)
            other = {"TT", "FF", "SS"} - {corner}
            self.assertFalse(any(f"_{o}_nldm" in r for o in other))
        self.assertIn("export ADDITIONAL_LEFS += $(PLATFORM_DIR)/lef/asap7sc7p5t_28_L_1x_220121a.lef", L)
        self.assertIn("export ADDITIONAL_GDS += $(PLATFORM_DIR)/gds/asap7sc7p5t_28_L_220121a.gds", L)
        self.assertEqual(L[-1], "override export PLATFORM_TCL = /work/multivt_platform.tcl")
        # LEF / GDS are never behind the synth guard (1_synth.odb must carry the masters)
        self.assertFalse(any("OT_MULTIVT_SYNTH" in x for x in L if "ADDITIONAL_" in x))

    def test_slvt_lines_and_stock_without_nomcap(self):
        L = multivt.config_mk_lines(("LVT", "SLVT"), None, 20)
        txt = "\n".join(L)
        self.assertIn("export OT_MULTIVT = lvt+slvt", L)
        self.assertIn("export OT_MULTIVT_LEAKAGE_LIMIT = 20", L)
        self.assertIn("asap7sc7p5t_28_SL_1x_220121a.lef", txt)
        self.assertIn("asap7sc7p5t_28_SL_220121a.gds", txt)
        self.assertNotIn("/work/nomcap", txt)
        self.assertRegex(txt, r"\$\(PLATFORM_DIR\)/lib/NLDM/asap7sc7p5t_SEQ_SLVT_TT_nldm_220123\.lib[ )]")
        self.assertIn("$(PLATFORM_DIR)/lib/NLDM/asap7sc7p5t_INVBUF_SLVT_FF_nldm_220122.lib.gz", txt)

    @unittest.skipUnless(shutil.which("make"), "make")
    def test_make_synth_flag_drops_the_extra_libraries(self):
        """the make semantics the kit relies on: platform-style ?= defaults, the kit's = list, our += guard."""
        with tempfile.TemporaryDirectory() as td:
            mk = Path(td) / "Makefile"
            body = ["PLATFORM_DIR = /p",
                    "export TC_NLDM_LIB_FILES = /p/rvt_tt.lib",
                    "export ADDITIONAL_LEFS = /m/macro.lef",
                    *multivt.config_mk_lines(("LVT",), "/work/nomcap"),
                    "export PLATFORM_TCL = $(PLATFORM_DIR)/liberty_suppressions.tcl",
                    "export TC_LIB_FILES = $(TC_NLDM_LIB_FILES) /m/macro_tt.lib",
                    "all:", "\t@echo TC=$(TC_LIB_FILES)", "\t@echo LEFS=$(ADDITIONAL_LEFS)", "\t@echo PT=$(PLATFORM_TCL)"]
            mk.write_text("\n".join(body) + "\n")
            full = subprocess.run(["make", "-s", "-f", str(mk)], text=True, capture_output=True, check=True).stdout
            syn = subprocess.run(["make", "-s", "-f", str(mk), "OT_MULTIVT_SYNTH=1"], text=True, capture_output=True,
                                 check=True).stdout
        self.assertIn("asap7sc7p5t_AO_LVT_TT", full)
        self.assertIn("/m/macro_tt.lib", full)
        self.assertNotIn("_LVT_", syn.split("LEFS=")[0])
        self.assertIn("/p/rvt_tt.lib", syn)
        for out in (full, syn):
            self.assertIn("/m/macro.lef", out)
            self.assertIn("asap7sc7p5t_28_L_1x_220121a.lef", out)
            self.assertIn("PT=/work/multivt_platform.tcl", out)      # override beats the platform's later =


class Stage(unittest.TestCase):
    def test_off_writes_nothing(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(multivt.stage(td, ()), [])
            self.assertEqual(list(Path(td).iterdir()), [])

    def test_stage_lvt(self):
        old = os.environ.get("OT_NOMCAP")
        os.environ.pop("OT_NOMCAP", None)
        try:
            with tempfile.TemporaryDirectory() as td:
                L = multivt.stage(td, ("LVT",), {"OT_MULTIVT_LEAKAGE_LIMIT": "300"})
                names = sorted(p.name for p in (Path(td) / "nomcap").iterdir())
                self.assertIn("MANIFEST.json", names)
                self.assertEqual(sum("_RVT_" in n for n in names), 6)
                self.assertEqual(sum("_LVT_" in n for n in names), 6)
                self.assertEqual(sum("_SLVT_" in n for n in names), 0)
                for ln in L:
                    for tok in ln.split():
                        if tok.startswith("/work/nomcap/"):
                            self.assertTrue((Path(td) / "nomcap" / tok.rstrip(")").split("/")[-1]).is_file(), tok)
                self.assertIn("export OT_MULTIVT_LEAKAGE_LIMIT = 300", L)
                t = (Path(td) / "multivt_platform.tcl").read_text()
                self.assertIn("source $::env(PLATFORM_DIR)/liberty_suppressions.tcl", t)
                self.assertIn("set_opt_config -sizing_leakage_limit $::env(OT_MULTIVT_LEAKAGE_LIMIT)", t)
        finally:
            if old is not None:
                os.environ["OT_NOMCAP"] = old

    @unittest.skipUnless(shutil.which("tclsh"), "tclsh")
    def test_platform_tcl_calls_opt_config(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            (d / "liberty_suppressions.tcl").write_text("set ::sup 1\n")
            p = d / "t.tcl"
            p.write_text("proc set_opt_config {args} { puts \"CALL $args\" }\n" + multivt.platform_tcl()
                         + "puts \"SUP $::sup\"\n")
            env = dict(os.environ, PLATFORM_DIR=str(d), OT_MULTIVT="lvt", OT_MULTIVT_LEAKAGE_LIMIT="1000")
            out = subprocess.run(["tclsh", str(p)], text=True, capture_output=True, env=env).stdout
            self.assertIn("CALL -sizing_leakage_limit 1000", out)
            self.assertIn("SUP 1", out)
            env.pop("OT_MULTIVT_LEAKAGE_LIMIT")
            out = subprocess.run(["tclsh", str(p)], text=True, capture_output=True, env=env).stdout
            self.assertNotIn("CALL", out)
            self.assertIn("SUP 1", out)


class Census(unittest.TestCase):
    NET = ("module m(a, y);\n  input a;\n  output y;\n  wire n1;\n"
           "  INVx1_ASAP7_75t_R u1 (.A(a), .Y(n1));\n  BUFx4_ASAP7_75t_L u2 (.A(n1), .Y(y));\n"
           "  NAND2xp5_ASAP7_75t_SL u3 (.A(a), .B(n1), .Y());\n  DFFHQNx1_ASAP7_75t_R r (.CLK(a), .D(n1), .QN());\nendmodule\n")

    def test_census_and_check(self):
        self.assertEqual(multivt.census_text(self.NET), {"R": 2, "L": 1, "SL": 1})
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "n.v"
            f.write_text(self.NET)
            self.assertEqual(multivt.main(["check-synth", str(f)]), 1)
            f.write_text(self.NET.replace("_75t_L ", "_75t_R ").replace("_75t_SL ", "_75t_R "))
            self.assertEqual(multivt.main(["check-synth", str(f)]), 0)
            d = Path(td) / "x.def"
            d.write_text("VERSION 5.8 ;\nCOMPONENTS 2 ;\n - u1 BUFx4_ASAP7_75t_L + PLACED ( 0 0 ) N ;\n"
                         " - u2 INVx1_ASAP7_75t_R + PLACED ( 0 0 ) N ;\nEND COMPONENTS\nPINS 0 ;\nEND PINS\n")
            self.assertEqual(multivt.census_file(d), {"R": 1, "L": 1, "SL": 0})


class Wiring(unittest.TestCase):
    def test_nomcap_stage_default_is_rvt_only(self):
        with tempfile.TemporaryDirectory() as td:
            nomcap.stage(td)
            names = sorted(p.name for p in Path(td).iterdir())
            self.assertEqual(len(names), 7)
            self.assertTrue(all("_RVT_" in n or n == "MANIFEST.json" for n in names))
            with self.assertRaises(ValueError):
                nomcap.stage(td, vts=("RVT", "HVT"))

    def test_nomcap_strips_fast_vt_clock_cells(self):
        lib = ("library (x) {\n  cell (BUFx4_ASAP7_75t_SL) {\n    pin (A) {\n      direction : input;\n"
               "      rise_capacitance_range (0.4, 0.5);\n    }\n  }\n  cell (INVx1_ASAP7_75t_L) {\n    pin (A) {\n"
               "      direction : input;\n      rise_capacitance_range (0.4, 0.5);\n    }\n  }\n}\n")
        t, st = nomcap.strip_lib(lib, "INVBUF")
        self.assertEqual(st, [("BUFx4_ASAP7_75t_SL", "A", 1)])
        self.assertEqual(t.count("capacitance_range"), 1)          # data inverter keeps its range
        for vt in nomcap.VTS:
            self.assertEqual(nomcap.replacement(f"asap7sc7p5t_SEQ_{vt}_FF_nldm_220123.lib"), f"asap7sc7p5t_SEQ_{vt}_FF_nldm_220123.lib.gz")
        self.assertIsNone(nomcap.replacement("asap7sc7p5t_AO_LVT_FF_nldm_211120.lib.gz"))

    def test_gen_phys_hook_and_run_kit(self):
        src = (HERE / "gen_phys.py").read_text()
        self.assertIn("cfg += _multivt_cfg(kd)", src)
        self.assertIn("grep -q '^export OT_MULTIVT ' /work/config.mk && MVS=OT_MULTIVT_SYNTH=1", src)
        self.assertIn("\\$M synth \\$MVS", src)
        self.assertIn("FAIL_PREFLOOR multivt_synth", src)
        self.assertNotIn("then \\$M synth; rc=", src)

    def test_gen_phys_multivt_cfg_off(self):
        sys.path.insert(0, str(HERE))
        import importlib
        gp = importlib.import_module("gen_phys")
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(gp._multivt_cfg(td, {}), [])
            self.assertEqual(list(Path(td).iterdir()), [])
            L = gp._multivt_cfg(td, {"OT_MULTIVT": "lvt"})
            self.assertIn("export OT_MULTIVT = lvt", L)
            self.assertTrue((Path(td) / "multivt_platform.tcl").is_file())

    def test_tt_setup_repair_reads_the_limit(self):
        t = (HERE / "tt_setup_repair.tcl").read_text()
        self.assertIn("|OT_MULTIVT|OT_MULTIVT_LEAKAGE_LIMIT)", t)
        i, j = t.index("read_db $::env(ODB)"), t.index("set_opt_config -sizing_leakage_limit $::env(OT_MULTIVT_LEAKAGE_LIMIT)")
        self.assertLess(i, j)
        self.assertLess(j, t.rindex("repair_timing -setup"))


if __name__ == "__main__":
    unittest.main()
