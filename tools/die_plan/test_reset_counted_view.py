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


def twin_output_views(tmp_path):
    """mid is built with a third output on its east face, as near to pb as rst_o_0 (coll_f4 -> native59 / tt_ctlm)"""
    views = built_views(tmp_path)
    mod = plan().types["mid"]["module"]
    extra = "".join(f"  PIN {n}\n    DIRECTION OUTPUT ;\n    USE SIGNAL ;\n    PORT\n      LAYER M7 ;\n"
                    f"        RECT {x - .016:.4f} 755.7840 {x + .016:.4f} 756.2160 ;\n    END\n  END {n}\n"
                    for n, x in (("rst_o_2", 854.88), ("start_o_2", 852.72)))
    views["mid"].write_text(views["mid"].read_text().replace("END " + mod, extra + "END " + mod))
    return views


def route_text(p):
    bits = {}
    for tn in p.types:
        bits[tn] = {}
        for bus, bit, *_ in DT.gen_phys.type_pins(p, tn):
            bits[tn][bus] = max(bits[tn].get(bus, 0), bit + 1)
    return DT.route_netlist(p, bits, channel_nets=False, reset_infra=True)[0]


def test_bound_top_output_number_wins_over_an_equal_free_choice(tmp_path):
    views = twin_output_views(tmp_path)
    free = plan()
    RT.install_counted_view_pins(free, views)
    assert RT.wf_plan(free)["parts"]["pb"]["source"] == "pm2.rst_o_0"         # the free solve's pick of the two
    # the bound top of the built die feeds pb from the OTHER output
    ref = plan()
    RT.install_counted_view_pins(ref, views, {"pb": ("pm2", 2)})
    bound = AN.Top(route_text(ref))
    assert DT.bound_reset_sources(plan(), bound) == {"pa": ("pm1", 1), "pb": ("pm2", 2), "pm1": ("pm2", 1)}
    p = plan()
    DT.install_counted_views(p, views, bound)
    w = RT.wf_plan(p)
    assert w["parts"]["pb"]["source"] == "pm2.rst_o_2" and not w["unreachable"] and not w["long_hops"]
    n = RR.network(p)
    assert n["bindings"]["pb"]["arst_n"] == "rstw_pm2_rst_o_2" and n["bindings"]["pb"]["start_i"] == "stw_pm2_start_o_2"
    rep = DT.reset_bound_agreement(p, n, bound)
    assert rep["differ"] == [] and rep["same"] == rep["edges"] == 6
    # same signal, same depth: either output releases pb at the same cycle; the bound choice is still the one emitted
    assert w["parts"]["pb"]["release"] == RT.wf_plan(free)["parts"]["pb"]["release"]
    assert w["parts"]["pb"]["hop_um"] == RT.wf_plan(free)["parts"]["pb"]["hop_um"]


def test_the_swapped_pair_is_red(tmp_path):
    """mutation of the case above: the solve left free (the two outputs swapped against the bound top) stops by name"""
    views = twin_output_views(tmp_path)
    ref = plan()
    RT.install_counted_view_pins(ref, views, {"pb": ("pm2", 2)})
    bound = AN.Top(route_text(ref))
    free = plan()
    RT.install_counted_view_pins(free, views)
    with pytest.raises(ValueError, match=r"differs from the bound top on 2 edges of counted blocks.*"
                                         r"pb\.arst_n takes pm2\.rst_o_0 .*pb\.start_i takes pm2\.start_o_0"):
        DT.reset_bound_agreement(free, RR.network(free), bound)


def test_bound_source_out_of_the_hop_stops_by_name_and_is_never_replaced(tmp_path):
    views = built_views(tmp_path)
    p = plan()
    RT.install_counted_view_pins(p, views, {"pa": ("pm2", 0)})
    with pytest.raises(ValueError, match=r"no legal reset source for pa \(src\): nearest source pm2\.rst_o_0 is"):
        RR.network(p)


def test_bound_source_only_binds_outputs_a_counted_block_has(tmp_path):
    views = built_views(tmp_path)
    del views["mid"]                                  # mid is a plan abstract: its consumers are solved freely
    p = plan()
    RT.install_counted_view_pins(p, views, {"pb": ("pm2", 7), "pa": ("pm1", 0)})
    assert p._counted_bound_sources == {}
    assert net(p) == net(plan())


def test_bound_source_wins_over_a_plan_parent_pin_and_the_override_is_recorded(tmp_path, capsys):
    views = twin_output_views(tmp_path)
    ref = plan()
    RT.install_counted_view_pins(ref, views, {"pb": ("pm2", 2)})
    bound = AN.Top(route_text(ref))
    p = plan(parent_pins={"pb": "pm1", "pm1": "pm2"})       # pb: another parent; pm1: the bound parent (no override)
    DT.install_counted_views(p, views, bound)
    w = RT.wf_plan(p)
    assert w["parts"]["pb"]["source"] == "pm2.rst_o_2" and not w["unreachable"]
    rep = DT.reset_bound_agreement(p, RR.network(p), bound)
    assert rep["differ"] == [] and rep["plan_parent_pins_overridden"] == [
        dict(consumer="pb", type="sink", plan_parent="pm1", bound_parent="pm2", bound_output="rst_o_2")]
    assert "RESET_PLAN_PIN_OVERRIDDEN 1 plan reset.parent_pins rows" in capsys.readouterr().out


