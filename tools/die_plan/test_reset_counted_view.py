"""QC-RESET-PINS 12-22: a die kit that takes a block as built (closed view) drives the reset wavefront only from the
reset / START outputs that block really has.  Before: the fresh plan solve gave sle_sc_v2 an rst_o_0 / start_o_0 its
counted block never had (qwen_compute kit: route_pin_not_in_abstract 4)."""
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import abut_netlist as AN  # noqa: E402
import die_trial as DT  # noqa: E402
import reset_route as RR  # noqa: E402
import reset_tree as RT  # noqa: E402
import schema as S  # noqa: E402


def plan(**reset):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    raw.setdefault("reset", {}).update(release="wavefront", start="broadcast", **reset)
    return S.Plan(raw)


def built_views(tmp_path, drop=()):
    """the blocks as BUILT from the tiny plan: one LEF per type with its real reset / START pins; drop {type: [pin]}"""
    p = plan()
    out = {}
    for tn in p.types:
        text, _ = DT.abstract_lef(p, tn, reset_infra=True)
        for pin in dict(drop).get(tn, ()):
            text, n = re.subn(rf"  PIN {pin}\n.*?  END {pin}\n", "", text, flags=re.S)
            assert n == 1, (tn, pin)
        f = tmp_path / tn / f"{p.types[tn]['module']}.lef"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text)
        out[tn] = f
    return out


def moved_plan():
    """the same die after a plan change that moves the fresh solve: src enters at another face site, so a fresh solve
    gives type mid another reset output than its built block has."""
    p0 = plan()
    site = next(s["xy"] for s in RT.face_sites(p0, "src") if s["face"] == "E" and abs(s["xy"][1] - 756.0) < 60)
    return plan(in_sites={"src": list(site)})


def net(p):
    n = RR.network(p)
    return json.dumps(dict(bindings=n["bindings"], edges=n["edges"], wires=n["wires"]), sort_keys=True)


def route_pins_not_in_views(p, views):
    """the kit's abutment rule route_pin_not_in_abstract, on the reset / START pins of the route netlist"""
    bad = []
    for part, b in RR.network(p)["bindings"].items():
        tn = p.parts[part]["type"]
        if tn not in views:
            continue
        (_m, mac), = AN.lef_macros(views[tn].read_text()).items()
        bad += [f"{part}.{pin}" for pin in b if pin not in mac["pins"] and pin + "[0]" not in mac["pins"]]
    return sorted(bad)


def test_fresh_solve_invents_an_output_the_built_block_lacks(tmp_path):
    """the defect, on the plan alone: without the counted views the moved plan binds a pin no built mid block has"""
    views = built_views(tmp_path)
    assert route_pins_not_in_views(plan(), views) == []
    assert route_pins_not_in_views(moved_plan(), views) != []


def test_counted_views_drive_the_wavefront_from_real_pins_only(tmp_path):
    views = built_views(tmp_path)
    p = moved_plan()
    rows = RT.install_counted_view_pins(p, views)
    assert set(rows) == set(p.types)
    assert route_pins_not_in_views(p, views) == []
    w = RT.wf_plan(p)
    assert not w["unreachable"] and not w["long_hops"]
    assert max(r.get("hop_um", 0.0) for r in w["parts"].values()) <= w["hop_um"]
    # every type's pins are the built ones, name for name and site for site: the die is the one the blocks were built for
    assert net(p) == net(plan())
    built = RT.wf_plan(plan())
    for tn, t in w["types"].items():
        assert t["outs"] == built["types"][tn]["outs"] and t["in_um"] == built["types"][tn]["in_um"]
        assert w["start"]["types"][tn] == built["start"]["types"][tn]
    assert {k: r["release"] for k, r in w["parts"].items()} == {k: r["release"] for k, r in built["parts"].items()}


def test_agreeing_views_change_nothing(tmp_path):
    views = built_views(tmp_path)
    p, q = plan(), plan()
    RT.install_counted_view_pins(q, views)
    assert json.dumps(RT.wf_plan(p), sort_keys=True, default=str) == json.dumps(RT.wf_plan(q), sort_keys=True, default=str)
    assert net(p) == net(q)


def test_no_view_installs_nothing():
    p = plan()
    assert RT.install_counted_view_pins(p, {}) == {} and not hasattr(p, "_counted_view_reset_pins")
    assert RT.counted_view_pins(p, "mid") is None


def test_a_real_output_the_solve_does_not_need_stays_a_pin(tmp_path):
    """sle_fe_v2: the block has rst_o_2, the fresh solve only needs rst_o_0..1; names must not shift"""
    views = built_views(tmp_path)
    text = views["sink"].read_text()
    extra = "".join(f"  PIN {n}\n    DIRECTION OUTPUT ;\n    USE SIGNAL ;\n    PORT\n      LAYER M7 ;\n"
                    f"        RECT {x - .016:.4f} 107.7840 {x + .016:.4f} 108.2160 ;\n    END\n  END {n}\n"
                    for n, x in (("rst_o_0", 8.16), ("start_o_0", 10.32)))
    views["sink"].write_text(text.replace("END " + plan().types["sink"]["module"], extra + "END " + plan().types["sink"]["module"]))
    p = plan()
    RT.install_counted_view_pins(p, views)
    assert [o[0] for o in RT.out_pins(p, "sink")] == ["rst_o_0"]
    assert [o[0] for o in RT.start_out_pins(p, "sink")] == ["start_o_0"]
    assert RT.out_pins(p, "sink")[0][1:] == (8.16, 108.0)
    b = RR.network(p)["bindings"]["pb"]
    assert "rst_o_0" in b and route_pins_not_in_views(p, views) == []
    assert {k: r.get("source") for k, r in RT.wf_plan(p)["parts"].items()} == \
        {k: r.get("source") for k, r in RT.wf_plan(plan())["parts"].items()}


