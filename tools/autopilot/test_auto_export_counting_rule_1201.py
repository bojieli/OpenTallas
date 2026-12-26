"""OWNER 11-29 counting rule drives the export: metadata-only NOT SIGNED records export with no lane step; measured defects never do."""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE  # noqa: E402
import merged_drc_queue as Q  # noqa: E402
import type_status as TS  # noqa: E402


def rec(verdict="NOT SIGNED", reasons=("probe_through: FAIL probe kit",), checks=None, **kw):
    ch = dict(setup_tt=dict(verdict="PASS", wns_ps=-9.4), hold_ff=dict(verdict="PASS", wns_ps=7.2), drc=dict(verdict="PASS", count=0))
    ch.update(checks or {})
    r = dict(profile="minimal", verdict=verdict, reasons=list(reasons), checks=ch)
    r.update(kw)
    return r


def test_metadata_only_records_pass():
    assert AE.metadata_only_pass(rec())
    assert AE.metadata_only_pass(rec(reasons=["merged_gds_drc: NOT RUN (exact-abstract view bound)"]))
    assert AE.metadata_only_pass(rec("LOCAL_PASS_NEEDS_PARENT", [], dict(hold_ff=dict(verdict="PASS", wns_ps=-50, port_only_needs_parent=True))))
    assert AE.metadata_only_pass(rec(reasons=["hold_ff: FAIL input ports"], checks=dict(hold_ff=dict(verdict="FAIL", wns_ps=-80)),
                                     internal_hold=dict(complete=True, violators=0)))


def test_only_timing_drc_and_physical_defects_refuse():
    # OWNER 12-03: verdict, profile and every other check are report-only
    assert AE.metadata_only_pass(rec(checks=dict(face_guard=dict(verdict="FAIL"))))
    assert not AE.metadata_only_pass(rec(reasons=["unconstrained: FAIL"]))
    assert AE.metadata_only_pass(rec(profile="full", reasons=[]))
    assert AE.metadata_only_pass(rec("SMELL-MIDSTAGE"))
    assert AE.metadata_only_pass(rec(reasons=["merged_gds_drc: FAIL 5 markers"]))           # OWNER 12-06: merged DRC is stage 3, the export (stage 1) is not gated by it
    assert AE.metadata_only_pass(rec(checks=dict(pg=dict(verdict="REPORT", open_terms=4))))   # census report-only (COORD 12-03)
    assert not AE.metadata_only_pass(rec(checks=dict(pg_connectivity=dict(verdict="FAIL"))))
    assert not AE.metadata_only_pass(rec(signed_period_ps=1000))
    assert not AE.metadata_only_pass(rec(reasons=["drv: FAIL"], checks=dict(drv=dict(verdict="FAIL"), setup_tt=dict(wns_ps=-43))))
    assert not AE.metadata_only_pass(rec(checks=dict(setup_tt=dict(wns_ps=-43))))
    assert not AE.metadata_only_pass(rec(checks=dict(drc=dict(count=2))))
    assert not AE.metadata_only_pass(rec(checks=dict(drc={})))
    assert not AE.metadata_only_pass(rec(internal_hold=dict(complete=True, violators=3)))


def test_unconstrained_and_masking_lint_block_timing_pass():
    # COORD 12-03: no constraint = no timing pass; style / unreadable-line lint stays report-only while the STA census passes
    def lint(*errors, un="PASS"):
        return rec("SIGNED", [], dict(sdc_lint=dict(verdict="FAIL", errors=list(errors)), unconstrained=dict(verdict=un)))
    assert not AE.metadata_only_pass(rec(checks=dict(unconstrained=dict(verdict="FAIL", counts=dict(unconstrained=18)))))
    assert AE.r_minimal_measured(rec(checks=dict(unconstrained=dict(verdict="FAIL"))))
    for bad in ("forbidden / unknown SDC command (fail-closed): set_false_path -to x", "ports: input a has no min delay",
                "units/relaxation: clock core_clk period 770.0000 x 1 ps = 770 ps, plan period [833.0] ps"):
        assert AE.r_minimal_measured(lint(bad)) and not AE.metadata_only_pass(lint(bad))
    style = ("parse (fail-closed): unbalanced {", "forbidden / unknown SDC command (fail-closed): current_design x",
             "units/relaxation: clock core_clk period 833.333 x 1 ps = 833.333 ps, plan period [833.0] ps")
    assert not AE.r_minimal_measured(lint(*style)) and AE.metadata_only_pass(lint(*style))
    assert AE.r_minimal_measured(lint(*style, un="FAIL"))
    assert AE.metadata_only_pass(rec(checks=dict(face_guard=dict(verdict="FAIL"))))
    assert "def timing_masked(rec):" in AE.PROBE


def test_build_host_probe_carries_the_same_rule():
    assert "def metadata_only_pass(rec):" in AE.PROBE
    compile(AE.PROBE, "probe", "exec")