def test_declared_renumbering_follows_the_bound_top_by_site_not_by_number(tmp_path, monkeypatch, capsys):
    """coll_ftc: the counted block numbers its outputs otherwise than the bound top (bind rst_o_1 = block rst_o_2)"""
    views = twin_output_views(tmp_path)
    ref = plan()                                    # the bound top: pb from pm2.rst_o_2, pm1 from pm2.rst_o_1
    RT.install_counted_view_pins(ref, views, {"pb": ("pm2", 2)})
    bound = AN.Top(route_text(ref))
    # the counted mid block has the same pins with rst_o_1 and rst_o_2 (and their START twins) named the other way round
    text = views["mid"].read_text()
    for a, b in (("rst_o_1", "X1"), ("rst_o_2", "rst_o_1"), ("X1", "rst_o_2"),
                 ("start_o_1", "Y1"), ("start_o_2", "start_o_1"), ("Y1", "start_o_2")):
        text = re.sub(rf"\b{a}\b", b, text)
    views["mid"].write_text(text)
    # undeclared: the bound numbers point at pins out of the hop -> named stop, nothing is moved silently
    p = plan()
    DT.install_counted_views(p, views, bound)
    with pytest.raises(ValueError, match=r"no legal reset source for .*nearest source pm\d\.rst_o_\d is"):
        RR.network(p)
    # declared: the solve follows the bound top's connections under the block's own numbers
    monkeypatch.setattr(AN, "BOUND_PIN_ALIAS", dict(AN.BOUND_PIN_ALIAS))
    monkeypatch.setenv(DT.BOUND_RENUMBER_ENV, "mid:1=2,2=1")
    p = plan()
    rec = DT.install_counted_views(p, views, bound)
    assert rec["mid"]["bound_renumber"] == {"1": 2, "2": 1}
    assert "RESET_BOUND_RENUMBER mid: bound top output k -> counted block output: rst_o_1 -> rst_o_2, rst_o_2 -> rst_o_1" \
        in capsys.readouterr().out
    w = RT.wf_plan(p)
    assert not w["unreachable"] and not w["long_hops"]
    assert w["parts"]["pb"]["source"] == "pm2.rst_o_1" and w["parts"]["pm1"]["source"] == "pm2.rst_o_2"
    n = RR.network(p)
    rep = DT.reset_bound_agreement(p, n, bound)
    assert rep["differ"] == [] and rep["same"] == rep["edges"] == 6 and rep["bound_renumber"] == {"mid": {"1": 2, "2": 1}}
    assert AN.BOUND_PIN_ALIAS[(plan().types["mid"]["module"], "rst_o_2")] == "rst_o_1"
    assert AN.BOUND_PIN_ALIAS[(plan().types["mid"]["module"], "start_o_1[0]")] == "start_o_2"
    # same release, same hops as the die the bound top describes: a renaming, not a rewiring
    wr = RT.wf_plan(ref)
    assert {k: (r["release"], r.get("hop_um")) for k, r in w["parts"].items()} == \
        {k: (r["release"], r.get("hop_um")) for k, r in wr["parts"].items()}
    # mutation: the pair declared the wrong way round (identity) is the undeclared case -> red
    monkeypatch.setenv(DT.BOUND_RENUMBER_ENV, "mid:1=1,2=2")
    p = plan()
    DT.install_counted_views(p, views, bound)
    with pytest.raises(ValueError, match="no legal reset source for"):
        RR.network(p)


@pytest.mark.parametrize("spec", ["mid:1=2", "mid:1=2,2=2", "nosuch:0=1,1=0", "mid:a=b", "mid:1=2,2=1;mid:1=2,2=1"])
def test_renumbering_must_be_a_permutation_of_a_plan_type(spec):
    with pytest.raises(ValueError, match="OT_RESET_BOUND_RENUMBER"):
        DT.bound_renumber(plan(), spec)


def test_renumbering_needs_a_counted_view_with_those_outputs(tmp_path, monkeypatch):
    views = built_views(tmp_path)
    ref = plan()
    RT.install_counted_view_pins(ref, views)
    bound = AN.Top(route_text(ref))
    monkeypatch.setenv(DT.BOUND_RENUMBER_ENV, "mid:1=2,2=1")          # the built mid has rst_o_0..1 only
    with pytest.raises(ValueError, match="type mid has no counted view with reset outputs"):
        DT.install_counted_views(plan(), views, bound)


def far_bound_plan(tmp_path, **reset):
    """the bound top feeds pa from pm2.rst_o_1 (its west output), 864 um beyond pm1: a leg over the 300 um hop"""
    views = built_views(tmp_path)
    p = plan(**reset)
    RT.install_counted_view_pins(p, views, {"pa": ("pm2", 1)})
    return p


