"""PG-AUDIT 12-03: physical PG connectivity is an automatic sign-off check (checks.pg_connectivity).  OWNER 12-03: it
blocks only a macro supply pin shape in an unconnected island without a block terminal; all else is report-only.

testdata/pg_connectivity/*.log are the real PGCHK / PSM lines of pg_connectivity.tcl on routed DBs:
  unpowered_col_pv858fb2ba.log  s81 col_h9_r2 pv858fb2ba ODB sha256 326a8bea15b9..: both COL3 macros have no via -> FAIL
  powered_hd_tile.log           s81_head hd_tile ODB sha256 651e96a43619..: 901229 instances, 5 macros -> PASS
  census_cap_ld_636f4c67.log    s81 cap_ld core ODB sha256 1bc3686680ac..: 122 dont_touch clock-buffer supply ITerms
                                open in the DB, 0 after the in-memory global connect -> PASS
The island fixtures are synthetic geometry dumps in the isl_<net>.tsv form of pg_connectivity.tcl.
No docker: run() is driven with a fake docker command."""
import json
import os
import re
import stat
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "fleet"))
import pg_connectivity as PGC  # noqa: E402
import signoff  # noqa: E402
import signoff_profile as SP  # noqa: E402
from test_signoff import record  # noqa: E402

DATA = HERE / "testdata" / "pg_connectivity"
UNPOWERED = (DATA / "unpowered_col_pv858fb2ba.log").read_text()
POWERED = (DATA / "powered_hd_tile.log").read_text()

SYN_PASS = """PGCHK NET VSS GROUND sshapes=10 bterms=1 iterms=4
PGCHK NET VDD POWER sshapes=10 bterms=1 iterms=4
PGCHK INSTS total=4 macros=1 macros_without_supply_pin=0 open_macro_supply_iterms=0 open_stdcell_supply_iterms=0
PGCHK PSM net=VSS mode=bterm rc=0 msg=1
PGCHK PSM net=VDD mode=bterm rc=0 msg=1
PGCHK VERDICT PASS
"""
SYN_FAIL = """PGCHK NET VSS GROUND sshapes=10 bterms=1 iterms=4
PGCHK NET VDD POWER sshapes=10 bterms=1 iterms=4
PGCHK INSTS total=4 macros=1 macros_without_supply_pin=0 open_macro_supply_iterms=0 open_stdcell_supply_iterms=0
PGCHK PSM net=VSS mode=bterm rc=0 msg=1
[WARNING PSM-0039] Unconnected instance u_core/VDD at location (1.000um, 2.000um).
[ERROR PSM-0069] Check connectivity failed on VDD.
PGCHK PSM net=VDD mode=bterm rc=1 msg=PSM-0069
PGCHK VERDICT FAIL psm_VDD_unconnected
"""


