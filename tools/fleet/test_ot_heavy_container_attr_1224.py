"""FLEET-FIX 12-24 (COORD option a): stage_growth_by_unit attributes docker-container processes to their ot-heavy unit through the container label ot.unit,
so the per-unit credit min(ledger remainder, stage growth) (LEDGER_STAGE_MAX) also applies to docker jobs.  Replay of epyc8 21:5xZ: six ledger units, stage
growth 121.6 GB over 23 processes, of which 31.2 GB belongs to ledger units (RBIND 15.6, kv 14.5, place 1.1)."""
import sys
import unittest
import subprocess
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_ot_admit_ledger_1217 as T17  # noqa: E402

R = T17.R
CID = {u: f"{i:x}" * 64 for i, u in enumerate(["oth-ubuntu-1-1", "oth-ubuntu-2-2", "oth-ubuntu-3-3", "oth-ubuntu-4-4", "oth-ubuntu-5-5", "oth-ubuntu-6-6"], 1)}
LABEL = {c: u for u, c in CID.items()}
# unit: (ledger remainder, stage growth attributed to the unit's container)
LEDGER = {"oth-ubuntu-1-1": (71.3, 15.6), "oth-ubuntu-2-2": (28.8, 14.5), "oth-ubuntu-3-3": (47.9, 1.1),
          "oth-ubuntu-4-4": (48.0, 0.0), "oth-ubuntu-5-5": (52.5, 0.0), "oth-ubuntu-6-6": (109.2, 0.0)}
UNATTRIBUTED = 121.6 - 31.2          # growth of processes of no ledger unit


def fake_proc(extra=()):
    """{pid: (comm, cgroup text, rss GB)}: one openroad per ledger unit holding 1 GB (stage peak - rss = growth) plus unattributed ones"""
    procs, pid = {}, 100
    for u, (_rem, g) in LEDGER.items():
        procs[str(pid)] = ("openroad", f"0::/system.slice/docker-{CID[u]}.scope", g)
        pid += 1
    procs[str(pid)] = ("openroad", "0::/system.slice/docker-" + "e" * 64 + ".scope", UNATTRIBUTED)       # container of no ot.unit label
    procs[str(pid + 1)] = ("yosys", "0::/user.slice/session-1.scope", 0.0)
    for k, v in extra:
        procs[k] = v
    return procs


def run_scan(procs, inspect=None):
    R._CT_UNIT.clear()

    def rd(path):
        pid, leaf = path.split("/")[2:4]
        c = procs[pid]
        return {"comm": c[0] + "\n", "cgroup": c[1] + "\n", "cmdline": "x\0", "status": f"VmRSS:\t{int(1048576)} kB\n"}[leaf]

    def fake_run(cmd, **kw):
        cid = cmd[-1]
        if inspect is not None:
            return inspect(cid)
        out = LABEL.get(cid, "")
        return type("P", (), {"returncode": 0, "stdout": out + "\n"})()

    # every process holds 1 GB RSS; the stage table makes its charged peak rss + its replayed growth
    growth = {pid: c[2] for pid, c in procs.items()}
    pids = list(procs)
    with patch.object(R.os, "listdir", return_value=pids), patch.object(R, "rd", side_effect=rd), patch.object(R.subprocess, "run", side_effect=fake_run), \
            patch.object(R, "stage_of", return_value="x"), \
            patch.object(R, "stage_peak", side_effect=lambda t, st, rss, look: rss + _g[0]):
        out = {}
        for pid in pids:
            _g[0] = growth[pid]
            with patch.object(R.os, "listdir", return_value=[pid]):
                for u, v in R.stage_growth_by_unit({}, 0, 1.0).items():
                    out[u] = out.get(u, 0.0) + v
    return out


_g = [0.0]


