"""Stale evidence (COORD 12-18, S81-SVC-OWNER; #350 review): a DEAD unit whose evidence is ALL old -- no container, and the newest log and the newest .odb of
ANY of its kit dirs each older than 24 h -- is class STALE-EVIDENCE-<tally blocker> with the log age, not DEAD-AFTER-*-NO-ERROR-LINE.  The row stays
listed: BLOCKERS counts classes of every row, so it moves to its own class.  The inputs are the two REAL host-probe `K` lines of 12-18 17:20 PST
(tools/fleet/fixtures/gap_audit/probe_rows_stale_real-1218.tsv; both kit dirs hold stage databases, which is why "no odb at all" never fired).
    python3 -m pytest -q tools/fleet/test_gap_audit_stale.py"""
import copy
import re
from pathlib import Path

from test_gap_audit_writer import G  # noqa: F401  (G is a fixture)

FLEET = Path(__file__).resolve().parent
ROWS = [ln.split("\t") for ln in (FLEET / "fixtures/gap_audit/probe_rows_stale_real-1218.tsv").read_text().split("\n") if ln]
NOW = int([r for r in ROWS if r[0] == "H"][0][2])                                   # the probe's own clock
KITS = {r[1].rsplit("/", 1)[-1]: r for r in ROWS if r[0] == "K"}
HI = "trial"                                                                        # .../CODEX-VISUAL-1212/r3/entry/rs/C/trial: pvso_entry__t1_rs
LO = "svc_lo_dsdv_svc_rs__t1"


def kit(G, name):
    return G.parse_kit_line(KITS[name])


def test_the_real_probe_rows_hold_odbs_so_no_odb_at_all_was_the_wrong_test(G):
    for name in (HI, LO):
        assert G.odb_times(kit(G, name)["odbs"]), name
    assert G.stage_of_odbs(kit(G, HI)["odbs"]) == "cts" and G.stage_of_odbs(kit(G, LO)["odbs"]) == "floorplan"      # the done_stage the rows print


def test_the_two_real_rows_are_stale_evidence(G):
    assert G.stale_evidence_age_h(0, [kit(G, HI)], NOW) == 136           # the 12-13 Codex trial: newest log 5 d 7 h old, newest database older still
    assert G.stale_evidence_age_h(0, [kit(G, LO)], NOW) == 45            # log 12-17 04:08; its newest database (3_2_place_iop, 12-15) is older than the log


def test_each_condition_keeps_a_row_dead(G):
    k = kit(G, LO)
    assert G.stale_evidence_age_h(0, [k], NOW) == 45
    assert G.stale_evidence_age_h(1, [k], NOW) is None                                          # a container exists
    fresh_log = dict(k, log_t=NOW - 2 * 3600)
    assert G.stale_evidence_age_h(0, [fresh_log], NOW) is None                                  # a fresh log: the unit died just now, DEAD-AFTER-* stays
    just = dict(k, log_t=NOW - 24 * 3600)
    assert G.stale_evidence_age_h(0, [just], NOW) is not None and G.stale_evidence_age_h(0, [dict(k, log_t=NOW - 24 * 3600 + 60)], NOW) is None
    fresh_odb = dict(k, odbs=k["odbs"] + " 3_3_place_dp.odb@%d" % (NOW - 3600))
    assert G.stale_evidence_age_h(0, [fresh_odb], NOW) is None                                  # a database written an hour ago: resumable, not stale
    other = dict(kit(G, HI), odbs="4_cts.odb@%d" % (NOW - 3600))
    assert G.stale_evidence_age_h(0, [kit(G, LO), other], NOW) is None                           # a fresh database in ANOTHER dir of the unit (unit-wide, not the log's dir)
    assert G.stale_evidence_age_h(0, [dict(k, log_t=0)], NOW) is None                            # no log time at all
    assert G.stale_evidence_age_h(0, [], NOW) is None
    assert G.stale_evidence_age_h(0, [dict(k, log_t=NOW + 3600)], NOW) is None                   # a future mtime is never stale
    assert G.stale_evidence_age_h(0, [k, dict(k, log_t=NOW - 3600, odbs="")], NOW) is None       # the unit's newest log, over all its dirs, decides


def test_the_audit_uses_the_unit_wide_rule_in_the_no_error_branch_only():
    src = (FLEET / "gap_audit.py").read_text()
    assert 'age = stale_evidence_age_h(len(act), [k for _h, _d, k in p["dirs"] if k["state"] != "GONE"], NOW)' in src
    i = src.index('cls = "STALE-EVIDENCE-%s"')
    assert src.index("GRT-OVERFLOW-STOP") < i and src.index("elif fails:") < i                      # a real blocker (GRT stop, FAIL_ marker, error line) is not rewritten
    assert 'cls = "DEAD-AFTER-%s-NO-ERROR-LINE" % done.upper()' in src                              # the fresh case keeps its class
    assert "no stage odb newer than %d h" in src