@pytest.fixture(autouse=True)
def _env(monkeypatch):
    for k in ("OT_SIGNOFF_PROFILE", "OT_DIE_PERIOD_PS", "OT_FLOW_TAG"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("OT_AUTO_EXPORT", "0")


def new_record(result):
    """a record of a new sign-off run in which every other check passes, carrying the PG connectivity result"""
    rec = record()
    rec["policy"]["pg_connectivity"] = "required"
    if result is not None:
        rec["pg_connectivity"] = result
    return rec


def pg_reasons(rec):
    return [r for r in rec["reasons"] if r.startswith("pg_connectivity:")]


# ---- (i) failing control: the one blocking defect ------------------------------------------------------------------
def col_islands():
    """the real isl_VDD.tsv of col pv858fb2ba (VSS of the same two macros is judged from the same file here)"""
    a = PGC.analyze("VDD", (DATA / "isl_col_pv858fb2ba_VDD.tsv").read_text())
    return dict(VDD=a, VSS=a)


def unpowered_result():
    return PGC.parse(UNPOWERED, 0, islands=col_islands())


def info_only(rec, found):
    """the record's verdict is that of the same record without the PG result, and the finding is recorded"""
    assert rec["verdict"] == "SIGNED" and not pg_reasons(rec), rec["reasons"]
    c = rec["checks"]["pg_connectivity"]
    assert c["verdict"] == ("PASS" if found == "PASS" else "REPORT") and c["finding_verdict"] == found and not c["blocking"]
    j = SP.judge(rec)
    assert j["verdict"] == "SIGNED" and "pg_connectivity" not in j["gates"]
    again = signoff.evaluate(rec)                                                    # re-judging is stable
    assert again["verdict"] == "SIGNED" and again["checks"]["pg_connectivity"]["finding_verdict"] == found
    assert SP.pg_connectivity_problem(dict(reasons=rec["reasons"], checks=rec["checks"])) is None
    return c


def test_real_unpowered_column_is_the_blocking_defect():
    r = unpowered_result()
    assert r["verdict"] == "FAIL" and r["blocking"] and r["reason"].startswith(PGC.BLOCK_MARK)
    assert {d["inst"] for d in r["blocking_defects"]} == {"u_bound.u_u_e13e.u_view.u_c", "u_bound.u_u_e13w.u_view.u_c"}
    assert r["tcl_verdict"] == "FAIL" and r["errors"] == [] and r["macros"] == 75
    # the logical census of that DB is clean: only the physical check sees the unpowered COL3 macros
    assert r["open_macro_supply_iterms"] == 0 and r["open_stdcell_supply_iterms"] == 0
    assert any("u_u_e13w.u_view.u_c/VDD" in x for x in r["unconnected_instances"])
    assert 0 < len(r["unconnected_nodes"]) <= PGC.FIRST_N <= r["unconnected_node_messages"]


@pytest.mark.parametrize("profile", ["minimal", "legacy"])
def test_unpowered_macro_is_not_signed_although_every_other_check_passes(monkeypatch, profile):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", profile)
    assert signoff.evaluate(record())["verdict"] == "SIGNED"                     # the same record without the PG result
    rec = signoff.evaluate(new_record(unpowered_result()))
    assert rec["verdict"] == "NOT SIGNED" and rec["checks"]["pg_connectivity"]["verdict"] == "FAIL"
    assert len(rec["reasons"]) == 1 and rec["reasons"][0].startswith("pg_connectivity: FAIL " + PGC.BLOCK_MARK)
    assert signoff.evaluate(rec)["verdict"] == "NOT SIGNED"
    del rec["pg_connectivity"]                                                    # the stored check alone still blocks
    assert signoff.evaluate(rec)["verdict"] == "NOT SIGNED"


def test_unpowered_macro_is_never_counted():
    import count_signoff as CS
    import rejudge_minimal as RM
    rec = signoff.evaluate(new_record(unpowered_result()))
    assert SP.judge(rec)["gates"]["pg_connectivity"] == "FAIL" and not CS.counts_signed(rec)
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import auto_export as AE
    assert not AE.r_minimal_pass(rec) and not AE.metadata_only_pass(rec)
    stale = dict(rec, verdict="SIGNED", reasons=[])                              # a verdict string never overrides the check
    assert SP.judge(stale)["verdict"] == "NOT SIGNED" and not CS.counts_signed(stale)
    assert SP.judge(RM.compact(rec))["verdict"] == "NOT SIGNED"
    summary = dict(drc=0, tt_wns=10.0, internal_hold=rec["internal_hold"],       # autopilot job summaries carry reasons only
                   reasons=rec["reasons"])
    assert any(r.startswith("pg_connectivity: FAIL") for r in SP.judge(summary)["reasons"])


@pytest.mark.parametrize("log", [UNPOWERED, SYN_FAIL], ids=["real", "synthetic"])
def test_unconnected_without_an_island_analysis_is_report_only(log):
    r = PGC.parse(log, 0)
    assert r["verdict"] == "FAIL" and not r["blocking"]
    info_only(signoff.evaluate(new_record(r)), "FAIL")


@pytest.mark.parametrize("line,reason", [
    ("PGCHK INSTS total=4 macros=1 macros_without_supply_pin=0 open_macro_supply_iterms=2 open_stdcell_supply_iterms=0",
     "open_macro_supply_iterms=2"),
    ("PGCHK INSTS total=4 macros=1 macros_without_supply_pin=0 open_macro_supply_iterms=0 open_stdcell_supply_iterms=7",
     "open_stdcell_supply_iterms=7"),
    ("PGCHK INSTS total=4 macros=1 macros_without_supply_pin=1 open_macro_supply_iterms=0 open_stdcell_supply_iterms=0",
     "macros_without_supply_pin=1")])
def test_census_defects_fail_even_with_a_pass_line(line, reason):
    log = "\n".join(line if x.startswith("PGCHK INSTS") else x for x in SYN_PASS.splitlines())
    r = PGC.parse(log, 0)
    assert r["verdict"] == "FAIL" and reason in r["reason"] and not r["blocking"]
    info_only(signoff.evaluate(new_record(r)), "FAIL")


def test_net_without_block_terminal_is_report_only():
    log = SYN_PASS.replace("net=VDD mode=bterm", "net=VDD mode=noterm").replace(
        "VERDICT PASS", "VERDICT FAIL net_VDD_has_no_block_terminal")
    r = PGC.parse(log, 0)
    assert r["verdict"] == "FAIL" and "net_VDD_has_no_block_terminal" in r["reason"]
    info_only(signoff.evaluate(new_record(r)), "FAIL")


# ---- (ii) a check that did not run is report-only ------------------------------------------------------------------------------------------------
def _drop(prefix):
    return "\n".join(x for x in SYN_PASS.splitlines() if not x.startswith(prefix))


@pytest.mark.parametrize("log,rc", [
    ("", 0), ("", 1), ("Error: pg_connectivity.tcl, can't read file\n", 1), (SYN_PASS, 137),
    (_drop("PGCHK VERDICT"), 0), (_drop("PGCHK INSTS"), 0), (_drop("PGCHK PSM net=VDD"), 0), (_drop("PGCHK PSM"), 0),
    (SYN_PASS + "PGCHK VERDICT PASS\n", 0),
    (SYN_PASS.replace("net=VDD mode=bterm rc=0 msg=1", "net=VDD mode=bterm rc=1 msg=PSM-0025")
             .replace("VERDICT PASS", "VERDICT FAIL psm_VDD_unconnected"), 0)],
    ids=["empty", "crash", "tcl-error", "killed", "no-verdict", "no-census", "one-net-unchecked", "no-psm",
         "two-verdicts", "other-psm-error"])
def test_not_run_is_report_only(log, rc):
    r = PGC.parse(log, rc)
    assert r["verdict"] == "NOT RUN" and r["reason"].startswith("ERROR: ")
    info_only(signoff.evaluate(new_record(r)), "NOT RUN")


def test_measured_defect_before_a_crash_still_blocks():
    r = PGC.parse(UNPOWERED.split("PGCHK VERDICT")[0], 137, islands=col_islands())
    assert r["verdict"] == "FAIL" and r["blocking"]
    assert signoff.evaluate(new_record(r))["verdict"] == "NOT SIGNED"


@pytest.mark.parametrize("result", [None, {}, dict(verdict="OK"), dict(verdict=None), "PASS"])
def test_required_without_a_valid_result_is_report_only(result):
    rec = signoff.evaluate(new_record(result))
    info_only(rec, "NOT RUN")
    assert SP.judge(dict(rec, checks={k: v for k, v in rec["checks"].items() if k != "pg_connectivity"},
                         reasons=[]))["verdict"] == "SIGNED"


@pytest.mark.parametrize("old", [dict(verdict="FAIL", reason="open_stdcell_supply_iterms=122"),
                                 dict(verdict="NOT RUN", reason="ERROR: openroad rc 137")])
def test_records_of_the_first_gate_are_rejudged_report_only(old):
    """checks written by main 94471dbd2b61 (fail closed, no `blocking` field) no longer block"""
    rec = record()
    rec["policy"]["pg_connectivity"] = "required"
    rec.setdefault("checks", {})["pg_connectivity"] = old
    assert SP.pg_connectivity_problem(dict(rec, reasons=[f"pg_connectivity: {old['verdict']} {old['reason']}"])) is None
    info_only(signoff.evaluate(rec), old["verdict"])


def _fake_docker(tmp_path, log, rc=0):
    d = tmp_path / "docker"
    (tmp_path / "fake.log").write_text(log)
    d.write_text(f"#!/bin/sh\necho \"$@\" > {tmp_path}/argv\ncat {tmp_path}/fake.log\nexit {rc}\n")
    d.chmod(d.stat().st_mode | stat.S_IXUSR)
    return str(d)


def test_run_writes_evidence_and_mounts_the_routed_db(tmp_path):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"db")
    r = signoff.run_pg_connectivity(dict(odb=str(odb), base=str(tmp_path)), tmp_path / "out",
                                    docker=_fake_docker(tmp_path, SYN_FAIL))
    od = tmp_path / "out" / "pg_connectivity"
    assert r["verdict"] == "FAIL" and r["odb_sha256"] == PGC._sha256(odb)
    assert r["tcl_sha256"] == PGC._sha256(od / PGC.TCL_NAME) == signoff.PG_CONNECTIVITY_TCL_SHA256
    assert Path(r["log"]).read_text() == SYN_FAIL and (od / "pg_connectivity.tcl").is_file()
    argv = (tmp_path / "argv").read_text()
    assert f"{odb}:/input.odb:ro" in argv and "/out/pg_connectivity.tcl" in argv and signoff.OPENROAD in argv


