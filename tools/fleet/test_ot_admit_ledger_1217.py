"""FLEET-FIX 12-17 (COORD, epyc7 OOM of 06:22): per-host reserved-memory ledger, one plan / die classifier, real figures in admit.log.

Fixture = the epyc7 morning: the t45 K4 and C4 binds (64 GB each, plan class) were admitted at 05:54 / 05:57, the 96 GB padfix_a8 ECO at 05:22 and 06:25;
every admission read the same MemAvailable because a die / plan job (or any job older than 60 s that had not ramped) was invisible to the next gate."""
import contextlib
import importlib.machinery
import importlib.util
import io
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_admit_ledger as L  # noqa: E402
import ot_job_class as JC  # noqa: E402


def load(name, fname):
    ld = importlib.machinery.SourceFileLoader(name, str(HERE / fname))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader(name, ld))
    argv, sys.argv = sys.argv, ["x"]
    try:
        ld.exec_module(m)
    finally:
        sys.argv = argv
    return m


R = load("ot_heavy_reconcile_ledger", "ot-heavy-reconcile")
NOW = 1_000_000.0


class LedgerFile(unittest.TestCase):
    def test_entry_roundtrip_and_tab_escape(self):
        ln = L.entry_line("oth-ubuntu-1-2", 96, "run_eco.sh:x\ty", "plan", NOW)
        e = L.parse(ln)["oth-ubuntu-1-2"]
        self.assertEqual((e["declared"], e["cls"], e["prio"], e["ts"], e["expire"]), (96.0, "run_eco.sh:x y", "plan", NOW, NOW + 600))

    def test_malformed_lines_are_skipped_and_a_later_line_of_a_unit_wins(self):
        txt = "garbage\n" + L.entry_line("u", 10, "c", "plan", NOW) + "\n" + "1\t2\n" + L.entry_line("u", 50, "c", "plan", NOW + 5) + "\n"
        self.assertEqual(L.parse(txt)["u"]["declared"], 50.0)
        self.assertEqual(len(L.parse(txt)), 1)

    def test_append_is_append_only_and_rotates_past_the_limit(self):
        d = tempfile.mkdtemp()
        p = f"{d}/ledger.tsv"
        L.append(p, "u1", 64, "bind", "plan", NOW)
        L.append(p, "u2", 96, "run_eco", "plan", NOW + 1)
        self.assertEqual(open(p).read().count("\n"), 2)
        L.append(p, "u3", 8, "x", "plan", NOW + 2, rotate=10)       # file is past the limit: the old one is kept as .1
        self.assertTrue(os.path.exists(p + ".1"))
        self.assertEqual(list(L.parse(open(p).read())), ["u3"])

    def test_read_tail_drops_a_cut_first_line(self):
        d = tempfile.mkdtemp()
        p = f"{d}/ledger.tsv"
        for i in range(200):
            L.append(p, "unit-%03d" % i, 1, "c", "plan", NOW + i)
        got = L.parse(L.read(p, tail=1024))
        self.assertIn("unit-199", got)
        self.assertNotIn("unit-000", got)
        self.assertTrue(all(e["declared"] == 1.0 for e in got.values()))


class Charge(unittest.TestCase):
    def ent(self, *rows):
        return L.parse("\n".join(L.entry_line(u, g, "c", p, NOW) for u, g, p in rows))

    def test_a_ramping_job_is_charged_what_it_has_not_taken_yet(self):
        ent = self.ent(("a8", 96, "plan"))
        tot, rows = L.unramped_gb(ent, NOW + 360, {"a8": 27.0})          # eco_pad: 27 GB of its 96 GB at 6 min
        self.assertEqual(tot, 69.0)
        self.assertEqual(rows, [("a8", 96.0, 27.0, 69.0)])

    def test_a_ramped_expired_or_vanished_job_is_not_charged(self):
        ent = self.ent(("a", 64, "plan"), ("b", 64, "plan"), ("c", 64, "plan"))
        self.assertEqual(L.unramped_gb(ent, NOW + 300, {"a": 70.0, "b": 70.0, "c": 70.0})[0], 0.0)     # reached its declared size
        self.assertEqual(L.unramped_gb(ent, NOW + 601, {"a": 5.0})[0], 0.0)                              # past the 600 s ramp
        self.assertEqual(L.unramped_gb(ent, NOW + 200, {"a": 5.0})[0], 59.0)                             # b, c have no scope and are > 120 s old: gone

    def test_a_job_without_a_scope_yet_is_charged_in_full_for_the_grace_period(self):
        ent = self.ent(("a", 64, "bypass"))
        self.assertEqual(L.unramped_gb(ent, NOW + 30, {})[0], 64.0)
        self.assertEqual(L.unramped_gb(ent, NOW + 121, {})[0], 0.0)

    def test_only_die_plan_and_bypass_are_charged_by_default(self):
        ent = self.ent(("a", 64, "plan"), ("b", 64, "ordinary"), ("c", 8, "die"), ("d", 16, "bypass"))
        self.assertEqual(L.unramped_gb(ent, NOW + 10, {"a": 0, "b": 0, "c": 0, "d": 0})[0], 64 + 8 + 16)
        self.assertEqual(L.unramped_gb(ent, NOW + 10, {"a": 0, "b": 0, "c": 0, "d": 0}, prios=None)[0], 64 + 64 + 8 + 16)

    def test_figures_tail(self):
        self.assertEqual(L.admit_figures(93.4, 12.5, 0), "[avail=93 grow=12 ledger=0]")


