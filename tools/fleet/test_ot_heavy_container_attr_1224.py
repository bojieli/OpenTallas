"""FLEET-FIX 12-24 (COORD option a): stage_growth_by_unit attributes docker-container processes to their ot-heavy unit through the container label ot.unit,
so the per-unit credit min(ledger remainder, stage growth) (LEDGER_STAGE_MAX) also applies to docker jobs.  Replay of epyc8 21:5xZ: six ledger units, stage
growth 121.6 GB over 23 processes, of which 31.2 GB belongs to ledger units (RBIND 15.6, kv 14.5, place 1.1)."""
import sys
import unittest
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


if __name__ == "__main__":
    unittest.main()