@pytest.mark.parametrize("case", ["no-db", "no-docker", "docker-fails", "helper-crashes"])
def test_run_never_raises_and_a_broken_run_is_report_only(tmp_path, monkeypatch, case):
    odb = tmp_path / "6_final.odb"
    if case != "no-db":
        odb.write_bytes(b"db")
    docker = str(tmp_path / "missing") if case == "no-docker" else _fake_docker(tmp_path, "", 125)
    if case == "helper-crashes":
        monkeypatch.setattr(PGC, "run", lambda *a, **k: 1 / 0)
    r = signoff.run_pg_connectivity(dict(odb=str(odb), base=str(tmp_path)), tmp_path / "out", docker=docker)
    assert r["verdict"] == "NOT RUN" and "ERROR" in r["reason"]
    info_only(signoff.evaluate(new_record(r)), "NOT RUN")


@pytest.mark.parametrize("log,verdict", [(SYN_PASS, "PASS"), (SYN_FAIL, "FAIL"), ("", "NOT RUN")])
def test_cmd_run_runs_the_check_automatically(tmp_path, monkeypatch, log, verdict):
    (tmp_path / "constraint.sdc").write_text("create_clock -name clk -period 833.0 [get_ports {ck}]\n")
    (tmp_path / "6_final.odb").write_bytes(b"db")
    corners = record()["corners"]
    monkeypatch.setattr(signoff, "find_base", lambda _: tmp_path)
    monkeypatch.setattr(signoff, "discover", lambda *a, **kw: dict(
        base=str(tmp_path), odb=str(tmp_path / "6_final.odb"), sdc=str(tmp_path / "constraint.sdc"), design="blk",
        kit=None, spef=None, sdc_lint_ctx=None, final_v=None))
    for name, value in (("require_signoff_bundle", None), ("ensure_flow_tag", ""), ("hard_core_latency_contract", None),
                        ("_git_head", "t"), ("publish_etms", {}), ("run_sdc_lint", dict(verdict="PASS")),
                        ("run_face_guard", dict(verdict="PASS")), ("route_counts", dict(drc=0, antenna_nets=0)),
                        ("latch_swap_check", None), ("collect_related_pairs", None), ("stamp_flow_tag", None),
                        ("auto_export_enqueue", None)):
        monkeypatch.setattr(signoff, name, lambda *a, _v=value, **k: _v)
    monkeypatch.setattr(signoff, "run_corner", lambda c, *a, **k: corners[c])
    out = tmp_path / "out"
    rc = signoff.main(["run", "--run-dir", str(tmp_path), "--out", str(out), "--docker", _fake_docker(tmp_path, log)])
    rec = json.loads((out / "signoff.json").read_text())
    assert rec["policy"]["pg_connectivity"] == "required"
    assert rec["pg_connectivity"]["verdict"] == verdict
    assert rec["checks"]["pg_connectivity"]["verdict"] == ("PASS" if verdict == "PASS" else "REPORT")
    assert not pg_reasons(rec) and rec["checks"]["pg_connectivity"]["finding_verdict"] == verdict
    # `signoff.py verdict` on the written record keeps the check
    assert signoff.main(["verdict", str(out / "signoff.json")]) == (0 if rec["verdict"] == "SIGNED" else 1)


# ---- (iii) passing control, old records -------------------------------------------------------------------------------
@pytest.mark.parametrize("profile", ["minimal", "legacy"])
@pytest.mark.parametrize("log", [POWERED, SYN_PASS], ids=["real", "synthetic"])
def test_passing_control_stays_signed(monkeypatch, profile, log):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", profile)
    r = PGC.parse(log, 0)
    assert r["verdict"] == "PASS" and r["reason"] is None
    rec = signoff.evaluate(new_record(r))
    assert rec["verdict"] == "SIGNED", rec["reasons"]
    assert rec["checks"]["pg_connectivity"]["verdict"] == "PASS"
    assert signoff.evaluate(rec)["verdict"] == "SIGNED"                          # re-judging is stable
    del rec["pg_connectivity"]                                                   # the check alone is enough on re-judge
    assert signoff.evaluate(rec)["checks"]["pg_connectivity"]["verdict"] == "PASS"


def test_record_from_before_the_gate_is_rejudged_unchanged():
    rec = signoff.evaluate(record())
    assert rec["verdict"] == "SIGNED" and "pg_connectivity" not in rec["checks"]
    assert SP.pg_connectivity_problem(rec) is None and "pg_connectivity" not in SP.judge(rec)["gates"]


# ---- (iv) bundle -----------------------------------------------------------------------------------------------------
def test_bundle_ships_the_checker(tmp_path):
    for name in ("pg_connectivity.py", "pg_connectivity.tcl"):
        assert name in signoff.SIGNOFF_BUNDLE                          # a missing checker never blocks
    signoff.copy_signoff_bundle(tmp_path / "kit")
    assert (tmp_path / "kit" / "pg_connectivity.py").is_file() and (tmp_path / "kit" / "pg_connectivity.tcl").is_file()


def test_tcl_keeps_the_output_contract():
    t = (HERE / "pg_connectivity.tcl").read_text()
    for token in ("read_db $::env(PG_ODB)", "PGCHK NET ", "PGCHK INSTS ", "PGCHK PSM net=", "PGCHK VERDICT PASS",
                  "check_power_grid"):
        assert token in t


# ---- GATE2 ruling 2: census-only (cells inserted after the flow's last global connect) --------------------------------
CAP_LD = (DATA / "census_cap_ld_636f4c67.log").read_text()


def census_record(result, open_terms):
    """a new record whose corner sessions measured `open_terms` unbound supply terminals on the database as written"""
    rec = new_record(result)
    for c in rec["corners"].values():
        c.update(pg_open=open_terms, pg_terms=31986, pg_first_open="clkbuf_leaf_2_clk/VDD")
    return rec


@pytest.mark.parametrize("profile", ["minimal", "legacy"])
def test_census_only_db_passes_after_global_connect_with_both_numbers(monkeypatch, profile):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", profile)
    r = PGC.parse(CAP_LD, 0)
    assert r["verdict"] == "PASS" and not r["blocking"], r["reason"]
    assert (r["open_before_global_connect"], r["open_after"], r["supply_iterms_connected_by_signoff"]) == (122, 0, 122)
    rec = signoff.evaluate(census_record(r, 122))
    assert rec["verdict"] == "SIGNED", rec["reasons"]
    c = rec["checks"]["pg_connectivity"]
    assert (c["open_before_global_connect"], c["open_after"], c["supply_iterms_connected_by_signoff"]) == (122, 0, 122)
    assert rec["checks"]["pg"]["verdict"] == "PASS" and rec["checks"]["pg"]["open_terms_in_database"] == 122
    assert signoff.evaluate(rec)["verdict"] == "SIGNED" and SP.judge(rec)["verdict"] == "SIGNED"