T = {"run_sim.sh:sim": dict(n=3, live=0, proved=0, peak_gb=30.0, req_gb=96)}


def gate(avail, mem, cls, env, units=(), ledger_lines=(), now=None, argv=("x",)):
    d = tempfile.mkdtemp()
    if ledger_lines:
        open(f"{d}/ledger.tsv", "w").write("\n".join(ledger_lines) + "\n")
    env = dict({"CHARGE_STATED": "0", "SIMPLE_ADMIT": "1", "INV_HEADROOM_GB": "16", "OT_HEAVY_CONF": "/nonexistent", "DIE_BYPASS_MAX_GB": "16"}, **env)
    with patch.dict(os.environ, env), patch.object(R, "D", d), patch.object(R, "classify", return_value=cls), patch.object(R, "sizes", return_value=T), \
            patch.object(R, "meminfo", return_value=(1000.0, float(avail))), patch.object(R, "read_units", side_effect=AssertionError("books read")), \
            patch.object(R, "running_units_light", return_value=list(units)), patch.object(R.time, "time", return_value=now or NOW + 300):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            R.gate_locked(mem, list(argv))
    return out.getvalue()


def led(unit, gb, prio, t=NOW):
    return L.entry_line(unit, gb, "bind.sh:x", prio, t)


class GateChargesTheLedger(unittest.TestCase):
    """the epyc7 06:15-06:25 situation: 130 GB available, the two 64 GB binds admitted 5 min ago and still ramping (5 GB each), a 96 GB ECO asks"""
    BINDS = [led("oth-k4", 64, "plan"), led("oth-c4", 64, "plan")]
    UNITS = [("oth-k4", 64.0, "bind.sh:x", 5.0), ("oth-c4", 64.0, "bind.sh:x", 5.0)]

    def test_the_96_gb_eco_queues_while_the_binds_are_unramped(self):
        out = gate(130, 96, "never.sh:x", {}, self.UNITS, self.BINDS)
        self.assertTrue(out.startswith("NO "), out)                        # 130 - (59 + 59) = 12 GB left

    def test_without_the_ledger_the_same_request_is_admitted_the_old_way(self):
        out = gate(130, 96, "never.sh:x", {"LEDGER": "0"}, self.UNITS, self.BINDS)
        self.assertTrue(out.startswith("OK "), out)                        # 130 - 16 headroom = 114 >= 16 (unknown class): what happened on 12-17

    def test_it_is_admitted_once_the_binds_have_ramped(self):
        ramped = [("oth-k4", 64.0, "bind.sh:x", 64.0), ("oth-c4", 64.0, "bind.sh:x", 66.0)]
        self.assertTrue(gate(130, 96, "never.sh:x", {}, ramped, self.BINDS).startswith("OK "))

    def test_ordinary_entries_are_not_charged_unless_ledger_all(self):
        ents = [led("oth-k4", 64, "ordinary"), led("oth-c4", 64, "ordinary")]
        self.assertTrue(gate(130, 96, "never.sh:x", {}, self.UNITS, ents).startswith("OK "))
        self.assertTrue(gate(130, 96, "never.sh:x", {"LEDGER_ALL": "1"}, self.UNITS, ents).startswith("NO "))

    def test_figures_tail_prints_the_real_numbers(self):
        fig = R.FIG
        gate(130, 96, "never.sh:x", {}, self.UNITS, self.BINDS)
        self.assertEqual((fig["avail"], fig["ledger"]), (130.0, 118.0))

    def test_the_cli_prints_the_figures_tail_on_the_first_line(self):
        src = open(HERE / "ot-heavy-reconcile").read()
        self.assertIn('_AL.admit_figures(FIG["avail"], FIG["grow"], FIG["ledger"])', src)


class DieLevelBypassIsKept(unittest.TestCase):
    """owner rule 11-24 / COORD 12-17: PLAN_BYPASS stays for die-level plan jobs, at any size: they are never queued.  What changes is that they are in the ledger"""
    ENV = {"PLAN_BYPASS": "1", "OT_HEAVY_PRIO": "plan"}

    def test_a_plan_job_still_bypasses_at_any_size(self):
        self.assertIn("PLAN_BYPASS", gate(20, 16, "bind.sh:x", self.ENV))
        self.assertIn("PLAN_BYPASS", gate(20, 64, "bind.sh:x", self.ENV))

    def test_an_ordinary_job_is_not_a_bypass_job(self):
        self.assertNotIn("PLAN_BYPASS", gate(130, 96, "run_eco.sh:x", {"PLAN_BYPASS": "1"}, argv=("bash", "/x/padfix_a8/run_eco.sh")))


