"""R-MINIMAL type sign-off at 833 ps with a -42 ps TT setup tolerance.
OT_SIGNOFF_PROFILE=legacy retains the legacy checks."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autopilot"))
import signoff_profile as SP  # noqa: E402
import pair_slack_gate as PSG  # noqa: E402


@pytest.fixture(autouse=True)
def _minimal(monkeypatch):
    for k in ("OT_SIGNOFF_PROFILE", "OT_DIE_PERIOD_PS", "OT_DIE_PERIOD_PS_S81", "OT_DIE_PERIOD_PS_QWEN_KVSYS"):
        monkeypatch.delenv(k, raising=False)


def rec(drc=0, tt=10.0, ff=1.0, port_only=False, extra=None, verdict="NOT SIGNED"):
    ch = dict(drc=dict(verdict="PASS" if drc == 0 else "FAIL", count=drc),
              setup_tt=dict(verdict="PASS" if tt >= 0 else "FAIL", wns_ps=tt),
              hold_ff=dict(verdict="PASS" if ff >= 0 or port_only else "FAIL", wns_ps=ff, port_only_needs_parent=port_only),
              antenna=dict(verdict="FAIL", count=3), drv=dict(verdict="FAIL"), pg=dict(verdict="NOT RUN"),
              io_hold_parent=dict(verdict="NOT RUN"))
    ch.update(extra or {})
    internal = 0.0 if port_only else ff
    census = dict(core_n=0 if internal >= 0 else 1, core_wns=internal, err=0, trunc=0)
    return dict(verdict=verdict, checks=ch, reasons=["antenna: FAIL 3"],
                corners=dict(ff=dict(done=True, std_min_start=census)),
                inputs=dict(kit="/x/kit-wave/s81/ev/items/t1/attempt_1/gen/t1"))


def test_default_profile_is_minimal_and_legacy_flag(monkeypatch):
    assert SP.profile() == "minimal"
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", "legacy")
    assert SP.profile() == "legacy" and SP.setup_tolerance_ps("s81") == 42.0
    r = rec(tt=-100.0)
    SP.apply(r)
    assert r["verdict"] == "NOT SIGNED" and r["profile"] == "legacy"
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", "bogus")
    with pytest.raises(ValueError):
        SP.profile()


def test_only_three_gates_block_everything_else_advisory():
    j = SP.judge(rec())
    assert j["verdict"] == "SIGNED" and j["reasons"] == []
    assert any(a.startswith("antenna") for a in j["advisories"]) and any(a.startswith("drv") for a in j["advisories"])
    assert any(a.startswith("io_hold_parent") for a in j["advisories"])


def test_default_gate_is_minus_42_r_period_held():
    """COORD 11-13: R-PERIOD is a held proposal -- the default gate stays TT WNS >= -42 ps at 833 ps"""
    assert SP.die_period_ps("s81") == 833.0 and SP.setup_tolerance_ps("s81") == 42.0
    assert SP.judge(rec(tt=-42.0))["verdict"] == "SIGNED" and SP.judge(rec(tt=-42.5))["verdict"] == "NOT SIGNED"


def test_stale_period_environment_cannot_widen_setup_tolerance(monkeypatch):
    monkeypatch.setenv("OT_DIE_PERIOD_PS", "1000")
    r = rec(tt=-43.0)
    r["corners"]["tt"] = {"periods": {"clk": 833.0, "vclk": 833.0}}
    j = SP.judge(r)
    assert j["verdict"] == "NOT SIGNED" and j["gates"]["setup_tt"] == "FAIL"
    assert j["achieved_period_ps"] == 876.0 and j["signed_period_ps"] is None
    assert j["die_period_ps"] == 833.0 and j["setup_tolerance_ps"] == 42.0
    monkeypatch.setenv("OT_DIE_PERIOD_PS_S81", "1250")
    assert SP.judge(r)["verdict"] == "NOT SIGNED"
    r["checks"]["setup_tt"]["wns_ps"] = -42.0
    j = SP.judge(r)
    assert j["verdict"] == "SIGNED" and j["signed_period_ps"] == 833.0


def test_hold_has_no_tolerance_but_port_start_only_is_advisory():
    j = SP.judge(rec(ff=-1.28))                    # e.g. hd_st_n3_transit: internal hold miss, not signed
    assert j["verdict"] == "NOT SIGNED" and j["reasons"][0].startswith("hold_ff: FAIL")
    j = SP.judge(rec(ff=-14.41, port_only=True))   # every violator starts at an input port -> io_hold_parent advisory
    assert j["verdict"] == "SIGNED" and j["hold_port_only"] and any("boundary hold" in a for a in j["advisories"])


def test_drc_and_missing_numbers_block():
    assert SP.judge(rec(drc=1))["reasons"] == ["drc: FAIL 1"]
    r = rec()
    del r["checks"]["setup_tt"]
    assert SP.judge(r)["gates"]["setup_tt"] == "NOT RUN" and SP.judge(r)["verdict"] == "NOT SIGNED"


def test_autopilot_summary_records():
    s = dict(drc=0, tt_wns=147.75, ff_wns=-14.41, local_verdict="SIGNED", verdict="LOCAL_PASS_NEEDS_PARENT", fails=[],
             reasons=["io_hold_parent: NEEDS_PARENT; matching real-parent PASS receipt missing"], die="s81")
    assert SP.judge(s)["gates"]["hold_ff"] == "NOT RUN"  # an old local verdict is not an internal measurement
    s["internal_hold"] = dict(schema="opentallas.internal_ff_hold.v1", complete=True,
                              wns_ps=0.0, violators=0, source="native complete internal census")
    assert SP.judge(s)["verdict"] == "SIGNED"
    s = dict(drc=3, tt_wns=84.87, ff_wns=-15.39, fails=["drc", "drv", "hold_ff"], die="s81_head")
    assert SP.judge(s)["verdict"] == "NOT SIGNED"


def test_apply_keeps_legacy_verdict():
    r = rec(tt=-30.0)
    SP.apply(r)
    assert r["verdict"] == "SIGNED" and r["legacy_strict_verdict"] == "NOT SIGNED" and r["achieved_period_ps"] == 863.0
    assert r["profile"] == "minimal" and r["reasons"] == [] and r["advisories"]


def _related(setup, hold, contract):
    def cls(c):
        d = dict(pairs=4, worst_setup_slack_ps=setup if c == "TT" else 300.0, setup_neg_pairs=int(setup < 0),
                 worst_hold_slack_ps=hold if c == "FF" else 200.0, hold_neg_pairs=0, skew_diag_max_ps=50.0)
        if c == "FF":
            d["kit_contract_hold"] = dict(window_ps=40.0, neg_pairs=contract, worst_hold_bound_ps=5.0)
        return d
    return {"die": "s81", "corners": {c: {"classes": {"intra": cls(c)}} for c in ("TT", "FF")}}


def test_die_clock_gate_minimal(monkeypatch):
    assert PSG.from_related(_related(setup=-1.0, hold=0.0, contract=2))["verdict"] == "FAIL"   # 833 ps default
    monkeypatch.setenv("OT_DIE_PERIOD_PS", "1000")
    v = PSG.from_related(_related(setup=-100.0, hold=0.0, contract=2))
    assert v["verdict"] == "FAIL" and v["profile"] == "minimal" and any("advisory" in w for w in v["warnings"])
    assert PSG.from_related(_related(setup=-200.0, hold=0.0, contract=0))["verdict"] == "FAIL"
    assert PSG.from_related(_related(setup=10.0, hold=-0.1, contract=0))["verdict"] == "FAIL"
    assert PSG.from_related(_related(setup=10.0, hold=0.0, contract=2))["verdict"] == "PASS"
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", "legacy")
    assert PSG.from_related(_related(setup=-100.0, hold=0.0, contract=0))["verdict"] == "FAIL"
    assert PSG.from_related(_related(setup=10.0, hold=0.0, contract=2))["verdict"] == "FAIL"


def test_signoff_chain_rejudges_old_records(tmp_path, monkeypatch):
    import signoff_chain as SC
    r = rec(tt=-30.0, verdict="NOT SIGNED")
    assert SC.signed(r) and SC.signoff_gates(r) == dict(drc="PASS", setup_tt="PASS", hold_ff="PASS")
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", "legacy")
    assert not SC.signed(r)


def test_rejudge_type_of_path():
    import rejudge_minimal as RJ
    assert RJ.type_of_path("/a/kit-wave/s81_head/l48rf/items/hd_turn_a/attempt_5/gen/hd_turn_a/signoff/signoff.json") \
        == ("s81_head", "hd_turn_a", 5)
    out = RJ.compact(dict(rec(), name="x"))
    assert out["checks"]["hold_ff"]["port_only_needs_parent"] is False and json.dumps(out)


def test_inf_slack_is_not_a_measurement():
    """kv3_pv_pair re-judge 11-13: TT 1e42 'slack' (no constrained path) must never sign off"""
    assert SP.judge(dict(drc=0, tt_wns=1.0000000190432691e+42, ff_wns=1.0000000190432691e+42, die="kv"))["verdict"] == "NOT SIGNED"

@pytest.mark.parametrize("core,n,verdict", [(0.34, 0, "SIGNED"), (0.0, 0, "SIGNED"), (-0.01, 1, "NOT SIGNED")])
def test_boundary_negative_internal_gate_uses_real_census(core, n, verdict):
    import copy
    r = rec(ff=-32.87)
    r["corners"]["ff"]["std_min_start"].update(core_n=n, core_wns=core)
    old = copy.deepcopy(r)
    j = SP.judge(r)
    assert j["verdict"] == verdict
    assert j["ff_hold_wns_ps"] == core
    assert j["boundary_ff_hold_wns_ps"] == -32.87
    assert any("boundary hold -32.87" in a for a in j["advisories"])
    assert r == old


@pytest.mark.parametrize("mutation", [
    lambda f: f["std_min_start"].pop("core_wns"),
    lambda f: f["std_min_start"].pop("core_n"),
    lambda f: f.update(done=False),
    lambda f: f["std_min_start"].update(err=1),
    lambda f: f["std_min_start"].update(trunc=1),
    lambda f: f["std_min_start"].update(core_n=0, core_wns=-1),
])
def test_missing_or_ambiguous_internal_measurement_is_not_run(mutation):
    r = rec(ff=10)
    mutation(r["corners"]["ff"])
    j = SP.judge(r)
    assert j["gates"]["hold_ff"] == "NOT RUN" and j["verdict"] == "NOT SIGNED"
    assert not j["internal_hold"]["complete"]


def test_legacy_port_only_marker_cannot_hide_internal_failure():
    r = rec(ff=-100, port_only=True)
    r["corners"]["ff"]["std_min_start"].update(core_n=1, core_wns=-3.75)
    assert SP.judge(r)["gates"]["hold_ff"] == "FAIL"


def test_actual_hw4_native_sdk_field_witness():
    # Existing immutable hw4 signoff/ff/sta.log lines565-568; no new STA.
    import signoff
    text = """SO DONE 1