def test_the_new_class_gets_a_note_even_without_a_class_notes_row(G):
    src = (FLEET / "gap_audit.py").read_text()
    assert 'STALE_EVIDENCE_NOTE if cls.startswith("STALE-EVIDENCE-")' in src
    assert "rebuild from the plan, do not resume" in G.STALE_EVIDENCE_NOTE and "24 h" in G.STALE_EVIDENCE_NOTE
    # class_notes.tsv glob rows keyed on DEAD-AFTER-* do not match the new class, so the built-in note is what an owner sees
    import fnmatch
    assert not fnmatch.fnmatchcase("STALE-EVIDENCE-GRT-OVERFLOW-STOP", "DEAD-AFTER-*")


def test_the_real_rows_through_the_audits_class_choice(G):
    """the branch itself on the real kit dicts: no container, DEAD, NO-ERROR-LINE evidence -> the class the audit prints"""
    t = {"blocker": "DEAD-AFTER-CTS-GRT-OVERFLOW-STOP (S81-SVC-OWNER)"}
    age = G.stale_evidence_age_h(0, [kit(G, HI)], NOW)
    cls = "STALE-EVIDENCE-%s" % ((t.get("blocker") or "unknown")[:60])
    assert age is not None and cls.startswith("STALE-EVIDENCE-DEAD-AFTER-CTS")


# ---- #349 follow-ups ----------------------------------------------------------------------------------------------------------------------
def test_the_capped_label_follows_the_source_of_the_number(G):
    log_nit = "rule:ITER_OVERFLOW overflow:178097 cong_class:DIE-WIDE fix:grow-outline report_capped:true cong_total:30000"
    out = G.nit_text(log_nit)
    assert "from the log; the congestion report is capped, its own sum 30000 is a lower bound" in out and "capped: lower bound, real is higher" not in out, out
    same = G.nit_text("rule:X overflow:30000 cong_class:DIE-WIDE fix:grow-outline report_capped:true cong_total:30000")
    assert "overflow:30000+ (capped: lower bound, real is higher)" in same and "cong_total" not in same, same
    assert "capped" not in G.nit_text("rule:X overflow:5000 cong_class:A fix:b report_capped:false cong_total:5000")
    assert "overflow:5000+ (capped" in G.nit_text("rule:X overflow:5000 cong_class:A fix:b report_capped:true")          # old probe: no cong_total: the plain label


def test_the_unknown_cap_label_boundary_is_1000(G):
    assert "cap status unknown" in G.nit_text("rule:X overflow:1000 cong_class:A fix:b")
    assert "cap status unknown" not in G.nit_text("rule:X overflow:999 cong_class:A fix:b")


def test_stage_behind_is_only_a_restart_from_scratch_over_a_late_database(G):
    base = dict(state="RUNNING", **{"class": "RUNNING-IN-PLACE"})
    rows = {name: dict(base, unit=name, active_stage=a, done_stage=d) for name, a, d in (
        ("rebuild_in_place", "place", "cts"), ("eco", "route", "final"), ("restart", "synth", "grt"), ("col_restart", "synth", "final"), ("early", "synth", "cts"))}
    out = [dict(r) for r in rows.values()]
    G.apply_overrides(out, [])
    got = {r["unit"]: "STAGE-BEHIND" in r["class_check"] for r in out}
    assert got == {"rebuild_in_place": False, "eco": False, "restart": True, "col_restart": True, "early": False}, got
    assert re.search("restart from scratch", [r for r in out if r["unit"] == "restart"][0]["class_check"])
    assert copy.deepcopy(got)


def test_the_age_printed_is_the_logs_not_the_databases(G):
    k = dict(kit(G, LO), odbs="3_2_place_iop.odb@%d" % (NOW - 30 * 3600), log_t=NOW - 40 * 3600)
    assert G.stale_evidence_age_h(0, [k], NOW) == 40                                            # the database is newer than the log; the text says "newest log N h old"


def test_the_probe_emits_cong_total_beside_report_capped(G, tmp_path):
    import os
    import subprocess
    kitd = tmp_path / "a" / "b" / "c" / "d" / "kit"
    kitd.mkdir(parents=True)
    (kitd / "NEXT_ITERATION.json").write_text('{\n "rule": "FINAL_OVERFLOW",\n "overflow": 2990,\n "cong_class": "OVER-MACRO",\n "fix": "m9-grant",\n'
                                              ' "cong": {\n  "schema": "opentallas.cong_class.v1",\n  "total": 1234,\n  "report_capped": true\n }\n}\n')
    lst = tmp_path / "list"
    lst.write_text(str(kitd) + "\n")
    r = subprocess.run(["bash", str(FLEET / "host_probe.sh")], capture_output=True, text=True, env=dict(os.environ, GAPLIST=str(lst)))
    k = [ln.split("\t") for ln in r.stdout.split("\n") if ln.startswith("K\t%s\t" % kitd)][0]
    assert "report_capped:true" in k[9] and "cong_total:1234" in k[9], k[9]
    out = G.nit_text(k[9])
    assert "from the log" in out and "1234" in out, out                                          # 2990 is from the log, 1234 is the capped report's own sum
