"""Stale evidence (COORD 12-18, S81-SVC-OWNER): a DEAD row whose only evidence is an old log (no container, no stage odb in the log's kit dir, newest log
older than 24 h) is class STALE-EVIDENCE-<tally blocker> with the log age, not DEAD-AFTER-*-NO-ERROR-LINE.  It stays listed: BLOCKERS counts classes of
every row, so the row moves to its own class and does not drop out.  Real rows of the 12-18 GAP-UNITS fixture.
    python3 -m pytest -q tools/fleet/test_gap_audit_stale.py"""
import datetime
from pathlib import Path

from test_gap_audit_writer import BY, G  # noqa: F401  (G is a fixture)

FLEET = Path(__file__).resolve().parent
PST = datetime.timezone(datetime.timedelta(hours=-8))
NOW = datetime.datetime(2026, 12, 18, 16, 20, tzinfo=PST).timestamp()          # the fixture's GAP-UNITS stamp
HI = datetime.datetime(2026, 12, 13, 8, 21, tzinfo=PST).timestamp()            # 5_1_grt.log of the 12-13 Codex trial (epyc13), as S81-SVC-OWNER reported
LO = datetime.datetime(2026, 12, 17, 4, 8, tzinfo=PST).timestamp()             # run_route.log of dens_gpl9_lo1 (epyc10)


def test_the_two_real_rows(G):
    for unit, t, age in (("svc_hi_dsdv_svc_pvso_entry__t1_rs", HI, 127), ("svc_lo_dsdv_svc_rs__t1", LO, 36)):
        r = BY[unit]
        assert r["state"] == "DEAD" and r["jobs_running"] == "0" and r["class"].endswith("-NO-ERROR-LINE"), unit     # the real row as printed before
        assert G.stale_evidence_age_h(int(r["jobs_running"]) + int(r["jobs_paused"]), "none", t, NOW) == age, unit


def test_each_condition_keeps_a_row_dead(G):
    assert G.stale_evidence_age_h(0, "none", LO, NOW) == 36
    assert G.stale_evidence_age_h(0, "none", NOW - 2 * 3600, NOW) is None             # a fresh log: DEAD-AFTER-* stays
    assert G.stale_evidence_age_h(0, "none", NOW - 23 * 3600 - 59, NOW) is None       # under the threshold
    assert G.stale_evidence_age_h(0, "none", NOW - 24 * 3600, NOW) == 24              # at it
    assert G.stale_evidence_age_h(1, "none", LO, NOW) is None                         # a container exists
    assert G.stale_evidence_age_h(0, "cts", LO, NOW) is None                          # the newest log's kit dir holds a stage odb
    assert G.stale_evidence_age_h(0, "none", 0, NOW) is None                          # no log time


def test_the_audit_wires_it_into_the_no_error_branch_only():
    src = (FLEET / "gap_audit.py").read_text()
    assert "age = stale_evidence_age_h(len(act), newest_dir_stage, newest_log_t, NOW)" in src
    assert 'cls = "STALE-EVIDENCE-%s"' in src and "newest log %d h old, no container, no stage odb" in src
    i = src.index('cls = "STALE-EVIDENCE-%s"')
    assert src.index("GRT-OVERFLOW-STOP") < i and src.index("elif fails:") < i      # a real blocker (GRT stop, FAIL_ marker, error line) is not rewritten
    assert "newest_dir_stage = st; newest_log_t" in src                               # the stage is that of the dir the newest log came from
    assert 'cls = "DEAD-AFTER-%s-NO-ERROR-LINE" % done.upper()' in src               # the fresh-log case keeps its class