class ContainerAttr(unittest.TestCase):
    def test_replayed_epyc8_state_credits_31_2_gb_and_keeps_the_rest_charged(self):
        by = run_scan(fake_proc())
        self.assertEqual({u: round(v, 1) for u, v in by.items() if v}, {"oth-ubuntu-1-1": 15.6, "oth-ubuntu-2-2": 14.5, "oth-ubuntu-3-3": 1.1})
        credit = sum(min(rem, by.get(u, 0.0)) for u, (rem, _g2) in LEDGER.items())
        self.assertAlmostEqual(credit, 31.2, places=6)                    # the per-unit min(ledger remainder, growth) the gate subtracts
        self.assertAlmostEqual(121.6 - credit, UNATTRIBUTED, places=6)    # the unlabelled container stays in the charge (never credited)

    def test_lookup_failure_gives_no_credit_and_does_not_crash(self):
        def boom(cid):
            raise R.subprocess.TimeoutExpired("docker", 3)
        self.assertEqual(run_scan(fake_proc(), inspect=boom), {})
        self.assertEqual(run_scan(fake_proc(), inspect=lambda c: type("P", (), {"returncode": 1, "stdout": ""})()), {})

    def test_label_that_is_not_an_oth_unit_is_ignored(self):
        self.assertEqual(run_scan(fake_proc(), inspect=lambda c: type("P", (), {"returncode": 0, "stdout": "evil/../x\n"})()), {})

    def test_lookup_is_cached_per_container(self):
        calls = []

        def ins(cid):
            calls.append(cid)
            return type("P", (), {"returncode": 0, "stdout": LABEL.get(cid, "") + "\n"})()
        R._CT_UNIT.clear()
        with patch.object(R.subprocess, "run", side_effect=lambda cmd, **kw: ins(cmd[-1])):
            a = R._container_unit(f"0::/docker-{CID['oth-ubuntu-1-1']}.scope")
            b = R._container_unit(f"0::/docker-{CID['oth-ubuntu-1-1']}.scope")
        self.assertEqual((a, b, len(calls)), ("oth-ubuntu-1-1", "oth-ubuntu-1-1", 1))

    def test_oth_scope_still_wins_and_non_container_is_empty(self):
        self.assertEqual(R._container_unit("0::/user.slice/x/oth-ubuntu-9-9.scope"), "")


def P(rc=0, out=""):
    return type("P", (), {"returncode": rc, "stdout": out})()


CG = "0::/system.slice/docker-" + "a" * 64 + ".scope"


class Strict(unittest.TestCase):
    def setUp(self):
        R._CT_UNIT.clear()

    def test_exact_command_label_and_timeout(self):
        seen = {}

        def fake(cmd, **kw):
            seen["cmd"], seen["kw"] = cmd, kw
            return P(0, "oth-ubuntu-1-1\n")
        with patch.object(R.subprocess, "run", side_effect=fake):
            self.assertEqual(R._container_unit(CG), "oth-ubuntu-1-1")
        self.assertEqual(seen["cmd"], ["docker", "inspect", "--format", '{{index .Config.Labels "ot.unit"}}', "a" * 64])
        self.assertEqual(seen["kw"].get("timeout"), 3)

    def test_label_validation(self):
        for bad in ("foo", "oth-x y", "oth-a/b", "", "<no value>"):
            R._CT_UNIT.clear()
            with patch.object(R.subprocess, "run", return_value=P(0, bad + "\n")):
                self.assertEqual(R._container_unit(CG), "", bad)
        R._CT_UNIT.clear()
        with patch.object(R.subprocess, "run", return_value=P(1, "oth-ubuntu-1-1\n")):       # valid label but docker failed
            self.assertEqual(R._container_unit(CG), "")

    def test_cache_window(self):
        calls = []

        def fake(cmd, **kw):
            calls.append(1)
            return P(0, "oth-ubuntu-1-1\n") if len(calls) > 2 else P(1, "")
        t = [1000.0]
        with patch.object(R.subprocess, "run", side_effect=fake), patch.object(R.time, "time", side_effect=lambda: t[0]):
            self.assertEqual(R._container_unit(CG), "")          # failed lookup
            t[0] += 30
            self.assertEqual(R._container_unit(CG), "")          # inside 60 s: not asked again
            self.assertEqual(len(calls), 1)
            t[0] += 31
            self.assertEqual(R._container_unit(CG), "")          # after 60 s: asked again (2nd call fails too)
            self.assertEqual(len(calls), 2)
            t[0] += 61
            self.assertEqual(R._container_unit(CG), "oth-ubuntu-1-1")
            t[0] += 10000
            self.assertEqual(R._container_unit(CG), "oth-ubuntu-1-1")      # a hit is never asked again
            self.assertEqual(len(calls), 3)

    def test_oth_scope_beats_docker_scope_in_the_scan(self):
        cg = "0::/user.slice/user@1000.service/app.slice/oth-ubuntu-7-7.scope/" + CG.split("::")[1]
        procs = {"5": ("openroad", cg, 9.0)}
        with patch.object(R.subprocess, "run", side_effect=AssertionError("docker asked")):
            out = _scan(procs)
        self.assertEqual(out, {"oth-ubuntu-7-7": 9.0})