SO STD_MIN_START port 0 other 31 reg 31 trunc 0 err 0 oport 460
SO STD_MIN_START_PORTS
SO STD_MIN_START_OPORTS cland_fstart_out_coll_o0 coll_o0 rst_o_0 rst_o_1
SO STD_MIN_NONPORT n 491 wns -32.87 core_n 31 core_wns -12.32
"""
    ff = signoff.corner_result(signoff.parse_session(text))
    r = rec(ff=-32.87, tt=-25.5)
    r["corners"]["ff"] = ff
    j = SP.judge(r)
    assert j["gates"]["hold_ff"] == "FAIL" and j["ff_hold_wns_ps"] == -12.32
    assert ff["std_min_start"]["nonport_wns"] == -32.87
    assert r["checks"]["hold_ff"]["wns_ps"] == -32.87


def test_new_signer_emits_complete_census_even_without_negative_hold():
    import signoff
    assert "if {[sta::endpoint_violation_count min] > 0} {" not in signoff.SESSION_TCL
    assert "STD_MIN_NONPORT" in signoff.SESSION_TCL


def test_internal_census_tcl_remains_syntactically_complete(tmp_path):
    import signoff
    import subprocess
    path = tmp_path / "session.tcl"
    path.write_text(signoff.SESSION_TCL)
    script = f'set f [open {{{path}}}];set body [read $f];close $f;puts [info complete $body]\n'
    run = subprocess.run(["tclsh"], input=script, text=True, capture_output=True)
    assert run.returncode == 0 and run.stdout.strip() == "1", run.stderr



def test_old_complete_all_path_positive_is_a_stronger_internal_bound():
    r = rec(ff=-84.59)
    r["corners"]["ff"] = dict(done=True, rc=0, errors=[], std_wns_min=0.34, std_nviol_min=0)
    j = SP.judge(r)
    assert j["gates"]["hold_ff"] == "PASS" and j["ff_hold_wns_ps"] == 0.34
    assert "all-path STD lower bound" in j["hold_source"]
    assert r["checks"]["hold_ff"]["wns_ps"] == -84.59


@pytest.mark.parametrize("extra", [
    dict(done=False), dict(rc=1), dict(errors=["native read failed"]),
    dict(std_wns_min=float("nan")), dict(std_wns_min=float("inf")),
    dict(std_wns_min=1e42), dict(std_wns_min=-0.01),
    dict(std_nviol_min=1), dict(std_nviol_min=None),
    dict(std_min_start=dict(err=1)), dict(std_min_start=dict(trunc=1)),
    dict(std_min_start=dict(core_n=0)),
])
def test_incomplete_or_inconsistent_all_path_fallback_is_not_run(extra):
    r = rec(ff=1)
    r["corners"]["ff"] = dict(done=True, rc=0, errors=[], std_wns_min=0.34, std_nviol_min=0)
    r["corners"]["ff"].update(extra)
    assert SP.judge(r)["gates"]["hold_ff"] == "NOT RUN"


def test_real_internal_negative_dominates_positive_different_frame():
    r = rec(ff=1)
    r["corners"]["ff"].update(std_wns_min=10, std_nviol_min=0)
    r["corners"]["ff"]["std_min_start"].update(core_n=1, core_wns=-3.75)
    assert SP.judge(r)["gates"]["hold_ff"] == "FAIL"


def test_declared_phy_edge_rate_does_not_relax_the_primary_clock():
    sdc = b"""# GENERATED by tools/die_plan/gen.py phys: partition type type_a of die_plan qwen_compute.