def test_enqueue_spools_a_metadata_only_record(tmp_path):
    so = tmp_path / "kit" / "signoff" / "signoff.json"
    so.parent.mkdir(parents=True)
    so.write_text(json.dumps(rec()))
    assert AE.enqueue(str(so), spool=str(tmp_path / "spool"))
    so.write_text(json.dumps(rec(checks=dict(drc=dict(count=1)))))
    assert AE.enqueue(str(so), spool=str(tmp_path / "spool")) is None


def test_partition_element_is_the_plan_type_not_the_module():
    u = dict(signoff="/srv/x/claude/HEAD-C/eco/x1/signoff/signoff.json", name="dp_hd_lep0N_w", top="hd_lep0N_w_part", hint={})
    assert AE.infer(u, [])[1] == "hd_lep0N_w"


def test_merged_drc_records_run_in_parallel_and_never_twice(tmp_path, monkeypatch):
    monkeypatch.setattr(Q, "STATE", tmp_path)
    units = [dict(die="s81", element="e%d" % i, odb_sha="%d" % i * 8) for i in range(3)]
    ran, pub = [], []
    held = Q.claim(Q.name_of(units[0]))
    monkeypatch.setattr(Q, "room_for", lambda n: True)
    n = Q.run_pending(units, units, 6, one=lambda u, a: ran.append(u["element"]) or {"verdict": "PASS"}, pub=lambda r: pub.append(r))
    held.close()
    assert n == 2 and sorted(ran) == ["e1", "e2"] and len(pub) == 2


def test_type_status_names_the_merged_drc_wait():
    s = dict(record="r1", generated="2026-12-01T00:30:20-08:00", macro_libs=["/k/ot_nhb_zh_ff.lib"])
    need = lambda r: True
    assert TS.export_wait(s, {}, [], need)[0] == "export"
    stage, why = TS.export_wait(s, {"r1": "el"}, [], need)
    assert stage == "merged-drc" and why.startswith("merged DRC pending")
    assert "UNVERIFIABLE" in TS.export_wait(s, {"r1": "el"}, [["o", "r1", "-", "d", "el", "UNVERIFIABLE", "no core GDS"]], need)[1]
    assert TS.export_wait(s, {"r1": "el"}, [["o", "r1", "-", "d", "el", "PASS", ""]], need)[0] == "count"


def test_type_status_knows_a_later_record_of_an_exported_kit(tmp_path):
    idx = "die\te\tk\trecord\td\tr\ts\to\tp\tm\tst\tsrc\nd\tel\tt\tr1\t\t\t\t\t\t\t\tAUTO-EXPORT-1118 h:/c/x1/signoff/signoff.json (spool)\n"
    (tmp_path / "agidock_archive_index.json").write_text(json.dumps(dict(agidock_index_tsv=idx)))
    state = TS.export_state(os.path.dirname(os.path.abspath(TS.__file__)), str(tmp_path), str(tmp_path))
    s = dict(record="r2", path="/c/x1/signoff_final/signoff.json", generated="2026-12-01T01:43:12-08:00", macro_libs=["/k/ot_nhb_zh_ff.lib"])
    stage, why = TS.export_wait(s, *state)
    assert stage == "merged-drc" and "exported as el" in why


def test_hand_launched_kit_takes_its_die_from_the_plans(tmp_path, monkeypatch):
    cache = tmp_path / "cache.json"
    cache.write_text(json.dumps(dict(plans=dict(
        q=dict(die="qwen_compute", plan_types={"native59": "qfd_qc_native59_part"}, hard_cores=["shared_core"]),
        s=dict(die="s81", plan_types={"t1": "m1"}, hard_cores=["shared_core"])))))
    monkeypatch.setattr(AE, "COUNT_CACHE", str(cache))
    u = dict(signoff="/srv/x/claude/NEARMISS-1130/native59_p2/eco/x1/signoff/signoff.json", name="dp_native59", top="qfd_qc_native59_part", hint={})
    assert AE.infer(u, [])[:2] == ("qwen_compute", "native59") and AE.infer(u, [])[3] == "plan type"
    assert AE.plan_die("shared_core") is None and AE.plan_die("nothing") is None


def test_a_drive_limit_failure_is_informational():
    r = rec(reasons=["drv: FAIL"], checks=dict(drv=dict(verdict="FAIL", failing=dict(tt=dict(slew=2.0, cap=0.0)))))
    assert AE.metadata_only_pass(r) and r["verdict"] == "NOT SIGNED"


def test_netlist_alias_advisory_fail_is_metadata_unless_a_reason():
    ch = dict(netlist_alias=dict(verdict="FAIL", problems=2))
    assert AE.metadata_only_pass(rec(reasons=["merged_gds_drc: NOT RUN (exact-abstract view bound)"], checks=ch))
    assert AE.metadata_only_pass(rec(reasons=["netlist_alias: FAIL 2"], checks=ch))
