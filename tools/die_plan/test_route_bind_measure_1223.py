"""MEASURE-1223 (COORD): every marker the clock/NDR exemption leaves is stored with its measurement, the verdict and the reason; the same table
can be made on an existing receipt/database without the router (route_bind.py measure).  Real numbers: cbf_q01_s2 f3f45e00ecac (M2, gap 29.2,
pair need 31) and slw_hc2 dc737267 (M1, gap 25.5, need 31) are measured VIOLATIONS, never exempt."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_bind as RB  # noqa: E402
from test_route_bind import odb  # noqa: E402
from test_route_bind_check_exempt import Check, OK, chk, entry, key  # noqa: E402,F401

SP = {"clk", "clknet_0_clk_t130"}
INST = "inst:u_bound.u_cland_nb_i12/u_ring.dch\\[6\\].u_dsel/y\\[39\\]$_DFF_P_ net:clknet_0_clk_t130"
CBF = dict(spacing=18, shapes=[2, 3], inst_on_net=False, gap=29.2, pair_need=31.0, pairs_ok=False, need_rule="end-to-end spacing")
TRIM = dict(spacing=18, shapes=[4, 30], inst_on_net=False, gap=25.5, pair_need=31.0, pairs_ok=False)
GOOD = dict(spacing=18, shapes=[2, 3], inst_on_net=False, gap=31.0, pair_need=31.0, pairs_ok=True)
MK = key(entry(INST, layer="M2", box=(1205.924, 2462.022, 1205.947, 2462.040)))


def verdict(info, marker=MK):
    return RB.exempt_verdict(marker, info, SP, any_layer=True)


def test_the_real_cbf_q01_marker_is_a_measured_violation_with_its_numbers():
    v, why = verdict(CBF)
    assert v == "VIOLATION" and "29.2" in why and "31.0" in why and "end-to-end spacing" in why


def test_the_real_dc737267_m1_marker_is_a_measured_violation():
    m = key(entry("net:clknet_0_clk_t54 inst:u_bound.u_u_xl2_2.g_t\\[1\\].g_e\\[64\\].m\\[1\\]$_DFFE_PP_", layer="M1", box=(377.388, 146.554, 377.415, 146.583)))
    v, why = RB.exempt_verdict(m, TRIM, {"clknet_0_clk_t54"}, any_layer=True)
    assert v == "VIOLATION" and "25.5" in why


def test_one_nm_short_of_the_pair_requirement_is_a_violation_and_the_requirement_itself_is_exempt():
    assert verdict(dict(GOOD, gap=30.0, pairs_ok=False))[0] == "VIOLATION"
    assert verdict(GOOD) == ("EXEMPT", "")


def test_a_gap_below_the_layer_default_spacing_is_a_violation_even_if_the_pair_flags_say_ok():
    v, why = verdict(dict(GOOD, gap=17.0, pair_need=18.0))
    assert v == "VIOLATION" and "default spacing" in why


@pytest.mark.parametrize("info,part", [
    (None, "no measurement"),
    (dict(GOOD, unread=True), "reader does not resolve"),
    (dict(GOOD, gap=None), "no usable gap"),
    (dict(GOOD, gap=0), "no usable gap"),
    (dict(GOOD, pairs_ok=None), "cannot be read"),
    (dict(GOOD, pair_need=None), "cannot be read"),
])
def test_without_a_readable_measurement_the_marker_stays_non_exempt_as_unmeasured(info, part):
    if isinstance(info, dict):
        info = {k: v for k, v in info.items() if not (v is None and k in ("pairs_ok", "pair_need"))} if info.get("gap") != 0 else info
    v, why = verdict(info)
    assert v == "UNMEASURED" and part in why


def test_other_classes_are_violations_with_their_reason():
    assert "not a Metal Spacing" in verdict(GOOD, key(entry(INST, rule="Short", layer="M2")))[1]
    assert "not one the exemption covers" in RB.exempt_verdict(key(entry(INST, layer="M5")), GOOD, SP, any_layer=False)[1]
    assert "no source net is a clock" in RB.exempt_verdict(MK, GOOD, {"other"}, any_layer=True)[1]
    assert "3 sources" in verdict(GOOD, key(entry(INST + " net:x", layer="M2")))[1]


@pytest.mark.parametrize("gap", [10.0, 17.99, 18.0, 29.2, 30.99, 31.0, 40.0])
@pytest.mark.parametrize("ok", [True, False, None])
@pytest.mark.parametrize("need", [18.0, 31.0, None])
def test_the_verdict_is_exempt_exactly_when_exempt_says_so(gap, ok, need):
    info = dict(spacing=18, shapes=[2, 3], inst_on_net=False, gap=gap, pair_need=need, pairs_ok=ok)
    assert (verdict(info)[0] == "EXEMPT") == RB.exempt(MK, info, SP, any_layer=True)


def test_the_receipt_stores_the_measurement_of_every_marker_that_stays(chk):
    good = entry("net:VDD net:clk")
    bad = entry(INST, layer="M2", box=(1205.924, 2462.022, 1205.947, 2462.040))
    r = good + bad
    e = chk.run(r, special=("clk", "clknet_0_clk_t130"), gaps={key(good): OK, key(bad): CBF})
    assert (e["drc"], e["markers_exempt"]) == (1, 1) and RB.fault(chk.tmp / "base", e) is None
    (row,) = e["unexempt_measured"]
    assert row["marker"] == key(bad) and row["verdict"] == "VIOLATION" and row["gap"] == 29.2 and row["pair_need"] == 31.0 and row["spacing"] == 18


def test_a_marker_without_a_measurement_is_listed_unmeasured_and_still_counted(chk):
    good = entry("net:VDD net:clk")
    bad = entry(INST, layer="M2", box=(1205.924, 2462.022, 1205.947, 2462.040))
    e = chk.run(good + bad, special=("clk", "clknet_0_clk_t130"), gaps={key(good): OK})
    assert e["drc"] == 1 and [(r["marker"], r["verdict"]) for r in e["unexempt_measured"]] == [(key(bad), "UNMEASURED")]


def test_measure_on_an_existing_database_gives_the_table_and_writes_no_receipt(tmp_path, monkeypatch):
    p = odb(tmp_path / "base" / "6_final.odb")
    good, bad = entry("net:VDD net:clk"), entry(INST, layer="M2", box=(1205.924, 2462.022, 1205.947, 2462.040))
    rpt = tmp_path / "x.drc.rpt"
    rpt.write_text(good + bad + entry("net:VDD net:other", box=(0.5, 0.5, 0.537, 0.527)))
    calls = []

    def digest(self_, seed, final, seed_sha, **kw):
        calls.append(kw)
        return dict(gaps={key(good): OK, key(bad): CBF})
    monkeypatch.setattr(RB.Session, "digest", digest)
    res = RB.measure_markers(p, rpt, ["clk", "clknet_0_clk_t130"], "img", work=tmp_path / "w", mem=8)
    assert res["eligible"] == 2 and res["total"] == 3                      # the third marker (VDD against a net that is no clock) is not eligible
    assert {r["marker"]: r["verdict"] for r in res["rows"]} == {key(good): "EXEMPT", key(bad): "VIOLATION"}
    assert len(calls) == 1 and calls[0]["tag"] == "check_gaps" and RB.receipts(tmp_path / "base") == []     # one digest, no router, no receipt


def test_special_net_names_with_backslashes_are_read_like_the_report_names(tmp_path, monkeypatch):
    p = odb(tmp_path / "base" / "6_final.odb")
    m = entry("net:VDD net:clknet_0_fclk[0]")
    rpt = tmp_path / "y.drc.rpt"
    rpt.write_text(m)
    monkeypatch.setattr(RB.Session, "digest", lambda self_, *a, **kw: dict(gaps={key(m): OK}))
    assert RB.measure_markers(p, rpt, ["clknet_0_fclk\\[0\\]"], "img", work=tmp_path / "w", mem=8)["eligible"] == 1


def test_the_stored_table_is_capped_and_sorted():
    ms = [key(entry(INST, layer="M2", box=(1.0, 1.0 + i * 0.1, 1.023, 1.018 + i * 0.1))) for i in range(RB.LEFT_CAP + 30)]
    rows = RB.left_table(ms, {}, SP)
    assert len(rows) == RB.LEFT_CAP and [r["marker"] for r in rows] == sorted(ms)[:RB.LEFT_CAP] and {r["verdict"] for r in rows} == {"UNMEASURED"}


def test_the_measure_command_refuses_without_a_named_special_net(tmp_path, capsys):
    p = odb(tmp_path / "6_final.odb")
    a = type("A", (), dict(odb=str(p), receipt=None, special_nets="", drc_rpt="x", image="i", docker="d", work=None, out=None, all=False))()
    assert RB.run_measure(a) == 3 and "no clock" in capsys.readouterr().out


def test_pair_need_rule_names_the_rule_that_sets_the_value():
    import route_geom as G
    from test_route_bind_exempt_geom import M3G, SIG
    n, r = G.pair_need_rule(M3G, SIG, (0, 129, 18, 300))
    assert (n, r) == (31, "end-to-end spacing") and G.pair_need(M3G, SIG, (0, 129, 18, 300)) == 31
    assert G.pair_need_rule(M3G, SIG, (35, 0, 53, 100)) == (18, "default spacing")
    assert G.pair_need_rule(M3G, SIG, (18 + 13, 100 + 14, 60, 300)) == (20, "corner spacing")
    assert G.pair_need_rule(M3G, SIG, SIG) == (None, None) and G.pair_need_rule(None, SIG, SIG) == (None, None)


def test_the_keepout_rule_is_named_and_measure_stores_the_rule_of_the_largest_need():
    import route_geom as G
    from test_route_bind_exempt_geom import M2G, nets  # noqa: F401
    assert G.pair_need_rule(M2G, (0, 0, 18, 100), (0, 125, 100, 300)) == (31, "end-of-line keepout")
    from test_route_bind_exempt_geom import Side, marker  # noqa: F401
    L = ["SPECIALNETS 1 ;", "- sig + USE SIGNAL + ROUTED M3 18 ( 1000 0 ) ( 1000 200 ) NEW M3 18 ( 1036 230 ) ( 1036 800 ) ;", "END SPECIALNETS",
         "NETS 1 ;", "- clk + USE CLOCK + ROUTED M3 ( 1036 0 ) ( 1036 200 ) ;", "END NETS"]
    mk = marker("M3", "net:sig net:clk")
    r = G.measure(Side(L), [mk])[mk]
    assert r["pair_need"] == 31 and r["need_rule"] == "end-to-end spacing"


# ---- review of #1033 (PR-REVIEW acfff00f12eacf523): reason texts and untested parts ---------------------------------------------------------
def test_a_gap_below_the_default_with_no_pair_information_is_a_violation_not_unmeasured():
    v, why = verdict(dict(spacing=18, shapes=[2, 3], inst_on_net=False, gap=10.0))
    assert v == "VIOLATION" and "default spacing 18" in why


def test_a_one_source_marker_says_what_is_wrong_with_it():
    one = key(entry("net:clk", layer="M1"))
    v, why = RB.exempt_verdict(one, dict(spacing=18, notch_clear=False), {"clk"})
    assert v == "VIOLATION" and "one source" in why and "narrower" in why
    v, why = RB.exempt_verdict(one, dict(spacing=18), {"clk"})
    assert v == "UNMEASURED" and "one source" in why
    assert RB.exempt_verdict(one, dict(spacing=18, notch_clear=True), {"clk"}) == ("EXEMPT", "")


def test_an_instance_not_on_the_net_without_shape_counts_is_unmeasured_with_that_reason():
    for shapes in (None, [], [2, 0], [2, 3.0]):
        info = dict(spacing=18, inst_on_net=False, gap=31.0, pair_need=31.0, pairs_ok=True)
        if shapes is not None:
            info["shapes"] = shapes
        v, why = verdict(info)
        assert v == "UNMEASURED" and "shape counts" in why, (shapes, v, why)


def test_the_receipt_refusal_and_the_cap_are_pinned(tmp_path, capsys):
    p = odb(tmp_path / "6_final.odb")
    rc = tmp_path / "route_binding.json"
    rc.write_text(json.dumps({"entries": [dict(kind="router", odb_sha256="0" * 64, special_nets=["clk"])]}))
    a = type("A", (), dict(odb=str(p), receipt=str(rc), special_nets="", drc_rpt="x", image="i", docker="d", work=None, out=None, all=False))()
    assert RB.run_measure(a) == 3 and "no router entry" in capsys.readouterr().out
    assert RB.LEFT_CAP == 200


def test_measure_reads_the_special_nets_of_the_receipt_and_covers_higher_layers_too(tmp_path, monkeypatch, capsys):
    p = odb(tmp_path / "base" / "6_final.odb")
    m5 = entry("net:VDD net:clk", layer="M5", box=(1.0, 1.0, 1.037, 1.018))
    m1 = entry("net:VDD net:clk")
    rpt = tmp_path / "z.drc.rpt"
    rpt.write_text(m1 + m5)
    rc = tmp_path / "route_binding.json"
    rc.write_text(json.dumps({"entries": [dict(kind="router", odb_sha256=RB.sha256(p), special_nets=["clk"])]}))
    monkeypatch.setattr(RB.Session, "digest", lambda self_, *a, **kw: dict(gaps={key(m1): OK, key(m5): dict(OK, rule_min=18)}))
    out = tmp_path / "o.json"
    a = type("A", (), dict(odb=str(p), receipt=str(rc), special_nets="", drc_rpt=str(rpt), image="i", docker="d", work=str(tmp_path / "w"), out=str(out), all=True))()
    assert RB.run_measure(a) == 0
    text = capsys.readouterr().out
    assert "ROUTE_BIND MEASURE sha" in text and "markers 2 eligible 2 not-exempt 0" in text and json.loads(out.read_text())["eligible"] == 2