create_clock -name clk -period 833.0000 [get_ports {clk clk_t1}]
# PHY-edge clock (plan clock.edge_clocks): synchronous with clk, period 6 x T
create_clock -name rateclk -period 4998.0000 [get_ports rateclk]
"""
    context = b'{"period_ps": 833.0, "time_unit_ps": 1, "port_period_mult": {"rateclk": 6}}'
    proof = SP.edge_clock_evidence(sdc, context)
    assert proof["edge_mult"] == {"rateclk": 6}
    row = rec()
    row["clock_period_evidence"] = proof
    row["corners"]["tt"] = {"periods": {"clk": 833, "rateclk": 4998, "generated": 0}}
    row["corners"]["ff"]["periods"] = {"clk": 833, "rateclk": 4998}
    assert SP.judge(row)["verdict"] == "SIGNED"
    row["corners"]["ff"]["periods"]["rateclk"] = 4999
    assert SP.judge(row)["verdict"] == "NOT SIGNED"
    row["corners"]["ff"]["periods"] = {"clk": 834, "rateclk": 5004}
    assert SP.judge(row)["verdict"] == "NOT SIGNED"
    row["corners"]["ff"]["periods"] = {"clk": 833, "rateclk": 4998, "independent": 1666}
    assert SP.judge(row)["verdict"] == "NOT SIGNED"
    assert not SP.edge_clock_evidence(sdc, context.replace(b'6}', b'5}'))
    assert not SP.edge_clock_evidence(sdc.replace(b'period 6 x T', b'period 5 x T'), context)


def test_phy_edge_rate_on_a_one_bit_vector_port_is_declared_and_no_other_bit():
    sdc = b"""# GENERATED by tools/die_plan/gen.py phys: partition type type_a of die_plan qwen_compute.