class OneClassifier(unittest.TestCase):
    def test_late_eco_and_repair_scripts_are_not_plan_class(self):
        for cmd in (["bash", "/x/padfix_a8/run_eco.sh"], ["python3", "eco_loop.py", "--kit", "k"], ["bash", "late-eco.sh"], ["bash", "eco_pad.sh"],
                    ["openroad", "eco", "--from", "grt"], ["bash", "run_reroute.sh"]):
            self.assertFalse(R.plan_like(cmd, "/x"), cmd)
            self.assertFalse(JC.plan_default(" ".join(cmd)), cmd)

    def test_the_die_level_plan_classes_are_kept(self):
        for cmd in (["bash", "strict-bind.sh"], ["bash", "run_bind_strict.sh"], ["bash", "die-proto.sh"], ["bash", "run_g0.sh"], ["bash", "chain3.sh"],
                    ["bash", "kit-gen-proof.sh"]):
            self.assertTrue(R.plan_like(cmd, "/x"), cmd)

    def test_reconcile_and_ot_run_import_the_same_definitions(self):
        self.assertIs(R.PLAN_DEFAULT_RE, JC.PLAN_DEFAULT_RE)
        self.assertIs(R.DIE_LEVEL_RE, JC.DIE_LEVEL_RE)
        self.assertIs(R.SCRIPT_DIE_RE, JC.SCRIPT_DIE_RE)
        run = open(HERE / "ot-run").read()
        self.assertEqual(len(re.findall(r"^DIE_LEVEL_RE = _JC\.DIE_LEVEL_RE$", run, re.M)), 2)      # both former copies
        self.assertNotIn("DIE_LEVEL_RE = re.compile", run)
        self.assertIn("_JC.plan_default(PLAN_TEXT[0])", run)

    def test_ot_run_plan_job_follows_the_command_text(self):
        run = open(HERE / "ot-run").read()
        m = re.search(r"^def plan_job\(\):\n    \"\"\".*?\"\"\"\n    return ([^\n]*)\n", run, re.M | re.S)
        self.assertIsNotNone(m)
        ns = {"os": os, "_JC": JC, "PLAN_TEXT": [""]}
        exec("def plan_job():\n    return " + m.group(1), ns)
        ns["PLAN_TEXT"][0] = "bash /x/padfix_a8/run_eco.sh /x"
        with patch.dict(os.environ, {"OT_RUN_PRIO_ENV": ""}):
            self.assertFalse(ns["plan_job"]())
            ns["PLAN_TEXT"][0] = "bash /x/strict-bind.sh /x"
            self.assertTrue(ns["plan_job"]())
        with patch.dict(os.environ, {"OT_RUN_PRIO_ENV": "OT_HEAVY_PRIO=plan "}):
            ns["PLAN_TEXT"][0] = "bash /x/anything.sh"
            self.assertTrue(ns["plan_job"]())


class OtHeavyShell(unittest.TestCase):
    SRC = open(HERE / "ot-heavy").read()

    def run_fragment(self, gate_line, why):
        m = re.search(r'(    case "\$GATE" in\n.*?\n    esac\n)', self.SRC, re.S)
        self.assertIsNotNone(m)
        r = subprocess.run(["bash", "-c", 'GATE="$1"; WHY="$2"; LG=; ' + m.group(1) + 'echo "A=$A G=$G LG=$LG"', "x", gate_line, why],
                           capture_output=True, text=True, timeout=20)
        return r.stdout.strip()

    def test_admit_log_reads_the_real_figures_not_the_label(self):
        g = "OK 64 bind.sh:x | SIMPLE_PEAK: MemAvailable 93 - 48 headroom ... [avail=93 grow=12 ledger=59]"
        self.assertEqual(self.run_fragment(g, "SIMPLE_PEAK: MemAvailable 93 - 48"), "A=93 G=12 LG=59")

    def test_the_plain_rule_fallback_keeps_its_own_text(self):
        w = "gate unavailable, plain rule: need 64+16 GB, available 130 GB, growth charged 7 GB (every unit at its reservation)"
        self.assertEqual(self.run_fragment("OK 64 ? | " + w, w), "A=130 G=7 LG=0")

    def test_every_admission_writes_the_ledger_and_a_plan_marker_follows_the_gate_class(self):
        self.assertIn('ot-heavy-reconcile --ledger-add "$UNIT" "$MEM" "$CLS" "$_prio"', self.SRC)
        self.assertIn('[ "${_prio:-}" = bypass ] || [ "${_prio:-}" = plan ]', self.SRC)
        self.assertLess(self.SRC.index("--ledger-add"), self.SRC.index("flock -u 8"))      # written under admit.lock


if __name__ == "__main__":
    unittest.main()
