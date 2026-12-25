#!/usr/bin/env python3
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import view_lef as V


def pin(n, x="0", use="SIGNAL"):
    return (f"  PIN {n}\n    DIRECTION INPUT ;\n    USE {use} ;\n    PORT\n      LAYER M3 ;\n        RECT {x} 0 1 1 ;\n"
            f"    END\n  END {n}\n")


def lef(m, pins, size="10 BY 10"):
    return f"VERSION 5.8 ;\nMACRO {m}\n  CLASS BLOCK ;\n  SIZE {size} ;\n" + "".join(pins) + f"  OBS\n    LAYER M1 ;\n  END\nEND {m}\nEND LIBRARY\n"


def lib(m, bus=("r", 1, 0), scalars=("ck",)):
    n, a, b = bus
    return (f'library(x) {{\n type ("t") {{ base_type : array; bit_from : {a}; bit_to : {b}; }}\n cell("{m}") {{\n'
            f'  pg_pin(VDD) {{ }}\n  bus("{n}") {{ bus_type : t; direction : input; }}\n'
            + "".join(f'  pin("{s}") {{ direction : input; }}\n' for s in scalars) + " }\n}\n")


NARROW = [pin("r[1]"), pin("r[0]"), pin("ck"), pin("VDD", use="POWER")]
WIDE = NARROW + [pin("r[3]"), pin("r[2]"), pin("bump", use="ANALOG")]


