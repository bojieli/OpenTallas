"""PG-AUDIT 12-03: physical PG connectivity is a blocking, automatic sign-off check (checks.pg_connectivity).

testdata/pg_connectivity/*.log are the real PGCHK / PSM lines of pg_connectivity.tcl on routed DBs:
  unpowered_col_pv858fb2ba.log  s81 col_h9_r2 pv858fb2ba ODB sha256 326a8bea15b9..: both COL3 macros have no via -> FAIL
  powered_hd_tile.log           s81_head hd_tile ODB sha256 651e96a43619..: 901229 instances, 5 macros -> PASS
No docker: run() is driven with a fake docker command."""
import json
import os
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


# ---- (i) failing control --------------------------------------------------------------------------------------------
def test_real_unpowered_column_is_fail():
    r = PGC.parse(UNPOWERED, 0)
    assert r["verdict"] == "FAIL" and r["reason"].startswith("psm_VDD_unconnected, psm_VSS_unconnected; first u_bound")
    assert r["tcl_verdict"] == "FAIL" and r["errors"] == []
    # the logical census of that DB is clean: only the physical check sees the unpowered COL3 macros
    assert r["open_macro_supply_iterms"] == 0 and r["open_stdcell_supply_iterms"] == 0 and r["macros"] == 75
    assert any("u_u_e13w.u_view.u_c/VDD" in x for x in r["unconnected_instances"])
    assert any("u_u_e13e.u_view.u_c/VDD" in x for x in r["unconnected_instances"])
    assert 0 < len(r["unconnected_nodes"]) <= PGC.FIRST_N <= r["unconnected_node_messages"]


@pytest.mark.parametrize("profile", ["minimal", "legacy"])
@pytest.mark.parametrize("log", [UNPOWERED, SYN_FAIL], ids=["real", "synthetic"])
def test_failing_control_is_not_signed_although_every_other_check_passes(monkeypatch, profile, log):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", profile)
    assert signoff.evaluate(record())["verdict"] == "SIGNED"                     # the same record without the PG result
    rec = signoff.evaluate(new_record(PGC.parse(log, 0)))
    assert rec["verdict"] == "NOT SIGNED"
    assert rec["checks"]["pg_connectivity"]["verdict"] == "FAIL"
    assert len(rec["reasons"]) == 1 and rec["reasons"][0].startswith("pg_connectivity: FAIL psm_VDD_unconnected")
    others = {k: v["verdict"] for k, v in rec["checks"].items() if k != "pg_connectivity"}
    assert not {k for k, v in others.items() if v in ("FAIL", "NOT RUN")}


def test_failing_control_is_never_counted():
    import count_signoff as CS
    rec = signoff.evaluate(new_record(PGC.parse(SYN_FAIL, 0)))
    assert SP.judge(rec)["gates"]["pg_connectivity"] == "FAIL"
    assert not CS.counts_signed(rec)
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import auto_export as AE
    assert not AE.r_minimal_pass(rec) and not AE.metadata_only_pass(rec)
    stale = dict(rec, verdict="SIGNED", reasons=[])                              # a verdict string never overrides the check
    assert SP.judge(stale)["verdict"] == "NOT SIGNED" and not CS.counts_signed(stale)
    summary = dict(drc=0, tt_wns=10.0, internal_hold=rec["internal_hold"],       # autopilot job summaries carry reasons only
                   reasons=rec["reasons"])
    assert any(r.startswith("pg_connectivity: FAIL") for r in SP.judge(summary)["reasons"])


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
    assert r["verdict"] == "FAIL" and reason in r["reason"]


def test_net_without_block_terminal_fails():
    log = SYN_PASS.replace("net=VDD mode=bterm", "net=VDD mode=noterm").replace(
        "VERDICT PASS", "VERDICT FAIL net_VDD_has_no_block_terminal")
    r = PGC.parse(log, 0)
    assert r["verdict"] == "FAIL" and "net_VDD_has_no_block_terminal" in r["reason"]


# ---- (ii) fail closed ------------------------------------------------------------------------------------------------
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
def test_not_run_fails_closed(log, rc):
    r = PGC.parse(log, rc)
    assert r["verdict"] == "NOT RUN" and r["reason"].startswith("ERROR: ")
    rec = signoff.evaluate(new_record(r))
    assert rec["verdict"] == "NOT SIGNED" and pg_reasons(rec)[0].startswith("pg_connectivity: NOT RUN ERROR")


def test_definite_psm_failure_before_a_crash_is_fail():
    r = PGC.parse(SYN_FAIL.split("PGCHK VERDICT")[0], 137)
    assert r["verdict"] == "FAIL"


@pytest.mark.parametrize("result", [None, {}, dict(verdict="OK"), dict(verdict=None), "PASS"])
def test_required_without_a_valid_result_blocks(result):
    rec = signoff.evaluate(new_record(result))
    assert rec["verdict"] == "NOT SIGNED" and pg_reasons(rec)[0].startswith("pg_connectivity: NOT RUN")
    assert SP.judge(dict(rec, checks={k: v for k, v in rec["checks"].items() if k != "pg_connectivity"},
                         reasons=[]))["verdict"] == "NOT SIGNED"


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
    assert Path(r["log"]).read_text() == SYN_FAIL and (od / "pg_connectivity.tcl").is_file()
    argv = (tmp_path / "argv").read_text()
    assert f"{odb}:/input.odb:ro" in argv and "/out/pg_connectivity.tcl" in argv and signoff.OPENROAD in argv


@pytest.mark.parametrize("case", ["no-db", "no-docker", "docker-fails", "helper-crashes"])
def test_run_never_raises_and_never_passes_on_a_broken_run(tmp_path, monkeypatch, case):
    odb = tmp_path / "6_final.odb"
    if case != "no-db":
        odb.write_bytes(b"db")
    docker = str(tmp_path / "missing") if case == "no-docker" else _fake_docker(tmp_path, "", 125)
    if case == "helper-crashes":
        monkeypatch.setattr(PGC, "run", lambda *a, **k: 1 / 0)
    r = signoff.run_pg_connectivity(dict(odb=str(odb), base=str(tmp_path)), tmp_path / "out", docker=docker)
    assert r["verdict"] == "NOT RUN" and "ERROR" in r["reason"]
    assert signoff.evaluate(new_record(r))["verdict"] == "NOT SIGNED"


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
    assert rec["pg_connectivity"]["verdict"] == rec["checks"]["pg_connectivity"]["verdict"] == verdict
    assert bool(pg_reasons(rec)) == (verdict != "PASS")
    if verdict != "PASS":
        assert rc == 1 and rec["verdict"] == "NOT SIGNED"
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
        assert name in signoff.SIGNOFF_BUNDLE
    signoff.copy_signoff_bundle(tmp_path / "kit")
    assert (tmp_path / "kit" / "pg_connectivity.py").is_file() and (tmp_path / "kit" / "pg_connectivity.tcl").is_file()


def test_tcl_keeps_the_output_contract():
    t = (HERE / "pg_connectivity.tcl").read_text()
    for token in ("read_db $::env(PG_ODB)", "PGCHK NET ", "PGCHK INSTS ", "PGCHK PSM net=", "PGCHK VERDICT PASS",
                  "check_power_grid"):
        assert token in t