def test_consumer_without_a_legal_real_source_stops_by_name(tmp_path):
    """mid is built without its west output: pm1 (and behind it pa) has no real source within the hop"""
    views = built_views(tmp_path, drop={"mid": ["rst_o_1", "start_o_1"]})
    p = plan()
    RT.install_counted_view_pins(p, views)
    with pytest.raises(ValueError) as ex:
        RR.network(p)
    msg = str(ex.value)
    assert "no legal reset source for" in msg and "pm1 (mid): nearest source pm2.rst_o_0 is" in msg
    assert "pa (src)" in msg and "counted views" in msg
    assert "pb (sink)" not in msg


def test_no_output_at_all_stops_by_name(tmp_path):
    views = built_views(tmp_path, drop={"mid": ["rst_o_0", "start_o_0", "rst_o_1", "start_o_1"]})
    p = plan()
    RT.install_counted_view_pins(p, views)
    assert RT.out_pins(p, "mid") == []
    with pytest.raises(ValueError, match=r"no legal reset source for pa \(src\): no reset output of any partition"):
        RR.network(p)


def test_missing_start_twin_stops_by_name(tmp_path):
    views = built_views(tmp_path, drop={"mid": ["start_o_1"]})
    p = plan()
    RT.install_counted_view_pins(p, views)
    with pytest.raises(ValueError, match=r"START source lacks native output pm\d\.start_o_1"):
        RR.network(p)


@pytest.mark.parametrize("drop,why", [
    (["arst_n"], "has no arst_n pin"),
    (["rst_o_0", "start_o_0"], "not numbered 0..n-1"),
])
def test_view_the_solve_cannot_represent_stops_by_name(tmp_path, drop, why):
    views = built_views(tmp_path, drop={"mid": drop})
    with pytest.raises(RT.ResetError, match=r"counted view of type mid .*" + re.escape(why)):
        RT.install_counted_view_pins(plan(), views)


def test_missing_start_i_stops_by_name(tmp_path):
    views = built_views(tmp_path, drop={"src": ["start_i"]})
    p = plan()
    RT.install_counted_view_pins(p, views)
    with pytest.raises((RT.ResetError, ValueError), match=r"counted view of type src .*has no start_i pin"):
        RR.network(p)


def test_install_after_a_solve_drops_the_stale_solve(tmp_path):
    views = built_views(tmp_path)
    p = moved_plan()
    stale = net(p)
    RT.install_counted_view_pins(p, views)
    assert net(p) != stale and net(p) == net(plan())


def test_bound_top_agreement_lists_every_differing_edge(tmp_path, capsys):
    views = built_views(tmp_path)
    p = plan()
    RT.install_counted_view_pins(p, views)
    n = RR.network(p)
    bits = {}
    for tn in p.types:
        bits[tn] = {}
        for bus, bit, *_ in DT.gen_phys.type_pins(p, tn):
            bits[tn][bus] = max(bits[tn].get(bus, 0), bit + 1)
    rv, _ = DT.route_netlist(p, bits, channel_nets=False, reset_infra=True)
    same = DT.reset_bound_agreement(p, n, AN.Top(rv))
    assert same["differ"] == [] and same["same"] == same["edges"] == 6 and same["counted_differ"] == 0
    moved = rv.replace(".arst_n(rstw_pm1_rst_o_1)", ".arst_n(rstw_pm2_rst_o_0)")
    assert moved != rv
    with pytest.raises(ValueError, match=r"differs from the bound top on 1 edges of counted blocks.*"
                                         r"pa\.arst_n takes pm1\.rst_o_1 .*bound top gives it net \('rstw_pm2_rst_o_0', 0\)"):
        DT.reset_bound_agreement(p, n, AN.Top(moved))
    assert "RESET_BOUND_DIFF pa.arst_n: route source pm1.rst_o_1" in capsys.readouterr().out
    # the bound top's registered die relays on a hop are walked back to the output that feeds them
    relayed = rv.replace(".arst_n(rstw_pm1_rst_o_1)", ".arst_n(rstw_rl_pa_2)").replace(
        "endmodule", "  wire rstw_rl_pa_1;\n  wire rstw_rl_pa_2;\n"
        "  ot_dp_rrelay u_rstw_rl_pa_1 (.clk(clk), .d(rstw_pm1_rst_o_1), .q(rstw_rl_pa_1));\n"
        "  ot_dp_rrelay u_rstw_rl_pa_2 (.clk(clk), .d(rstw_rl_pa_1), .q(rstw_rl_pa_2));\nendmodule")
    assert relayed != rv
    through = DT.reset_bound_agreement(p, n, AN.Top(relayed))
    assert through["differ"] == [] and through["same"] == 6
    # between two plan abstracts (no counted view on either end) it stays the listed latency advisory
    q = plan()
    rep = DT.reset_bound_agreement(q, RR.network(q), AN.Top(moved))
    assert [d[:2] for d in rep["differ"]] == [["pa.arst_n", "pm1.rst_o_1"]] and rep["counted_differ"] == 0
