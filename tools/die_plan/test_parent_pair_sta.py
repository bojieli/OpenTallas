"""R43-05 / T28: the parent-context port-start check of kitless tiles (report-only).  Synthetic: the shapes of the two kitless QC units."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import parent_pair_sta as P  # noqa: E402

PORTS = ["arst_n", "cland_tstart_in", "start_i"]


def test_unit_with_minus_110_port_start_fails():            # sle_su_l1__clc6d66f5b: 3 fails, worst -110.26
    sl = {"arst_n": dict(hold_ff_ps=-110.26, setup_ps=11.3), "cland_tstart_in": dict(hold_ff_ps=-40.0, setup_ps=20.0), "start_i": dict(hold_ff_ps=-3.5, setup_ps=30.0)}
    v, rows = P.judge_ports(sl, PORTS)
    assert v == "FAIL" and [r["status"] for r in rows] == ["FAIL"] * 3
    rec = P.receipt(sl, PORTS)
    assert rec["verdict"] == "FAIL" and rec["worst_needed_extra_ps"] == 110.26 and rec["fail_ports"] == PORTS


def test_unit_with_minus_81_and_negative_setup_fails():     # slw_su_l0__cl1e5219ea: worst -80.74, TT -22.42
    sl = {"arst_n": dict(hold_ff_ps=-80.74, setup_ps=-22.42), "start_i": dict(hold_ff_ps=5.0, setup_ps=40.0)}
    v, rows = P.judge_ports(sl, ["arst_n", "start_i"])
    assert v == "FAIL" and "setup TT" in rows[0]["why"] and rows[1]["status"] == "PASS_STANDIN"


def test_clean_unit_passes_but_never_as_real_parent_on_a_standin():
    sl = {p: dict(hold_ff_ps=12.0, setup_ps=125.97) for p in PORTS}      # slw_su_l1__clcc9d0155
    assert P.judge_ports(sl, PORTS)[0] == "PASS_STANDIN"
    assert P.judge_ports(sl, PORTS, "real")[0] == "PASS"
    rec = P.receipt(sl, PORTS)
    assert rec["verdict"] == "INCOMPLETE" and rec["parent_verdict"] == "PASS_STANDIN" and rec["qualification"]["complete"] is False
    assert P.receipt(sl, PORTS, "real")["verdict"] == "PASS"


def test_missing_measurement_or_no_ports_is_incomplete_never_pass():
    assert P.judge_ports({"arst_n": dict(hold_ff_ps=1.0, setup_ps=1.0)}, PORTS)[0] == "INCOMPLETE"
    assert P.judge_ports({}, [])[0] == "INCOMPLETE"
    assert P.judge_ports({"a": dict(hold_ff_ps=None, setup_ps=None)}, ["a"])[0] == "INCOMPLETE"


def test_cli_judge_and_tcl(tmp_path, capsys):
    rec = tmp_path / "signoff.json"
    rec.write_text(json.dumps({"io_hold": {"input_ports": PORTS}}))
    sl = tmp_path / "port_slacks.json"
    sl.write_text(json.dumps({"ports": {"arst_n": dict(hold_ff_ps=-110.26, setup_ps=11.3), "cland_tstart_in": dict(hold_ff_ps=1, setup_ps=1), "start_i": dict(hold_ff_ps=1, setup_ps=1)}}))
    out = tmp_path / "r.json"
    assert P.main(["judge", "--slacks", str(sl), "--ports-json", str(rec), "--out", str(out)]) == 1
    assert "FAIL arst_n" in capsys.readouterr().out and json.loads(out.read_text())["schema"] == P.SCHEMA
    assert P.main(["tcl", "--odb", "x.odb", "--sdc", "c.sdc", "--ports-json", str(rec), "--lib-ff", "ff.lib", "--out", str(tmp_path / "o")]) == 0
    t = (tmp_path / "o" / "port_slacks.tcl").read_text()
    assert "arst_n cland_tstart_in start_i" in t and "read_sdc c.sdc" in t


def test_session_head_and_measure(tmp_path):
    sess = tmp_path / "session.tcl"
    sess.write_text("ot_lib_load FF /out/libraries.json\nread_db /base/6_final.odb\nread_spef /base/6_final.spef\nread_sdc /sdc/golden.sdc\n"
                    "set_clock_uncertainty 0 -setup [all_clocks]\nset_propagated_clock [all_clocks]\nso CORNER FF\nreport_checks\n")
    h = P.session_head(sess.read_text())
    assert h.endswith("set_propagated_clock [all_clocks]\n") and "report_checks" not in h and "read_sdc /sdc/golden.sdc" in h
    rec = tmp_path / "signoff.json"
    rec.write_text(json.dumps({"io_hold": {"input_ports": PORTS}}))
    assert P.main(["tcl", "--session", str(sess), "--ports-json", str(rec), "--out", str(tmp_path / "o")]) == 0
    t = (tmp_path / "o" / "port_slacks.tcl").read_text()
    assert t.index("read_sdc") < t.index("report_checks") and "arst_n cland_tstart_in start_i" in t and "/out/port_slacks.json" in t
    import pytest
    with pytest.raises(ValueError):
        P.session_head("read_db x\n")


EP = "endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\n" \
     "u_bound.u_rst_in/q$_DFF_P_/D\tarst_n\tport\treg\t-110.26\n" \
     "u_bound.u_run_in/q$_DFF_P_/D\tstart_i[0]\tport\treg\t-109.74\n" \
     "u_x/q/D\tstart_i[0]\tport\treg\t-20.0\n" \
     "u_y/q/D\tsomereg/Q\treg\treg\t-5.0\n"


def test_ep_tsv_route_on_the_real_clc6d66f5b_rows():
    sl = P.slacks_from_ep_tsv(EP, ["arst_n", "cland_tstart_in", "start_i"])
    assert sl["arst_n"]["hold_ff_ps"] == -110.26 and sl["start_i"]["hold_ff_ps"] == -109.74 and sl["cland_tstart_in"]["hold_ff_ps"] == 0.0
    v, rows = P.judge_ports(sl, ["arst_n", "cland_tstart_in", "start_i"])
    assert v == "FAIL" and [r["status"] for r in rows] == ["FAIL", "INCOMPLETE", "FAIL"]
    assert P.receipt(sl, ["arst_n", "cland_tstart_in", "start_i"])["worst_needed_extra_ps"] == 110.26


def test_ep_tsv_clean_unit_and_cli(tmp_path, capsys):
    clean = "endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\n"
    ep = tmp_path / "ep_ff.tsv"
    ep.write_text(clean)
    rec = tmp_path / "signoff.json"
    rec.write_text(json.dumps({"io_hold": {"input_ports": ["arst_n", "start_i"]}}))
    assert P.main(["ep", "--ep-tsv", str(ep), "--ports-json", str(rec)]) == 2
    assert "PARENT_PAIR_STA INCOMPLETE" in capsys.readouterr().out
    ep.write_text(EP)
    assert P.main(["ep", "--ep-tsv", str(ep), "--ports-json", str(rec), "--out", str(tmp_path / "o.json")]) == 1
    assert "FAIL arst_n" in capsys.readouterr().out


def test_ports_of_a_kitless_record_include_the_std_min_start_ports(tmp_path, capsys):
    rec = {"io_hold": {"input_ports": ["cws3_i", "x_su_c_i"]}, "corners": {"ff": {"std_min_start": {"ports": ["arst_n", "start_i"]}}}}
    assert P.record_ports(rec) == ["arst_n", "cws3_i", "start_i", "x_su_c_i"]
    ep = tmp_path / "ep_ff.tsv"                                   # slw_su_l0__cl1e5219ea: -80.74 / -80.33, ports not in io_hold.input_ports
    ep.write_text("endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\nu/D\tstart_i[0]\tport\treg\t-80.74\nv/D\tarst_n\tport\treg\t-80.33\n")
    r = tmp_path / "signoff.json"
    r.write_text(json.dumps(rec))
    assert P.main(["ep", "--ep-tsv", str(ep), "--ports-json", str(r)]) == 1
    out = capsys.readouterr().out
    assert "FAIL start_i" in out and "worst_needed_extra_ps 80.74" in out

def test_each_corner_required_even_for_real_sender():
    for key in ('hold_ff_ps', 'setup_ps'):
        for invalid in (None, float('nan'), float('inf'), False, '0'):
            values = dict(hold_ff_ps=1, setup_ps=1)
            values[key] = invalid
            r = P.receipt({'bus': values}, ['bus'], 'real')
            assert r['verdict'] == 'INCOMPLETE' and r['qualification']['complete'] is False
            values['setup_ps' if key == 'hold_ff_ps' else 'hold_ff_ps'] = -1
            assert P.receipt({'bus': values}, ['bus'], 'real')['verdict'] == 'FAIL'


def test_generated_ff_session_cannot_supply_tt_setup():
    for template in (P.TCL, P.MEASURE):
        assert 'setup_ff_ps' in template and 'setup_ps' not in template
    row = dict(hold_ff_ps=2, setup_ff_ps=12)
    assert P.receipt({'a': row}, ['a'], 'real')['verdict'] == 'INCOMPLETE'