def _scan(procs):
    def rd(path):
        pid, leaf = path.split("/")[2:4]
        c = procs[pid]
        return {"comm": c[0] + "\n", "cgroup": c[1] + "\n", "cmdline": "x\0", "status": "VmRSS:\t1048576 kB\n"}[leaf]
    with patch.object(R.os, "listdir", return_value=list(procs)), patch.object(R, "rd", side_effect=rd), patch.object(R, "stage_of", return_value="x"), \
            patch.object(R, "stage_peak", side_effect=lambda t, st, rss, look: rss + 9.0):
        return R.stage_growth_by_unit({}, 0, 1.0)


class GateCredit(unittest.TestCase):
    """the whole gate with the REAL stage_growth_by_unit: a docker job (growth 28 under unit oth-a) is credited by min(ledger remainder 38, growth 28)"""

    def run_gate(self, inspect_result, growth, by=None):
        import test_ot_admit_ledger_stage_max_1222 as S
        R._CT_UNIT.clear()
        procs = {"5": ("openroad", CG, 1.0)}

        real_rd = R.rd

        def rd(path):
            if not path.startswith("/proc/"):
                return real_rd(path)
            pid, leaf = path.split("/")[2:4]
            c = procs[pid]
            return {"comm": c[0] + "\n", "cgroup": c[1] + "\n", "cmdline": "x\0", "status": "VmRSS:\t1048576 kB\n"}[leaf]
        with patch.object(R.os, "listdir", return_value=["5"]), patch.object(R, "rd", side_effect=rd), patch.object(R, "stage_of", return_value="x"), \
                patch.object(R, "stage_peak", side_effect=lambda t, st, rss, look: rss + growth), patch.object(R.subprocess, "run", return_value=inspect_result), \
                patch.object(R, "stage_growth", return_value=(growth, 1)), patch.object(R, "load_stage_table", return_value={"x": 1.0}), \
                patch.object(R, "first_stage_peak", return_value=0.0):
            S.T.gate(130, 40, S.LED, S.UN, [], env=dict(S.ENVS, GROWTH_CAP_FRAC="1"))
        return R.FIG["ledger"]

    def test_credit_is_min_of_ledger_remainder_and_growth(self):
        self.assertAlmostEqual(self.run_gate(P(0, "oth-a\n"), 28.0), 10.0, delta=2.5)     # 38 - 28
        self.assertAlmostEqual(self.run_gate(P(0, "oth-a\n"), 60.0), 0.0, delta=2.5)      # never more than the ledger remainder
        self.assertAlmostEqual(self.run_gate(P(0, "oth-a\n"), 28.0) , 10.0, delta=2.5)

    def test_no_label_no_credit(self):
        self.assertAlmostEqual(self.run_gate(P(1, ""), 28.0), 38.0, delta=2.5)
        self.assertAlmostEqual(self.run_gate(P(0, "oth-other\n"), 28.0), 38.0, delta=2.5)   # a label of another unit credits only that unit

    def test_credit_is_per_unit_min_not_the_sum_of_growth(self):
        """two docker units, remainder 38 each: A grew 60 (> its remainder), B grew 10: credit 38 + 10 = 48, not 70"""
        import test_ot_admit_ledger_stage_max_1222 as S
        R._CT_UNIT.clear()
        cgs = {"5": ("openroad", "0::/docker-" + "a" * 64 + ".scope", 1.0), "6": ("openroad", "0::/docker-" + "b" * 64 + ".scope", 1.0)}
        grow = {"5": 60.0, "6": 10.0}
        lab = {"a" * 64: "oth-a", "b" * 64: "oth-b"}
        real_rd = R.rd

        def rd(path):
            if not path.startswith("/proc/"):
                return real_rd(path)
            pid, leaf = path.split("/")[2:4]
            c = cgs[pid]
            return {"comm": c[0] + "\n", "cgroup": c[1] + "\n", "cmdline": pid + "\0", "status": "VmRSS:\t1048576 kB\n"}[leaf]
        led = [("oth-a", 40, "ordinary", 120), ("oth-b", 40, "ordinary", 120)]
        un = [("oth-a", 40.0, "c.sh:x", 2.0), ("oth-b", 40.0, "c.sh:x", 2.0)]
        with patch.object(R.os, "listdir", return_value=["5", "6"]), patch.object(R, "rd", side_effect=rd), patch.object(R, "stage_of", side_effect=lambda c: c.strip("\0 ")), \
                patch.object(R, "stage_peak", side_effect=lambda t, st, rss, look: rss + grow[st.strip()]), \
                patch.object(R.subprocess, "run", side_effect=lambda cmd, **kw: P(0, lab[cmd[-1]] + "\n")), \
                patch.object(R, "stage_growth", return_value=(70.0, 2)), patch.object(R, "load_stage_table", return_value={"x": 1.0}), \
                patch.object(R, "first_stage_peak", return_value=0.0):
            S.T.gate(300, 40, led, un, [], env=dict(S.ENVS, GROWTH_CAP_FRAC="1"))
        self.assertAlmostEqual(R.FIG["ledger"], 76.0 - 48.0, delta=2.5)


    def test_credit_never_exceeds_what_the_ledger_charges(self):
        """same two units at MemAvailable 130: the ordinary ledger is bounded to 0.25 x 130 = 32.5 GB, so credits of 38 + 10 would exceed what is charged;
        the cap _led - _dup holds the credit at 32.5 (ledger charge 0, never negative / never a free gift)"""
        import test_ot_admit_ledger_stage_max_1222 as S
        R._CT_UNIT.clear()
        cgs = {"5": ("openroad", "0::/docker-" + "a" * 64 + ".scope", 1.0), "6": ("openroad", "0::/docker-" + "b" * 64 + ".scope", 1.0)}
        grow = {"5": 60.0, "6": 10.0}
        lab = {"a" * 64: "oth-a", "b" * 64: "oth-b"}
        real_rd = R.rd

        def rd(path):
            if not path.startswith("/proc/"):
                return real_rd(path)
            pid, leaf = path.split("/")[2:4]
            c = cgs[pid]
            return {"comm": c[0] + "\n", "cgroup": c[1] + "\n", "cmdline": pid + "\0", "status": "VmRSS:\t1048576 kB\n"}[leaf]
        led = [("oth-a", 40, "ordinary", 120), ("oth-b", 40, "ordinary", 120)]
        un = [("oth-a", 40.0, "c.sh:x", 2.0), ("oth-b", 40.0, "c.sh:x", 2.0)]
        with patch.object(R.os, "listdir", return_value=["5", "6"]), patch.object(R, "rd", side_effect=rd), patch.object(R, "stage_of", side_effect=lambda c: c.strip("\0 ")), \
                patch.object(R, "stage_peak", side_effect=lambda t, st, rss, look: rss + grow[st.strip()]), \
                patch.object(R.subprocess, "run", side_effect=lambda cmd, **kw: P(0, lab[cmd[-1]] + "\n")), \
                patch.object(R, "stage_growth", return_value=(70.0, 2)), patch.object(R, "load_stage_table", return_value={"x": 1.0}), \
                patch.object(R, "first_stage_peak", return_value=0.0):
            S.T.gate(130, 40, led, un, [], env=dict(S.ENVS, GROWTH_CAP_FRAC="1", LEDGER_ORDINARY_CAP_FRAC="0.25"))
        self.assertGreaterEqual(R.FIG["ledger"], -0.01)
        self.assertAlmostEqual(R.FIG["ledger"], 0.0, delta=0.5)


if __name__ == "__main__":
    unittest.main()