class Base(unittest.TestCase):
    def setUp(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        self.d = Path(td.name)
        self.kd = self.d / "kit"
        (self.kd / "macros").mkdir(parents=True)
        self.resolve = lambda p: self.d / p
        self.lines = []

    def put(self, rel, text):
        p = self.d / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return rel

    def stage(self, lef_rel, lib_rel):
        (self.kd / "macros" / Path(lef_rel).name).write_text((self.d / lef_rel).read_text())
        return V.stage_kit_macros(self.kd, [("u", "m", lef_rel, lib_rel, 0, 0, "R0")], self.resolve, log=self.lines.append)


class Parse(Base):
    def test_lib_bits_expand_bus_and_skip_pg(self):
        p = self.d / "a.lib"
        p.write_text(lib("m"))
        self.assertEqual(V.lib_view(p), ("m", {"r[1]", "r[0]", "ck"}))

    def test_supply_pins_in_lib_are_not_ports(self):
        p = self.d / "a.lib"
        p.write_text(lib("m", scalars=("ck", "VDD", "VSS")))
        self.assertNotIn("VDD", V.lib_view(p)[1])

    def test_unknown_bus_type_reads_as_unknown(self):
        p = self.d / "a.lib"
        p.write_text('cell(m) {\n bus(r) { bus_type : nope; }\n}\n')
        self.assertIsNone(V.lib_view(p)[1])

    def test_prune_keeps_power_analog_obs_and_other_macros(self):
        other = lef("n", [pin("r[3]")])
        new, removed = V.prune_lef_text(lef("m", WIDE) + other, "m", {"r[1]", "r[0]", "ck"})
        self.assertEqual(removed, ["r[2]", "r[3]"])
        pins, _ = V.lef_view(new, "m")
        self.assertEqual(set(pins), {"r[1]", "r[0]", "ck"})
        self.assertIn("PIN VDD", new)
        self.assertIn("PIN bump", new)
        self.assertIn("OBS", new)
        self.assertIn("r[3]", V.lef_view(new, "n")[0])


class Gen(Base):
    def test_clean_pair_silent_and_byte_identical(self):
        self.put("v/m.lef", lef("m", NARROW))
        self.put("v/m_tt.lib", lib("m"))
        self.stage("v/m.lef", "v/m_tt.lib")
        self.assertEqual(self.lines, [])
        self.assertEqual((self.kd / "macros/m.lef").read_text(), lef("m", NARROW))

    def test_no_own_lef_prunes_staged_copy_only(self):
        self.put("old/m.lef", lef("m", WIDE))
        self.put("sign/m_tt.lib", lib("m"))
        self.stage("old/m.lef", "sign/m_tt.lib")
        self.assertEqual((self.d / "old/m.lef").read_text(), lef("m", WIDE))
        pins, _ = V.lef_view((self.kd / "macros/m.lef").read_text(), "m")
        self.assertEqual(set(pins), {"r[1]", "r[0]", "ck"})
        self.assertIn('"action": "pruned 2 LEF-only pins"', self.lines[0])

    def test_own_lef_is_advisory_never_pruned(self):
        self.put("old/m.lef", lef("m", WIDE))
        self.put("v/m.lef", lef("m", [pin("r[1]", "0.5"), pin("r[0]"), pin("ck")]))
        self.put("v/m_tt.lib", lib("m"))
        self.stage("old/m.lef", "v/m_tt.lib")
        self.assertEqual((self.kd / "macros/m.lef").read_text(), lef("m", WIDE))
        row = json.loads(self.lines[0].split(" ", 1)[1])
        self.assertEqual((row["action"], row["own_lef"], row["lef_only"], row["moved"]), ("none", True, 2, 1))

    def test_prune_off_when_caller_says_so(self):
        self.put("old/m.lef", lef("m", WIDE))
        self.put("sign/m_tt.lib", lib("m"))
        (self.kd / "macros/m.lef").write_text(lef("m", WIDE))
        V.stage_kit_macros(self.kd, [("u", "m", "old/m.lef", "sign/m_tt.lib", 0, 0, "R0")], self.resolve, prune=False, log=self.lines.append)
        self.assertEqual((self.kd / "macros/m.lef").read_text(), lef("m", WIDE))

    def test_lib_only_is_reported_not_changed(self):
        self.put("old/m.lef", lef("m", [pin("r[0]"), pin("ck")]))
        self.put("sign/m_tt.lib", lib("m"))
        self.stage("old/m.lef", "sign/m_tt.lib")
        self.assertEqual(json.loads(self.lines[0].split(" ", 1)[1])["lib_only"], 1)

    def test_unreadable_view_never_stops_gen(self):
        self.put("old/m.lef", lef("m", WIDE))
        (self.kd / "macros/m.lef").write_text(lef("m", WIDE))
        out = V.stage_kit_macros(self.kd, [("u", "m", "old/m.lef", "gone/m_tt.lib", 0, 0, "R0")], self.resolve, log=self.lines.append)
        self.assertEqual(out, [])
        self.assertIn("error", self.lines[0])
        self.assertEqual((self.kd / "macros/m.lef").read_text(), lef("m", WIDE))

    def test_lib_cell_not_in_lef_keeps_copy(self):
        self.put("old/m.lef", lef("q", WIDE))
        self.put("sign/m_tt.lib", lib("m"))
        self.stage("old/m.lef", "sign/m_tt.lib")
        self.assertEqual((self.kd / "macros/m.lef").read_text(), lef("q", WIDE))
        self.assertIn("not a MACRO", self.lines[0])


class Receipt(Base):
    def setup_view(self):
        self.put("old/m.lef", lef("m", WIDE))
        self.put("sign/m_tt.lib", lib("m"))
        self.put("run/m.lef", lef("m", NARROW))
        return V.bind(self.d / "sign/m_tt.lib", self.d / "run/m.lef", "h:/s/signoff.json")

    def test_bind_files_lef_and_receipt_gen_uses_it(self):
        r = self.setup_view()
        self.assertEqual((r["pins"], r["record"]), (3, "h:/s/signoff.json"))
        self.assertEqual(V.view_lef_for("old/m.lef", "sign/m_tt.lib", self.resolve, self.lines.append), "sign/m.lef")
        self.assertIn("view LEF used", self.lines[0])

    def test_changed_lib_ignores_receipt(self):
        self.setup_view()
        self.put("sign/m_tt.lib", lib("m", bus=("r", 3, 0)))
        self.assertEqual(V.view_lef_for("old/m.lef", "sign/m_tt.lib", self.resolve, self.lines.append), "old/m.lef")
        self.assertIn("hash differs", self.lines[0])

    def test_no_receipt_no_swap_even_with_a_sibling(self):
        # legacy/lef copies carry deliberate clock-pin edits; the export beside the lib can be the older one (base566)
        self.put("v/m.lef", lef("m", NARROW))
        self.put("v/m_tt.lib", lib("m"))
        self.assertEqual(V.view_lef_for("old/m.lef", "v/m_tt.lib", self.resolve, self.lines.append), "old/m.lef")
        self.assertEqual(self.lines, [])

    def test_bind_refuses_disagreeing_pair(self):
        self.put("sign/m_tt.lib", lib("m"))
        self.put("run/m.lef", lef("m", WIDE))
        with self.assertRaises(SystemExit):
            V.bind(self.d / "sign/m_tt.lib", self.d / "run/m.lef", "r")
        self.assertFalse((self.d / "sign/m.lef").exists())


class Attach(Base):
    def test_attach_moves_lef_with_lib(self):
        self.put("v/m.lef", lef("m", NARROW))
        e = dict(lef="old/m.lef")
        self.assertEqual(V.attach(e, "v/m_tt.lib", self.resolve), "v/m.lef")
        self.assertEqual(e, dict(lef="v/m.lef", lib="v/m_tt.lib"))

    def test_attach_keeps_lef_when_view_has_none(self):
        e = dict(lef="old/m.lef")
        self.assertIsNone(V.attach(e, "prov/m_tt.lib", self.resolve))
        self.assertEqual(e, dict(lef="old/m.lef", lib="prov/m_tt.lib"))


class Plan(Base):
    def plan(self, **over):
        c = dict(inst="u", module="m", lef="old/m.lef", lib="v/m_tt.lib", origin_um=[0, 0])
        c.update(over)
        return dict(partition_types=dict(p=dict(hard_cores=[c]), q=dict(hard_cores=[dict(c, inst="u2")]), clean=dict(contents=[])))

    def test_scan_and_derived(self):
        self.put("old/m.lef", lef("m", WIDE))
        self.put("old/m_c.lef", lef("m", NARROW))
        self.put("v/m.lef", lef("m", NARROW))
        self.put("v/m_tt.lib", lib("m"))
        rows = V.scan(self.plan(), self.resolve)
        v = rows[("m", "old/m.lef", "v/m_tt.lib")]
        self.assertEqual(v["types"], {"p", "q"})
        self.assertFalse(v["derived"])
        self.assertEqual(len(v["row"]["lef_only"]), 2)
        self.assertTrue(V.scan(self.plan(lef="old/m_c.lef"), self.resolve)[("m", "old/m_c.lef", "v/m_tt.lib")]["derived"])

    def test_number_format_is_not_a_moved_pin(self):
        self.put("old/m.lef", lef("m", [pin("r[1]", "0.000"), pin("r[0]"), pin("ck")]))
        self.put("v/m.lef", lef("m", NARROW[:3]))
        self.put("v/m_tt.lib", lib("m"))
        self.assertEqual(V.scan(self.plan(), self.resolve)[("m", "old/m.lef", "v/m_tt.lib")]["row"]["moved"], [])

    def run_move(self, masters, root_extra=()):
        self.put("old/m.lef", lef("m", WIDE))
        self.put("v/m.lef", lef("m", NARROW))
        self.put("v/m_tt.lib", lib("m"))
        pi = self.d / "in.json"
        po = self.d / "out.json"
        pi.write_text(json.dumps(self.plan()))
        V.main(["move", str(pi), str(po), str(self.d), "--masters", masters])
        return json.loads(po.read_text())

    def test_move_only_named_and_only_lef(self):
        before = self.plan()
        after = self.run_move("m")
        self.assertEqual(after["partition_types"]["p"]["hard_cores"][0]["lef"], "v/m.lef")
        self.assertEqual(after["partition_types"]["q"]["hard_cores"][0]["lef"], "v/m.lef")
        after["partition_types"]["p"]["hard_cores"][0]["lef"] = "old/m.lef"
        after["partition_types"]["q"]["hard_cores"][0]["lef"] = "old/m.lef"
        self.assertEqual(after, before)

    def test_move_rejects_unknown_master(self):
        with self.assertRaises(SystemExit):
            self.run_move("nope")



class Cfg7(Base):
    def test_removes_only_the_false_port_from_the_staged_view(self):
        master = "ot_s81_cfg7_seq_bfp"
        false_port = "    PORT\n      LAYER M5 ;\n        RECT 4.464 29.365 15.96 30.899 ;\n    END\n"
        clock = (
            "  PIN clk[0]\n    DIRECTION INPUT ;\n    USE SIGNAL ;\n"
            "    PORT\n      LAYER M5 ;\n        RECT 15.108 30 15.156 30.4800 ;\n    END\n"
            "  END clk[0]\n"
        )
        original = lef(master, NARROW + [clock.replace("  END clk[0]", false_port + "  END clk[0]")])
        lef_rel = self.put(f"views/{master}.lef", original)
        lib_rel = self.put(f"views/{master}_tt.lib", lib(master, scalars=("ck", "clk[0]")))
        staged = self.kd / "macros" / f"{master}.lef"
        staged.write_text(original)
        macros = [("u", master, lef_rel, lib_rel, 0, 0, "R0")]

        results = V.stage_kit_macros(self.kd, macros, self.resolve, prune=False, log=self.lines.append)

        expected = original.replace(false_port, "")
        self.assertEqual(results[0][2], "removed false cfg7 clock port")
        self.assertEqual(staged.read_text(), expected)
        self.assertEqual((self.d / lef_rel).read_text(), original)
        self.assertEqual(V.repair_cfg7_clock_port(expected), expected)
        other = original.replace(master, "other")
        self.assertEqual(V.repair_cfg7_clock_port(other), other)
        no_real_port = original.replace("RECT 15.108 30 15.156 30.4800", "RECT 1 2 3 4")
        self.assertEqual(V.repair_cfg7_clock_port(no_real_port), no_real_port)



if __name__ == "__main__":
    unittest.main()