@pytest.mark.parametrize("open_terms", [121, 123])
def test_corner_census_is_only_answered_for_exactly_the_connected_terms(open_terms):
    rec = signoff.evaluate(census_record(PGC.parse(CAP_LD, 0), open_terms))
    c = rec["checks"]["pg"]
    assert rec["verdict"] == "SIGNED" and (c["verdict"], c["finding_verdict"]) == ("REPORT", "FAIL")


@pytest.mark.parametrize("profile", ["minimal", "legacy"])
def test_census_only_without_pg_connectivity_leaves_the_verdict(monkeypatch, profile):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", profile)
    base = signoff.evaluate(record())["verdict"]
    rec = census_record(None, 122)                       # required, but no result at all
    del rec["policy"]["pg_connectivity"]                 # and a record from before the gate
    for r in (rec, census_record(None, 122)):
        r = signoff.evaluate(r)
        assert r["verdict"] == base == "SIGNED" and not r["reasons"]
        assert r["checks"]["pg"]["open_terms"] == 122 and r["checks"]["pg"]["verdict"] == "REPORT"
        j = SP.judge(r)
        assert j["verdict"] == "SIGNED" and any(a.startswith("pg: report-only FAIL open_terms 122") for a in j["advisories"])


def test_run_records_why_a_missing_checker_did_not_run(tmp_path, monkeypatch):
    monkeypatch.setitem(sys.modules, "pg_connectivity", None)           # import fails, as in a bundle without it
    r = signoff.run_pg_connectivity(dict(odb=str(tmp_path / "x.odb"), base=str(tmp_path)), tmp_path / "out")
    assert r["verdict"] == "NOT RUN" and "pg_connectivity" in r["reason"]
    rec = signoff.evaluate(new_record(r))
    c = rec["checks"]["pg_connectivity"]
    assert rec["verdict"] == "SIGNED" and c["verdict"] == "REPORT" and c["reason"] == r["reason"]


@pytest.mark.parametrize("old,new,reason", [
    ("open_stdcell_after=0", "open_stdcell_after=4", "open_stdcell_supply_iterms=4"),
    ("PGCHK GC rules", "PGCHK XX rules", "open_stdcell_supply_iterms=122"),            # no connect step ran
    ("open_macro_supply_iterms=0 open_stdcell", "open_macro_supply_iterms=2 open_stdcell", "open_macro_supply_iterms=2"),   # GC line inconsistent
    ("PGCHK VERDICT PASS", "PGCHK GC_ERROR boom\nPGCHK VERDICT FAIL global_connect_error", "global_connect_error")])
def test_census_findings_are_report_only_and_do_not_answer_the_corner_census(old, new, reason):
    r = PGC.parse(CAP_LD.replace(old, new), 0)
    assert r["verdict"] == "FAIL" and reason in r["reason"] and not r["blocking"]
    info_only(signoff.evaluate(new_record(r)), "FAIL")
    rec = signoff.evaluate(census_record(r, 122))                  # checks.pg (FLOW 10-26) is its own, older gate
    assert rec["checks"]["pg"]["finding_verdict"] == "FAIL" and rec["verdict"] == "SIGNED" and not rec["reasons"]


def test_inconsistent_connect_line_never_passes():
    r = PGC.parse(CAP_LD.replace("open_stdcell_before=122", "open_stdcell_before=7"), 0)
    assert r["verdict"] == "FAIL" and r["errors"] == ["inconsistent PGCHK GC line"] and r["open_after"] == 122
    assert not r["blocking"]


# ---- GATE2 ruling 1: islands, floating shapes, die obligation ---------------------------------------------------------
STRAP = ("M7", 14784, 58320, 15072, 1030320)       # a block-terminal strap on the island
PIN = ("M6", 6980, 60624, 1854940, 60912)          # a macro VSS pin shape under it
VIA = [("M6", 14784, 60624, 15072, 60912), ("M7", 14784, 60624, 15072, 60912)]
STUB = ("M5", 1596084, 56160, 1596204, 56183)
MAIN_B = ("M9", 0, 0, 500, 500)                    # a terminal box in the component PSM reached


def _l(tag, r):
    return "\t".join([tag, r[0], *map(str, r[1:])])


def dump(shapes=(STRAP, PIN), vias=(VIA,), bterms=(STRAP, MAIN_B), pins=((("u_phy", "serdes", 1, "VSS", 1), PIN),),
         insts=(("u_phy", "serdes", 1),), signals=(), scan="done"):
    out = ["DBU\t1000", *[_l("U", s) for s in shapes],
           *["V\t" + "\t".join("\t".join(map(str, r)) for r in v) for v in vias], *[_l("B", b) for b in bterms],
           *["\t".join(["P", *map(str, p), r[0], *map(str, r[1:])]) for p, r in pins],
           *["\t".join(["I", *map(str, i)]) for i in insts],
           *["\t".join(["S", n, r[0], *map(str, r[1:])]) for n, r in signals], f"Z\tsignal={scan}", f"END\t{len(shapes)}"]
    return "\n".join(out) + "\n"



def isl_result(kit=None, **kw):
    a = PGC.analyze("VDD", dump(**kw))
    r = PGC.parse(SYN_FAIL, 0, islands=dict(VDD=a))
    if r.get("die_obligations"):
        r["die_obligation_binding"] = PGC.kit_binding(kit)
    return PGC.apply_obligation(r, kit)


def mk_kit(tmp_path):
    k = tmp_path / "kit"
    k.mkdir()
    (k / "freeze.json").write_text(json.dumps(dict(type="blk_sd")))
    (k / "kit_plan.json").write_text(json.dumps(dict(schema="opentallas.die_plan.v1")))
    return k


def evidence(k, **over):
    e = dict(schema=PGC.OBLIGATION_SCHEMA, block_type="blk_sd", die_plan_sha256=PGC._sha256(k / "kit_plan.json"),
             tool="tools/die_plan/x.py", tool_sha="0123abcd", block_instances_checked=2,
             nets=[dict(net="VDD", boxes=[dict(layer="M7", bbox_um=[14.784, 58.32, 15.072, 1030.32], result="TIED")])])
    e.update(over)
    (k / PGC.OBLIGATION_NAME).write_text(json.dumps(e))