create_clock -name clk -period 833.0000 [get_ports {clk clk_t1}]
# PHY-edge clock (plan clock.edge_clocks): synchronous with clk, period 6 x T
create_clock -name rateclk -period 4998.0000 [get_ports {rateclk[0]}]
"""
    context = b'{"period_ps": 833.0, "time_unit_ps": 1, "port_period_mult": {"rateclk": 6}}'
    assert SP.edge_clock_evidence(sdc, context)["edge_mult"] == {"rateclk": 6}
    for other in (b"{rateclk[1]}", b"{other[0]}", b"{rateclk[0] spare}"):
        assert not SP.edge_clock_evidence(sdc.replace(b"{rateclk[0]}", other), context)


def test_native_generated_clock_cannot_replace_the_measured_primary():
    row = rec()
    row["corners"]["ff"]["periods"] = {"clk": 833, "fdi": 999.6}
    assert SP.judge(row)["verdict"] == "NOT SIGNED"
    row["corners"]["ff"]["generated_clocks"] = ["fdi"]
    assert SP.judge(row)["verdict"] == "SIGNED"
    row["corners"]["ff"]["periods"]["clk"] = 834
    assert SP.judge(row)["verdict"] == "NOT SIGNED"
    row["corners"]["ff"]["periods"].pop("clk")
    assert SP.judge(row)["verdict"] == "NOT SIGNED"
    row["corners"]["ff"]["periods"]["vclk"] = 833
    row["corners"]["ff"]["vclks"] = ["vclk"]
    assert SP.judge(row)["verdict"] == "NOT SIGNED"


def test_open_supply_terminals_are_report_only():
    # COORD 12-03: the supply-binding census never blocks, measured or not
    for pg in (dict(verdict="FAIL", open_terms=1545410, first="FILLER_1_1/VDD"),
               dict(verdict="REPORT", finding_verdict="FAIL", open_terms=4), dict(verdict="NOT RUN"), dict(verdict="PASS")):
        j = SP.judge(rec(extra=dict(pg=pg)))
        assert j["verdict"] == "SIGNED" and "pg" not in j["gates"] and not j["reasons"]
        assert any(a.startswith("pg:") for a in j["advisories"]) == (pg["verdict"] != "PASS")
    summary = dict(drc=0, tt_wns=1.0, reasons=["pg: FAIL open_terms 2"],
                   internal_hold=dict(schema="opentallas.internal_ff_hold.v1", complete=True, wns_ps=0.0, violators=0))
    assert SP.judge(summary)["verdict"] == "SIGNED"


def test_legacy_rename_keeps_judgement_and_old_records_readable():
    """12-11 rename legacy_verdict/legacy_reasons -> legacy_strict_*: verdict, reasons, gates are identical to the pre-rename judge(); old records fall back"""
    import copy
    recs = [dict(verdict="NOT SIGNED", reasons=["x: FAIL"], checks={}),
            dict(verdict="SIGNED", reasons=[], checks={})]
    for rec in recs:
        j = SP.judge(copy.deepcopy(rec))
        a = SP.apply(copy.deepcopy(rec))
        assert j["verdict"] == a["verdict"] and j["reasons"] == a["reasons"] and j["gates"] == a["profile_gates"]
        assert a["legacy_strict_verdict"] == rec["verdict"] and a["legacy_strict_reasons"] == rec["reasons"]
        assert "legacy_verdict" not in a and "legacy_reasons" not in a and "legacy_strict_verdict" in j
        assert "local_verdict" not in a and "release_qualified" not in a          # untouched fields are not created
        g = a["verdict_governs"]
        assert "only field that governs" in g and "LOCAL_PASS_NEEDS_PARENT" in g and "kit_wave" in g and "release_qualified" in g
        assert SP.legacy_strict_verdict_of(a) == rec["verdict"] and SP.legacy_strict_reasons_of(a) == rec["reasons"]
    old = dict(legacy_verdict="NOT SIGNED", legacy_reasons=["r"])          # a record written before the rename
    assert SP.legacy_strict_verdict_of(old) == "NOT SIGNED" and SP.legacy_strict_reasons_of(old) == ["r"]


def test_no_tool_reads_the_old_legacy_keys_without_the_fallback():
    import re, pathlib
    root = pathlib.Path(__file__).resolve().parents[1]
    bad = []
    for f in root.rglob("*.py"):
        if f.name.startswith("test_") or f.name == "signoff_profile.py":
            continue
        t = f.read_text(errors="replace")
        if re.search(r"""(get\(|\[)['"]legacy_(verdict|reasons)['"]""", t):
            bad.append(str(f.relative_to(root)))
    assert not bad, bad


def test_postroute_sdc_kit_marks_the_record_and_is_not_signed(tmp_path, monkeypatch):
    import signoff as SO
    monkeypatch.delenv("OT_POSTROUTE_SDC_SIGNS", raising=False)
    kit = tmp_path / "k"; kit.mkdir()
    rec = dict(verdict="SIGNED", reasons=[], inputs={"kit": str(kit)}, local_verdict="SIGNED", release_qualified=True)
    assert SO.postroute_sdc_guard(dict(rec))["verdict"] == "SIGNED" and "sdc_provenance" not in SO.postroute_sdc_guard(dict(rec))   # no marker: unchanged
    (kit / "POSTROUTE_SDC.json").write_text("{}")
    r = SO.postroute_sdc_guard(dict(rec))
    assert r["sdc_provenance"] == "post-route SDC, not golden" and r["verdict"] == "NOT SIGNED" and r["release_qualified"] is False
    assert any("post-route SDC, not golden" in a for a in r["advisories"]) and any(x.startswith("sdc_provenance:") for x in r["reasons"])
    monkeypatch.setenv("OT_POSTROUTE_SDC_SIGNS", "1")
    r2 = SO.postroute_sdc_guard(dict(rec))
    assert r2["verdict"] == "SIGNED" and r2["sdc_provenance"] == "post-route SDC, not golden"


@pytest.mark.parametrize("corner,gate", [("tt", "setup_tt"), ("ff", "hold_ff")])
@pytest.mark.parametrize("evidence", [dict(check_setup={"unclocked": 731}),
                                      dict(ck_unclocked=731, check_setup={"unclocked": 0})])
def test_unclocked_pins_invalidate_only_affected_timing_census(tmp_path, corner, gate, evidence):
    import stage2_close
    r = rec()
    r["corners"].setdefault(corner, {}).update(evidence)
    SP.apply(r)
    assert r["verdict"] == "NOT SIGNED"
    assert r["profile_gates"][gate] == "NOT RUN"
    assert r["profile_gates"]["hold_ff" if corner == "tt" else "setup_tt"] == "PASS"
    assert "731" in r["reasons"][0] and "unclocked" in r["reasons"][0]
    assert r["internal_hold"]["complete"] == (corner == "tt")
    (tmp_path / "signoff.json").write_text(json.dumps(r))
    assert "unclocked" in stage2_close.measurement_gap(tmp_path)


def test_unclocked_disables_all_path_fallback_and_summary():
    r = rec()
    ff = r.pop("corners")["ff"]
    ff.pop("std_min_start")
    ff.update(ck_unclocked=731, std_wns_min=10, std_nviol_min=0)
    r["ff_census"] = ff
    assert SP.metrics(r)[2] is None
    assert not SP.internal_hold_measurement(r)["complete"]
    ff.update(ck_errors=731, ck_unclocked=0)
    assert SP.metrics(r)[2] == 10


def test_native_zero_clock_counter_is_distinct_from_arrival_errors():
    import signoff
    log = "SO CK_ERRORS 735\nSO CK_UNCLOCKED 731\nSO DONE 1\n"
    c = signoff.corner_result(signoff.parse_session(log))
    assert c["ck_errors"] == 735 and c["ck_unclocked"] == 731
    assert "so CK_UNCLOCKED $so_ck_unclocked" in signoff.SESSION_TCL


@pytest.mark.parametrize('census', [
    'truncated', None, [], False, dict(native_wns=-10, err=0, trunc=0),
    dict(native_wns=-1, core_n=0, core_wns=0, err=0, trunc=0),
    dict(core_wns=0, core_n=False, err=0, trunc=0),
    dict(core_wns=False, core_n=0, err=0, trunc=0),
    dict(err=0, trunc=False), dict(reg=1), dict(nonport_n=1, nonport_wns=-3),
])
def test_all_path_bound_cannot_hide_invalid_internal_fields(census):
    ff = dict(done=True, std_nviol_min=0, std_wns_min=1, std_min_start=census)
    assert not SP.internal_hold_measurement(dict(corners=dict(ff=ff)))['complete']


def test_integral_float_counts_from_native_parser_and_old_all_path_bound():
    ff = dict(done=True, std_nviol_min=0.0, std_wns_min=2.7)
    assert SP.internal_hold_measurement(dict(ff_census=ff))['wns_ps'] == 2.7
    ff.update(std_min_start=dict(native_wns=0., native_n=0., core_wns=0., core_n=0., err=0., trunc=0.))
    assert SP.internal_hold_measurement(dict(ff_census=ff))['wns_ps'] == 0.0


# ---- COORD 12-22 (SIGN-QC-SLW): unlinked instances block in the DEFAULT profile (OT_SIGNOFF_PROFILE unset, autouse fixture) ----
UL_FAIL = dict(verdict="FAIL", problems=["TT: 4 instance(s) without a liberty cell: m_bt2:4:u"])


def test_unlinked_instances_block_in_default_profile():
    j = SP.judge(rec(extra=dict(unlinked_instances=UL_FAIL)))
    assert j["verdict"] == "NOT SIGNED" and j["gates"]["unlinked_instances"] == "FAIL"
    assert any(r.startswith("unlinked_instances: FAIL") and "m_bt2:4:u" in r for r in j["reasons"])
    assert not any(a.startswith("unlinked_instances: FAIL") for a in j["advisories"])


def test_unlinked_pass_or_absent_changes_nothing():
    assert SP.judge(rec(extra=dict(unlinked_instances=dict(verdict="PASS"))))["verdict"] == "SIGNED"
    assert SP.judge(rec())["verdict"] == "SIGNED" and "unlinked_instances" not in SP.judge(rec())["gates"]


def test_allowed_empty_and_blackbox_masters_are_named_as_advisories():
    j = SP.judge(rec(extra=dict(unlinked_instances=dict(
        verdict="PASS", allowed_empty_masters=dict(tt=["ot_sram_x:4:u"]), allow_empty_pattern="ot_(sram|rom)_", allow_empty_declared_by_unit=False,
        blackbox_masters=dict(tt=["tie_cell:2:u"])))))
    assert j["verdict"] == "SIGNED"
    a = " | ".join(j["advisories"])
    assert "allowed-empty masters (pattern ot_(sram|rom)_, default list, none declared by the unit) ot_sram_x" in a and "tie_cell" in a and "black box, advisory" in a