def test_report_reach_lists_the_long_leg_instead_of_stopping(tmp_path, monkeypatch, capsys):
    p = far_bound_plan(tmp_path)
    with pytest.raises(ValueError, match="no legal reset source for pa"):          # default: stop
        RR.network(p)
    f = tmp_path / "reach.json"
    kit = tmp_path / "kit"
    kit.mkdir()
    monkeypatch.setattr(DT, "REPORT_REACH", str(f))
    p = far_bound_plan(tmp_path)
    DT.provisional_reach(p, kit, arm=True)
    n = RR.network(p)
    assert n["bindings"]["pa"]["arst_n"] == "rstw_pm2_rst_o_1" and n["bindings"]["pa"]["start_i"] == "stw_pm2_start_o_1"
    rec = DT.provisional_reach(p, kit)
    assert rec["verdict"] == "PROVISIONAL-REACH" and rec["legs_over_limit"] == 1 and json.loads(f.read_text()) == rec
    leg, = rec["legs"]
    assert (leg["consumer"], leg["source"], leg["why"]) == ("pa", "pm2.rst_o_1", "over_hop")
    assert leg["hop_um"] > leg["limit_um"] == 300.0 and leg["over_um"] == round(leg["hop_um"] - 300.0, 1)
    for name in ("PROVISIONAL-REACH", "DO_NOT_COUNT"):
        assert "never counts" in (kit / name).read_text() and "pa (src) <- pm2.rst_o_1" in (kit / name).read_text()
    assert "PROVISIONAL-REACH pa (src) <- pm2.rst_o_1" in capsys.readouterr().out
    assert DT.PROVISIONAL_REACH_EXIT not in (0, 1)


def test_report_reach_on_a_legal_die_marks_nothing(tmp_path, monkeypatch):
    views = built_views(tmp_path)
    kit = tmp_path / "kit"
    kit.mkdir()
    monkeypatch.setattr(DT, "REPORT_REACH", str(tmp_path / "reach.json"))
    p = plan()
    RT.install_counted_view_pins(p, views)
    DT.provisional_reach(p, kit, arm=True)
    assert net(p) == net(plan())
    rec = DT.provisional_reach(p, kit)
    assert rec["verdict"] == "REACH-OK" and rec["legs"] == [] and not list(kit.iterdir())


def test_report_reach_never_covers_a_consumer_without_any_source(tmp_path, monkeypatch):
    views = built_views(tmp_path, drop={"mid": ["rst_o_0", "start_o_0", "rst_o_1", "start_o_1"]})
    p = plan()
    RT.install_counted_view_pins(p, views)
    p._reset_report_reach = True
    with pytest.raises(ValueError, match="no reset output of any partition is offered"):
        RR.network(p)


def test_plan_die_relays_close_a_long_bound_leg_reset_and_start_alike(tmp_path):
    """the plan's registered die relays (reset.die_relays) on the leg of a counted block: every segment within the hop,
    the bound output number kept, reset and START delayed by the same stages, +1 release cycle per relay for the consumer
    and everything behind it (no other part moves)"""
    decl, rows = RT.plan_die_relays(far_bound_plan(tmp_path))
    assert list(decl) == ["pa"] and decl["pa"]["parent"] == "pm2" and rows[0]["max_segment_um"] <= 300.0
    k = len(decl["pa"]["sites_um"])
    assert k >= 2
    p = far_bound_plan(tmp_path, die_relays=decl)
    n = RR.network(p)
    w = RT.wf_plan(p)
    assert not w["unreachable"] and not w["long_hops"] and w["parts"]["pa"]["source"] == "pm2.rst_o_1"
    assert w["parts"]["pa"]["hop_um"] <= w["hop_um"] and w["parts"]["pa"]["die_relays"] == k
    ref = RT.wf_plan(plan())
    assert w["parts"]["pa"]["release"] == w["parts"]["pm2"]["release"] + k + (
        ref["parts"]["pa"]["release"] - ref["parts"]["pm1"]["release"])
    assert {q: r["release"] for q, r in w["parts"].items() if q != "pa"} == \
        {q: r["release"] for q, r in ref["parts"].items() if q != "pa"}
    rst = [r for i, r in n["die_relays"].items() if i.startswith("u_rstw_rl_pa_")]
    stw = [r for i, r in n["die_relays"].items() if i.startswith("u_stw_rl_pa_")]
    assert len(rst) == len(stw) == k and [r["xy_um"] for r in rst] == [r["xy_um"] for r in stw]
    assert n["bindings"]["pa"]["arst_n"] == f"rstw_rl_pa_{k}" and n["bindings"]["pa"]["start_i"] == f"stw_rl_pa_{k}"
    # the route netlist with these relays agrees with itself read as a bound top (the relay walk), output number kept
    rep = DT.reset_bound_agreement(p, n, AN.Top(route_text(p).replace(RR.RELAY_MACRO, "ot_dp_rrelay")))
    assert rep["differ"] == [] and rep["same"] == rep["edges"] == 6