def signed_with(result, kit):
    rec = new_record(result)
    rec["inputs"] = dict(rec.get("inputs") or {}, kit=str(kit) if kit else None)
    return rec


def test_terminal_island_is_listed_as_information_and_signs_without_evidence(tmp_path):
    k = mk_kit(tmp_path)
    r = isl_result(k)
    assert r["verdict"] == "FAIL" and r["reason"].startswith("die_obligation_unproven") and not r["blocking"]
    (o,) = r["die_obligations"]
    assert o["net"] == "VDD" and o["shapes"] == 2 and o["macro_instances"] == [dict(inst="u_phy", master="serdes")]
    assert o["boxes"] == [dict(layer="M7", bbox_um=[14.784, 58.32, 15.072, 1030.32])]
    c = info_only(signoff.evaluate(signed_with(r, k)), "FAIL")
    assert c["die_obligations"] == r["die_obligations"]


@pytest.mark.parametrize("profile", ["minimal", "legacy"])
def test_island_with_tied_evidence_records_it(tmp_path, monkeypatch, profile):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", profile)
    monkeypatch.delenv("OT_PG_DIE_OBLIGATION", raising=False)
    k = mk_kit(tmp_path)
    evidence(k)
    r = isl_result(k)
    assert r["verdict"] == PGC.PASS_DIE, r["reason"]
    rec = signoff.evaluate(signed_with(r, k))
    assert rec["verdict"] == "SIGNED", rec["reasons"]
    c = rec["checks"]["pg_connectivity"]
    assert c["finding_verdict"] == PGC.PASS_DIE and c["die_obligations"] and c["die_obligation_evidence"]["sha256"]
    (k / PGC.OBLIGATION_NAME).unlink()                          # the accepted evidence travels inside the record
    assert signoff.evaluate(rec)["checks"]["pg_connectivity"]["finding_verdict"] == PGC.PASS_DIE


def test_evidence_written_after_the_signoff_run_is_picked_up_on_rejudge(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_PG_DIE_OBLIGATION", raising=False)
    k = mk_kit(tmp_path)
    rec = signoff.evaluate(signed_with(isl_result(k), k))
    assert rec["checks"]["pg_connectivity"]["finding_verdict"] == "FAIL"
    evidence(k)
    assert signoff.evaluate(rec)["checks"]["pg_connectivity"]["finding_verdict"] == PGC.PASS_DIE


def _tied(result="TIED", box=(14.784, 58.32, 15.072, 1030.32), net="VDD"):
    return [dict(net=net, boxes=[dict(layer="M7", bbox_um=list(box), result=result)])]


@pytest.mark.parametrize("over", [
    dict(nets=_tied("NOT_TIED")), dict(nets=_tied("UNKNOWN")), dict(nets=_tied(box=(23.424, 58.32, 23.712, 1030.32))),
    dict(nets=_tied(net="VSS")), dict(nets=[]), dict(die_plan_sha256="0" * 64), dict(block_type="other"),
    dict(tool_sha=""), dict(block_instances_checked=0), dict(schema="x")],
    ids=["not-tied", "unknown", "other-box", "other-net", "no-nets", "plan-mismatch", "type-mismatch", "no-tool-sha",
         "no-instances", "schema"])
def test_bad_evidence_is_not_accepted_and_stays_report_only(tmp_path, monkeypatch, over):
    monkeypatch.delenv("OT_PG_DIE_OBLIGATION", raising=False)
    k = mk_kit(tmp_path)
    evidence(k, **over)
    r = isl_result(k)
    assert r["verdict"] == "FAIL" and "die_obligation_unproven" in r["reason"]
    info_only(signoff.evaluate(signed_with(r, k)), "FAIL")


@pytest.mark.parametrize("kw", [
    dict(bterms=(MAIN_B,)),                                                         # COL3: macro pins on no terminal
    dict(bterms=(MAIN_B,), insts=()),                                               # cbx_q10: shapes only
    dict(bterms=(MAIN_B,), vias=())], ids=["col3", "cbx_q10", "pin-shape-alone"])
def test_macro_pin_on_no_terminal_is_not_signed_regardless_of_any_evidence(tmp_path, monkeypatch, kw):
    monkeypatch.delenv("OT_PG_DIE_OBLIGATION", raising=False)
    k = mk_kit(tmp_path)
    evidence(k)
    r = isl_result(k, **kw)
    assert r["verdict"] == "FAIL" and r["blocking"] and r["blocking_defects"][0]["inst"] == "u_phy"
    assert signoff.evaluate(signed_with(r, k))["verdict"] == "NOT SIGNED"


@pytest.mark.parametrize("kw,problem", [
    (dict(shapes=(STUB,), vias=(), pins=(), insts=(), signals=(("n1", STUB),)), "floating shape touches signal net n1"),
    (dict(shapes=(STUB,), vias=(), pins=((("u9", "BUF", 0, "VDD", 1), STUB),), insts=()), "floating shape touches pin u9/VDD"),
    (dict(shapes=(STUB,), vias=(), pins=((("u_m", "ram", 1, "A", 0), STUB),), insts=()), "floating shape touches pin u_m/A"),
    (dict(shapes=(STUB,), vias=(), pins=(), insts=(), scan="skipped"), "scan skipped"),
    (dict(insts=(("u_phy", "serdes", 1), ("u_lost", "BUF", 0))), "unconnected instance u_lost"),
    (dict(bterms=(STRAP,)), "no block-terminal box in the component PSM reached"),
    (dict(bterms=()), "net has no block-terminal box")],
    ids=["signal-short", "std-cell-pin", "macro-signal-pin", "scan-skipped", "lost-instance", "psm-start", "no-terminal"])
def test_other_findings_are_report_only(tmp_path, monkeypatch, kw, problem):
    monkeypatch.delenv("OT_PG_DIE_OBLIGATION", raising=False)
    r = isl_result(None, **kw)
    assert any(problem in x for x in r["island_problems"]), r.get("island_problems")
    assert not r["blocking"]
    info_only(signoff.evaluate(new_record(r)), "FAIL")


def test_real_unpowered_column_stays_blocking_with_an_evidence_file(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_PG_DIE_OBLIGATION", raising=False)
    k = mk_kit(tmp_path)
    evidence(k)
    r = PGC.apply_obligation(unpowered_result(), k)
    assert r["blocking"] and signoff.evaluate(signed_with(r, k))["verdict"] == "NOT SIGNED"


def test_pin_free_floating_stub_is_informational(tmp_path):
    r = isl_result(None, shapes=(STUB,), vias=(), pins=(), insts=(), bterms=(MAIN_B,))
    assert r["verdict"] == "PASS", r["reason"]
    f = r["floating_shapes"]["VDD"]
    assert f["components"] == 1 and f["layers"] == {"M5": 1} and f["area_um2"] == pytest.approx(0.00276)
    assert f["boxes"] == [dict(layer="M5", bbox_um=[1596.084, 56.16, 1596.204, 56.183])]
    rec = signoff.evaluate(new_record(r))
    assert rec["verdict"] == "SIGNED" and rec["checks"]["pg_connectivity"]["floating_shapes"]
    assert rec["checks"]["pg_connectivity"]["verdict"] == "PASS"


def test_stub_does_not_hide_another_measured_defect():
    a = PGC.analyze("VDD", dump(shapes=(STUB,), vias=(), pins=(), insts=(), bterms=(MAIN_B,)))
    log = SYN_FAIL.replace("macros_without_supply_pin=0", "macros_without_supply_pin=1")
    r = PGC.parse(log, 0, islands=dict(VDD=a))
    assert r["verdict"] == "FAIL" and "macros_without_supply_pin=1" in r["reason"]


@pytest.mark.parametrize("text", ["", "DBU\t1000\n", dump().replace("END\t2", "END\t3"), dump().replace("Z\tsignal=done\n", "")],
                         ids=["empty", "header-only", "count", "no-scan-line"])
def test_incomplete_dump_never_resolves(text):
    with pytest.raises(ValueError):
        PGC.analyze("VDD", text)


@pytest.mark.parametrize("with_dump", [True, False])
def test_run_classifies_the_dump_written_by_the_tool(tmp_path, with_dump):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"db")
    d = tmp_path / "docker"
    (tmp_path / "fake.log").write_text(SYN_FAIL)
    (tmp_path / "isl.tsv").write_text(dump(shapes=(STUB,), vias=(), pins=(), insts=(), bterms=(MAIN_B,)))
    cp = f"cp {tmp_path}/isl.tsv {tmp_path}/out/pg_connectivity/isl_VDD.tsv\n" if with_dump else ""
    d.write_text(f"#!/bin/sh\n{cp}cat {tmp_path}/fake.log\n")
    d.chmod(0o755)
    r = PGC.run(odb, tmp_path / "out", "img", "openroad", docker=str(d))
    assert r["verdict"] == ("PASS" if with_dump else "FAIL"), r["reason"]


# ---- GATE2: flows and the no-geometry-change digest -------------------------------------------------------------------
def test_geometry_digest_ignores_connectivity_only(tmp_path):
    import pg_geom_digest as D
    base = ("DESIGN t ;\nCOMPONENTS 1 ;\n- u1 BUF + PLACED ( 0 0 ) N ;\nEND COMPONENTS\nSPECIALNETS 1 ;\n"
            "- VDD ( * VDD ) + USE POWER\n  + ROUTED M1 18 ( 0 0 ) ( 100 0 ) ;\nEND SPECIALNETS\nEND DESIGN\n")
    (tmp_path / "a").write_text(base)
    (tmp_path / "b").write_text(base.replace("( * VDD )", "( u1 VDD )"))
    (tmp_path / "c").write_text(base.replace("( 100 0 )", "( 101 0 )"))
    a, b, c = (D.digest(tmp_path / x) for x in "abc")
    assert a["geometry_sha256"] == b["geometry_sha256"] != c["geometry_sha256"]
    assert a["supply_connectivity_sha256"] != b["supply_connectivity_sha256"]
    assert D.main([str(tmp_path / "a"), str(tmp_path / "b")]) == 0 and D.main([str(tmp_path / "a"), str(tmp_path / "c")]) == 1


def test_checker_never_writes_the_database_and_eco2_binds_supplies_before_writing():
    t = (HERE / "pg_connectivity.tcl").read_text()
    assert "write_db" not in t and "setDoNotTouch 1" in t and "PGCHK GC rules=" in t
    e = (HERE / "eco2" / "eco2_session.tcl").read_text()
    writes = [m.start() for m in re.finditer(r"write_db \$out/5_2_route\.odb", e)]
    calls = [m.start() for m in re.finditer(r"^ *ot_eco2_pg$", e, re.M)]
    assert len(writes) == len(calls) == 2 and all(c < w for c, w in zip(calls, writes)) and calls[1] > writes[0]
    assert "source [file join $tools pg_connect.tcl]" in e
    assert "pg_connect.tcl" in (HERE / "eco2" / "eco2_run.sh").read_text()
    assert '"../pg_connect.tcl"' in (HERE / "eco2" / "eco2.py").read_text()


# ---- GATE2 real dumps -------------------------------------------------------------------------------------------------
def test_real_head_mesh_stubs_are_informational():
    """hd_mesh ODB sha256 fc0e0d70a653..: one 0.12 x 0.27 um M5 stub per net, on no pin and no signal shape"""
    log = (DATA / "stubs_hd_mesh_fc0e0d70.log").read_text()
    assert PGC.parse(log, 0)["verdict"] == "FAIL"                                  # PSM-0069 on both nets as measured
    islands = {n: PGC.analyze(n, (DATA / f"isl_hd_mesh_fc0e0d70_{n}.tsv").read_text()) for n in ("VDD", "VSS")}
    r = PGC.parse(log, 0, islands=islands)
    assert r["verdict"] == "PASS" and not r["blocking"], (r["reason"], r.get("island_problems"))
    assert all(r["floating_shapes"][n]["shapes"] == 1 and r["floating_shapes"][n]["area_um2"] == 0.0324 for n in islands)
    assert signoff.evaluate(new_record(r))["verdict"] == "SIGNED"
    one = PGC.parse(log, 0, islands=dict(VDD=islands["VDD"]))                      # the other net stays unresolved
    assert one["verdict"] == "FAIL" and "psm_VSS_unconnected" in one["reason"]


def test_real_unpowered_column_dump_names_both_col3_macros():
    """col pv858fb2ba ODB sha256 326a8bea15b9..: 92 M5 VDD shapes of the two COL3 macros, on no block terminal"""
    a = PGC.analyze("VDD", (DATA / "isl_col_pv858fb2ba_VDD.tsv").read_text())
    assert not a["obligations"] and a["floating"]["shapes"] == 92 and a["floating"]["touching_pin"] == 92
    assert sorted(d["inst"] for d in a["macro_defects"]) == ["u_bound.u_u_e13e.u_view.u_c", "u_bound.u_u_e13w.u_view.u_c"]


# ---- TOOL-DIEPG 12-06: DIE MODE block-rail proof (PG_BLOCK_RAIL) ----------------------------------------------------
RAIL_SHA = "5" * 64


def rail_log(listed, accepted, rejected, sha=RAIL_SHA, base=SYN_PASS):
    line = f"PGCHK BLOCK_RAIL listed={listed} accepted={accepted} rejected={rejected} file_sha256={sha}\n"
    if rejected:
        base = base.replace("PGCHK VERDICT PASS", f"PGCHK VERDICT FAIL block_rail_rejected={rejected}")
    return base.replace("PGCHK PSM net=VSS", line + "PGCHK PSM net=VSS", 1)


def test_block_rail_pass_is_a_distinct_obligation_verdict():
    r = PGC.parse(rail_log(3, 3, 0), 0, block_rail=dict(file="/x/rail.tsv", sha256=RAIL_SHA))
    assert r["verdict"] == PGC.PASS_RAIL and r["verdict"] in PGC.PASSING and not r["blocking"]
    assert r["block_rail_obligation"] == dict(listed=3, accepted=3, rejected=0, file="/x/rail.tsv", sha256=RAIL_SHA)
    c = PGC.check_of(r)
    assert (c["verdict"], c["finding_verdict"]) == ("REPORT", PGC.PASS_RAIL) and c["block_rail_obligation"]["accepted"] == 3
    rec = signoff.evaluate(new_record(r))
    assert info_only(rec, PGC.PASS_RAIL)["block_rail_obligation"]["sha256"] == RAIL_SHA


def test_block_rail_rejected_never_passes():
    r = PGC.parse(rail_log(3, 2, 1), 0, block_rail=dict(file="f", sha256=RAIL_SHA))
    assert r["verdict"] == "FAIL" and "block_rail_rejected=1" in r["reason"] and r["block_rail_obligation"]["rejected"] == 1
    assert PGC.check_of(r)["finding_verdict"] == "FAIL"
    # even if the tcl verdict line said PASS
    forged = rail_log(3, 2, 1).replace("FAIL block_rail_rejected=1", "PASS")
    assert PGC.parse(forged, 0)["verdict"] == "FAIL"


def test_block_rail_other_failures_stay_failures():
    r = PGC.parse(rail_log(1, 1, 0, base=SYN_FAIL), 0)
    assert r["verdict"] == "FAIL" and r["block_rail_obligation"]["accepted"] == 1


@pytest.mark.parametrize("log,given", [
    (SYN_PASS, RAIL_SHA),                              # file given, no line (a tcl without the step)
    (rail_log(3, 3, 0), "6" * 64),                     # another file
    (rail_log(3, 3, 0, sha="-"), None),                # unidentified file
    (rail_log(4, 3, 0), RAIL_SHA),                     # counts do not add up
])
def test_block_rail_inconsistent_is_not_run(log, given):
    r = PGC.parse(log, 0, block_rail=dict(file="f", sha256=given) if given else None)
    assert r["verdict"] == "NOT RUN", r["reason"]


def test_without_block_rail_nothing_changes():
    r = PGC.parse(SYN_PASS, 0)
    assert r["verdict"] == "PASS" and "block_rail_obligation" not in r


def test_block_rail_empty_list_is_a_plain_pass():
    assert PGC.parse(rail_log(0, 0, 0), 0)["verdict"] == "PASS"


@pytest.mark.parametrize("given", [True, False])
def test_run_passes_the_listing_to_the_container(tmp_path, monkeypatch, given):
    listing = tmp_path / "rail.tsv"
    listing.write_text("c\th\t0\t0\t1\t1\n")
    sha = PGC._sha256(listing)
    (tmp_path / "log").write_text(rail_log(1, 1, 0, sha=sha) if given else SYN_PASS)
    docker = tmp_path / "docker"
    docker.write_text(f"#!/bin/sh\ncat {tmp_path}/log\n")
    docker.chmod(0o755)
    (tmp_path / "x.odb").write_text("db")
    if given:
        monkeypatch.setenv("PG_BLOCK_RAIL", str(listing))
    else:
        monkeypatch.delenv("PG_BLOCK_RAIL", raising=False)
    r = PGC.run(tmp_path / "x.odb", tmp_path / "out", "img", "openroad", docker=str(docker))
    cmd = (tmp_path / "out" / PGC.OUT_NAME / "cmd.sh").read_text()
    assert r["verdict"] == (PGC.PASS_RAIL if given else "PASS"), r["reason"]
    assert (f"-e PG_BLOCK_RAIL_SHA={sha}" in cmd) == given and ("PG_BLOCK_RAIL" in cmd) == given


def test_run_with_a_missing_listing_is_not_run(tmp_path, monkeypatch):
    (tmp_path / "x.odb").write_text("db")
    monkeypatch.setenv("PG_BLOCK_RAIL", str(tmp_path / "none.tsv"))
    r = PGC.run(tmp_path / "x.odb", tmp_path / "out", "img", "openroad", docker="false")
    assert r["verdict"] == "NOT RUN" and "PG_BLOCK_RAIL" in r["reason"]


# the tcl step itself, run in tclsh against mock database objects
_MOCK = r'''
proc mk {name isblk box} {
  set ::M($name) [list $isblk $box]
  interp alias {} i_$name {} inst $name
}
proc inst {name cmd args} {
  lassign $::M($name) isblk box
  switch $cmd {
    getMaster {return [list master $isblk]}
    getBBox {return [list bbox $box]}
    isDoNotTouch {return [info exists ::DT($name)]}
    setDoNotTouch {if {[lindex $args 0]} {set ::DT($name) 1} else {unset ::DT($name)}}
    getITerms {return [list [list iterm $name VDD POWER] [list iterm $name A SIGNAL] [list iterm $name VSS GROUND]]}
  }
}
proc unknown {obj args} {
  lassign $obj kind a p st
  set cmd [lindex $args 0]
  if {$kind eq "master"} {return $a}
  if {$kind eq "bbox"} {return [lindex $a [lsearch {xMin yMin xMax yMax} $cmd]]}
  if {$kind eq "iterm" && $cmd eq "getMTerm"} {return [list mterm $st]}
  if {$kind eq "iterm"} {if {[info exists ::DT($a)]} {error dont_touch}; lappend ::gone $a/$p; return}
  if {$kind eq "mterm"} {return $a}
  error "unknown $obj $args"
}
proc blk {cmd name} {if {[info exists ::M($name)]} {return i_$name}; return NULL}
set b blk
set reasons {}
set gone {}
mk host 1 {0 0 1000 1000}
mk good 0 {10 10 20 20}
mk moved 0 {10 10 20 20}
mk outside 0 {990 10 1010 20}
mk prot 0 {30 10 40 20}
set ::DT(prot) 1
'''


def test_block_rail_tcl_step(tmp_path):
    import shutil as sh
    import subprocess
    if not sh.which("tclsh"):
        pytest.skip("no tclsh")
    tcl = (HERE / "pg_connectivity.tcl").read_text()
    step = tcl[tcl.index("# ---- DIE MODE block-rail proof (see the header)"):tcl.index("# ---- PSM connectivity per supply net")]
    rows = ["# comment", "good\thost\t10\t10\t20\t20", "prot\thost\t30\t10\t40\t20",
            "good\thost\t10\t10\t20\t20",            # listed twice
            "moved\thost\t11\t10\t21\t20",           # not at that bbox
            "outside\thost\t990\t10\t1010\t20",      # not inside the host
            "absent\thost\t0\t0\t1\t1", "good2\tnohost\t0\t0\t1\t1", "host\thost\t0\t0\t1000\t1000", "short\tline"]
    (tmp_path / "rail.tsv").write_text("\n".join(rows) + "\n")
    script = tmp_path / "t.tcl"
    script.write_text(_MOCK + step + 'puts "GONE [lsort $gone]"\nputs "REASONS $reasons"\nputs "DT [array names ::DT]"\n')
    out = subprocess.run(["tclsh", str(script)], env=dict(os.environ, PG_BLOCK_RAIL=str(tmp_path / "rail.tsv"),
                         PG_BLOCK_RAIL_SHA=RAIL_SHA), capture_output=True, text=True, check=True).stdout
    assert f"PGCHK BLOCK_RAIL listed=9 accepted=2 rejected=7 file_sha256={RAIL_SHA}" in out
    assert "GONE good/VDD good/VSS prot/VDD prot/VSS" in out and "REASONS block_rail_rejected=7" in out and "DT prot" in out


def test_staging_a_stale_pg_tcl_cannot_issue_a_fresh_pass(tmp_path, monkeypatch):
    db = tmp_path / "6_final.odb"
    db.write_bytes(b"db")
    script = tmp_path / PGC.TCL_NAME
    script.write_text("# old extractor\n")
    monkeypatch.setattr(PGC, "__file__", str(tmp_path / "pg_connectivity.py"))
    r = signoff.run_pg_connectivity(dict(odb=str(db), base=str(tmp_path)), tmp_path / "out",
                                     docker=_fake_docker(tmp_path, SYN_PASS))
    assert r["tcl_sha256"] == PGC._sha256(script) != signoff.PG_CONNECTIVITY_TCL_SHA256
    assert r["verdict"] == "NOT RUN" and "stale PG" in r["reason"]


def test_legacy_pg_helper_cannot_claim_a_fresh_pass(tmp_path, monkeypatch):
    monkeypatch.setattr(PGC, "run", lambda *a, **k: dict(verdict="PASS"))
    result = signoff.run_pg_connectivity(dict(odb="fixture.odb"), tmp_path)
    assert result["verdict"] == "NOT RUN" and "stale PG" in result["reason"]


@pytest.mark.parametrize("verdict", [PGC.PASS_DIE, "FAIL", "NOT RUN"])
def test_stale_pg_cannot_answer_open_term_census(tmp_path, monkeypatch, verdict):
    old = dict(verdict=verdict, die_obligation_only=True, die_obligations=[{}], open_after=0,
               supply_iterms_connected_by_signoff=3, tcl_sha256="old")
    monkeypatch.setattr(PGC, "run", lambda *a, **k: old)
    result = signoff.run_pg_connectivity(dict(odb="fixture.odb"), tmp_path)
    assert result["stale_extractor"] and not result["die_obligation_only"]
    check = signoff.pg_connectivity_check(dict(pg_connectivity=result))
    assert check["finding_verdict"] in ("NOT RUN", "FAIL")
    assert not signoff.pg_census_answered(dict(verdict="FAIL", open_terms=3), check)


def test_stale_pg_retains_measured_blocking_defects(tmp_path, monkeypatch):
    old = dict(verdict="FAIL", blocking=True, blocking_defects=[dict(inst="u_phy")], reason="unpowered macro supply pin")
    monkeypatch.setattr(PGC, "run", lambda *a, **k: old)
    result = signoff.run_pg_connectivity(dict(odb="fixture.odb"), tmp_path)
    check = signoff.pg_connectivity_check(dict(pg_connectivity=result))
    assert check["verdict"] == "FAIL" and check["blocking"] and check["blocking_defects"] == old["blocking_defects"]


# ---- #452 MUTATION-CHECK-1221: the stale-extractor result's own verdict and finding_verdict (the checks above read the derived verdict, never this one)
@pytest.mark.parametrize("old,verdict", [
    (dict(verdict="FAIL", blocking=True, blocking_defects=[dict(inst="u")]), "FAIL"),         # measured blocking defect stays FAIL
    (dict(verdict="FAIL"), "FAIL"),                                                          # a measured FAIL without the blocking flag stays FAIL
    (dict(verdict="PASS"), "NOT RUN"),                                                       # a stale PASS is never a PASS
    (dict(verdict=PGC.PASS_DIE), "NOT RUN"),
    (dict(verdict="FAIL", blocking=True), "FAIL"),                   # blocking flag with a FAIL verdict
    (dict(verdict="REPORT", blocking=True, blocking_defects=[dict(inst="u")]), "FAIL"),      # blocking defects alone keep FAIL
    (dict(verdict="REPORT", blocking=True), "NOT RUN"),                                      # a blocking flag without defects does not
    (dict(verdict="REPORT", blocking_defects=[dict(inst="u")]), "NOT RUN"),                  # defects listed without the blocking flag do not
])
def test_stale_extractor_verdict_keeps_a_measured_failure(tmp_path, monkeypatch, old, verdict):
    monkeypatch.setattr(PGC, "run", lambda *a, **k: dict(old, tcl_sha256="old"))
    result = signoff.run_pg_connectivity(dict(odb="fixture.odb"), tmp_path)
    assert result["verdict"] == verdict and result["stale_extractor"] and result["reason"].startswith("ERROR: missing or stale PG extractor")


def test_stale_extractor_drops_the_finding_verdict(tmp_path, monkeypatch):
    old = dict(verdict="REPORT", finding_verdict="PASS", die_obligation_only=True, tcl_sha256="old")
    monkeypatch.setattr(PGC, "run", lambda *a, **k: old)
    result = signoff.run_pg_connectivity(dict(odb="fixture.odb"), tmp_path)
    assert "finding_verdict" not in result and result["die_obligation_only"] is False
    assert signoff.pg_connectivity_check(dict(pg_connectivity=result))["verdict"] != "PASS"
