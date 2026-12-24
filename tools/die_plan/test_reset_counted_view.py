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


def swapped_block(tmp_path):
    """coll_ftc: -> (views, bound top, bind sites).  The bound top is of a die whose mid block has outputs 0, 1, 2 (pb
    from pm2.rst_o_2, pm1 from pm2.rst_o_1); the counted mid block has the same pins with rst_o_1 and rst_o_2 (and their
    START twins) named the other way round."""
    views = twin_output_views(tmp_path / "views")
    ref = plan()
    bind = RT.install_counted_view_pins(ref, views, {"pb": ("pm2", 2)})["mid"]["rst_o"]
    bound = AN.Top(route_text(ref))
    (tmp_path / "bound.sv").write_text(route_text(ref))
    text = views["mid"].read_text()
    for a, b in (("rst_o_1", "X1"), ("rst_o_2", "rst_o_1"), ("X1", "rst_o_2"),
                 ("start_o_1", "Y1"), ("start_o_2", "start_o_1"), ("Y1", "start_o_2")):
        text = re.sub(rf"\b{a}\b", b, text)
    views["mid"].write_text(text)
    (views["mid"].parent / DT.VIEW_DATABASE_SHA).write_text("d" * 64 + "  6_final.odb\n")
    return views, bound, {k: list(xy) for k, xy in enumerate(bind)}


def renumber_file(tmp_path, views, sites, **over):
    row = dict(type="mid", database_sha256="d" * 64, view_sha256=DT.hashlib.sha256(views["mid"].read_bytes()).hexdigest(),
               mapping={"1": 2, "2": 1}, bound_sites_um={"1": sites[1], "2": sites[2]} if sites else None,
               reason="counted block numbers its outputs otherwise than the bind")
    row.update(over)
    f = tmp_path / "renumber.json"
    f.write_text(json.dumps(dict(schema=DT.BOUND_RENUMBER_SCHEMA, rows=[row])))
    return f


@pytest.fixture
def alias(monkeypatch):
    monkeypatch.setattr(AN, "BOUND_PIN_ALIAS", dict(AN.BOUND_PIN_ALIAS))


def test_checked_renumber_row_follows_the_bound_top_by_site_not_by_number(tmp_path, monkeypatch, capsys, alias):
    views, bound, sites = swapped_block(tmp_path)
    # no row: the bound numbers point at pins out of the hop -> named stop, nothing is moved silently
    p = plan()
    DT.install_counted_views(p, views, bound)
    with pytest.raises(ValueError, match=r"no legal reset source for .*nearest source pm\d\.rst_o_\d is"):
        RR.network(p)
    monkeypatch.setattr(DT, "BOUND_RENUMBER", str(renumber_file(tmp_path, views, sites)))
    p = plan()
    rec = DT.install_counted_views(p, views, bound)["mid"]["bound_renumber"]
    assert rec["mapping"] == {"1": 2, "2": 1} and rec["confirmed_by_site"] == [1, 2] and rec["site_gone"] == []
    assert rec["database_sha256"] == "d" * 64 and rec["view"] == str(views["mid"]) and len(rec["view_sha256"]) == 64
    assert "RESET_BOUND_RENUMBER mid (counted database dddddddddddd): bound top output -> counted block output: " \
        "rst_o_1 -> rst_o_2, rst_o_2 -> rst_o_1" in capsys.readouterr().out
    w = RT.wf_plan(p)
    assert not w["unreachable"] and not w["long_hops"]
    assert w["parts"]["pb"]["source"] == "pm2.rst_o_1" and w["parts"]["pm1"]["source"] == "pm2.rst_o_2"
    rep = DT.reset_bound_agreement(p, RR.network(p), bound)
    assert rep["differ"] == [] and rep["same"] == rep["edges"] == 6 and rep["bound_renumber"]["mid"] == rec
    mod = plan().types["mid"]["module"]
    assert AN.BOUND_PIN_ALIAS[(mod, "rst_o_2")] == "rst_o_1" and AN.BOUND_PIN_ALIAS[(mod, "start_o_1[0]")] == "start_o_2"
    # same release and hops as the die the bound top describes: a renaming, not a rewiring
    ref = plan()
    RT.install_counted_view_pins(ref, twin_output_views(tmp_path / "ref"), {"pb": ("pm2", 2)})
    wr = RT.wf_plan(ref)
    assert {k: (r["release"], r.get("hop_um")) for k, r in w["parts"].items()} == \
        {k: (r["release"], r.get("hop_um")) for k, r in wr["parts"].items()}


def test_renumber_row_is_refused_when_sha_or_pin_positions_do_not_fit(tmp_path, monkeypatch, alias):
    views, bound, sites = swapped_block(tmp_path)

    def refused(match, **over):
        monkeypatch.setattr(DT, "BOUND_RENUMBER", str(renumber_file(tmp_path, views, sites, **over)))
        with pytest.raises(ValueError, match=match):
            DT.install_counted_views(plan(), views, bound)
    refused("row is for view sha256 000000000000, the kit reads", view_sha256="0" * 64)
    refused("row is for counted database sha256 eeeeeeeeeeee, .*database.sha256 says dddddddddddd", database_sha256="e" * 64)
    # the bind site of bound rst_o_0 holds rst_o_0 of the block: a row that moves it is contradicted by the pins
    refused("bind site .* of bound rst_o_0 holds rst_o_0 of the counted block, the row says rst_o_1",
            mapping={"0": 1, "1": 0}, bound_sites_um={"0": sites[0], "1": sites[1]})
    # sites that belong to no pin of the block confirm nothing
    refused("no moved output is confirmed by a pin of the counted block", bound_sites_um={"1": [1.0, 1.0], "2": [2.0, 2.0]})
    refused("counted view has reset outputs 0..2, the row maps", mapping={"1": 3, "3": 1},
            bound_sites_um={"1": sites[1], "3": sites[2]})
    refused("mapping must be a permutation that moves an output", mapping={"1": 2, "2": 2})
    refused("mapping must be a permutation that moves an output", mapping={"1": 1, "2": 2})
    refused("mapping must be a permutation that moves an output", bound_sites_um={"1": sites[1]})
    refused("row 'mid' lacks reason", reason="")
    refused("is not one plan type, once", type="nosuch")
    (views["mid"].parent / DT.VIEW_DATABASE_SHA).unlink()
    refused("database.sha256 says nothing")
    monkeypatch.setattr(DT, "BOUND_RENUMBER", str(renumber_file(tmp_path, views, sites)))
    (views["mid"].parent / DT.VIEW_DATABASE_SHA).write_text("d" * 64)
    del views["mid"]
    with pytest.raises(ValueError, match="the kit takes no counted view of this type"):
        DT.install_counted_views(plan(), views, bound)


def test_a_bind_site_the_counted_block_gave_up_is_the_leftover_of_the_permutation(tmp_path, monkeypatch, alias):
    """coll_ftc: bind rst_o_2 at (8.16, 900) is no pin of the counted block; bind rst_o_1's site holds block rst_o_2"""
    views, bound, sites = swapped_block(tmp_path)
    monkeypatch.setattr(DT, "BOUND_RENUMBER", str(renumber_file(
        tmp_path, views, sites, bound_sites_um={"1": sites[1], "2": [sites[2][0], sites[2][1] - 40.0]})))
    rec = DT.install_counted_views(plan(), views, bound)["mid"]["bound_renumber"]
    assert rec["confirmed_by_site"] == [1] and rec["site_gone"] == [2]


def test_renumber_direction_is_bound_number_to_block_number(tmp_path, monkeypatch, alias):
    """a rotation tells the two directions apart (a swapped pair reads the same both ways): the block calls the bind's
    rst_o_0 rst_o_1, its rst_o_1 rst_o_2, its rst_o_2 rst_o_0"""
    views = twin_output_views(tmp_path / "views")
    ref = plan()
    bind = RT.install_counted_view_pins(ref, views, {"pb": ("pm2", 2)})["mid"]["rst_o"]
    bound = AN.Top(route_text(ref))
    text = views["mid"].read_text()
    for a, b in (("_o_0", "_o_A"), ("_o_1", "_o_B"), ("_o_2", "_o_0"), ("_o_A", "_o_1"), ("_o_B", "_o_2")):
        text = re.sub(rf"\b(rst|start){a}\b", rf"\1{b}", text)
    views["mid"].write_text(text)
    (views["mid"].parent / DT.VIEW_DATABASE_SHA).write_text("d" * 64)
    f = renumber_file(tmp_path, views, None, mapping={"0": 1, "1": 2, "2": 0},
                      bound_sites_um={str(k): list(bind[k]) for k in range(3)})
    monkeypatch.setattr(DT, "BOUND_RENUMBER", str(f))
    p = plan()
    rec = DT.install_counted_views(p, views, bound)["mid"]["bound_renumber"]
    assert rec["confirmed_by_site"] == [0, 1, 2]
    w = RT.wf_plan(p)
    assert not w["unreachable"] and w["parts"]["pb"]["source"] == "pm2.rst_o_0"        # the bind's rst_o_2
    assert w["parts"]["pm1"]["source"] == "pm2.rst_o_2"                                # the bind's rst_o_1
    rep = DT.reset_bound_agreement(p, RR.network(p), bound)
    assert rep["differ"] == [] and rep["same"] == rep["edges"] == 6
    mod = plan().types["mid"]["module"]
    assert AN.BOUND_PIN_ALIAS[(mod, "rst_o_0")] == "rst_o_2" and AN.BOUND_PIN_ALIAS[(mod, "rst_o_1[0]")] == "rst_o_0"
    assert AN.BOUND_PIN_ALIAS[(mod, "start_o_2")] == "start_o_1"
    # the inverse rotation is refused by the block's own pins
    g = renumber_file(tmp_path, views, None, mapping={"1": 0, "2": 1, "0": 2},
                      bound_sites_um={str(k): list(bind[k]) for k in range(3)})
    monkeypatch.setattr(DT, "BOUND_RENUMBER", str(g))
    with pytest.raises(ValueError, match="of bound rst_o_0 holds rst_o_1 of the counted block, the row says rst_o_2"):
        DT.install_counted_views(plan(), views, bound)


def test_route_netlist_command_with_a_rotation_row_passes_the_abutment_check(tmp_path, cli, alias):
    views = twin_output_views(tmp_path / "views")
    ref = plan()
    bind = RT.install_counted_view_pins(ref, views, {"pb": ("pm2", 2)})["mid"]["rst_o"]
    (tmp_path / "bound.sv").write_text(route_text(ref))
    text = views["mid"].read_text()
    for a, b in (("_o_0", "_o_A"), ("_o_1", "_o_B"), ("_o_2", "_o_0"), ("_o_A", "_o_1"), ("_o_B", "_o_2")):
        text = re.sub(rf"\b(rst|start){a}\b", rf"\1{b}", text)
    views["mid"].write_text(text)
    (views["mid"].parent / DT.VIEW_DATABASE_SHA).write_text("d" * 64)
    f = renumber_file(tmp_path, views, None, mapping={"0": 1, "1": 2, "2": 0},
                      bound_sites_um={str(k): list(bind[k]) for k in range(3)})
    pf, vd = tiny_inputs(tmp_path, views)
    rc = DT.main(["route-netlist", pf, "--kit", tiny_kit(tmp_path, views), "--views", vd, "--bound-top",
                  str(tmp_path / "bound.sv"), "--route-netlist", "abut", "--out", str(tmp_path / "o"),
                  "--reset-bound-renumber", str(f)])
    rec = json.loads((tmp_path / "o" / "route_netlist.json").read_text())
    assert rc == 0 and rec["netlist_check"]["verdict"] == "PASS" and rec["reset_bound_top"]["same"] == 6


def test_bound_top_that_leaves_a_counted_input_open_stops_by_name(tmp_path):
    views = built_views(tmp_path)
    p = plan()
    RT.install_counted_view_pins(p, views)
    n = RR.network(p)
    rv = route_text(p)
    cut = re.sub(r"\.arst_n\(rstw_pm2_rst_o_0\),?", "", rv)
    assert cut != rv
    with pytest.raises(ValueError, match=r"bound top leaves 1 reset / START inputs of counted blocks open.*: pb\.arst_n$"):
        DT.reset_bound_agreement(p, n, AN.Top(cut))
    q = plan()                                    # pb's type is a plan abstract: counted and listed, not judged
    RT.install_counted_view_pins(q, {k: v for k, v in views.items() if k != "sink"})
    rep = DT.reset_bound_agreement(q, RR.network(q), AN.Top(cut))
    assert rep["open_in_bound"] == 1 and rep["open_in_bound_pins"] == ["pb.arst_n"] and rep["same"] == 5


def test_differing_edge_stops_when_only_the_source_is_a_counted_block(tmp_path):
    views = built_views(tmp_path)
    only_mid = {"mid": views["mid"]}
    p = plan()
    RT.install_counted_view_pins(p, only_mid)
    n = RR.network(p)
    rv = route_text(p)
    moved = rv.replace(".arst_n(rstw_pm2_rst_o_0)", ".arst_n(rstw_pm1_rst_o_0)")       # pb (plan abstract) <- counted pm2
    assert moved != rv
    with pytest.raises(ValueError, match=r"differs from the bound top on 1 edges of counted blocks.*pb\.arst_n takes pm2\.rst_o_0"):
        DT.reset_bound_agreement(p, n, AN.Top(moved))
    q = plan()                                    # neither end counted (another type's view): the OWNER 12-06 advisory
    RT.install_counted_view_pins(q, {"src": views["src"]})
    moved_pa = rv.replace(".arst_n(rstw_pm1_rst_o_1)", ".arst_n(rstw_pm2_rst_o_0)")    # pa (counted src) is the consumer
    with pytest.raises(ValueError, match="pa.arst_n takes pm1.rst_o_1"):
        DT.reset_bound_agreement(q, RR.network(q), AN.Top(moved_pa))
    rep = DT.reset_bound_agreement(q, RR.network(q), AN.Top(moved))                    # pb <- pm2: sink and mid abstracts
    assert len(rep["differ"]) == 1 and rep["differ"][0][0] == "pb.arst_n"


def test_bound_sources_are_read_through_the_bound_tops_die_relays(tmp_path):
    decl, _rows = RT.plan_die_relays(far_bound_plan(tmp_path))
    p = far_bound_plan(tmp_path, die_relays=decl)
    bound = AN.Top(route_text(p).replace(RR.RELAY_MACRO, "ot_dp_rrelay"))
    src = DT.bound_reset_sources(plan(), bound)
    assert src == {"pa": ("pm2", 1), "pm1": ("pm2", 1), "pb": ("pm2", 0)}
    q = plan(die_relays=decl)                     # the kit reads them from that bound top and solves the same die
    DT.install_counted_views(q, built_views(tmp_path / "v2"), bound)
    assert q._counted_bound_sources["pa"] == ("pm2", 1) and net(q) == net(p)


def test_install_skips_hard_types_and_refuses_what_it_cannot_represent(tmp_path):
    views = built_views(tmp_path)
    p = plan()
    p.types["sink"]["hard"] = True                # a hard type's pins are its own contract, not the view's
    assert sorted(RT.install_counted_view_pins(p, views)) == ["mid", "src"]
    p = plan(boundary_roles=dict(outputs={"mid": {}}, parents={}))
    with pytest.raises(RT.ResetError, match="type mid: a counted view and reset.boundary_roles both fix its reset pins"):
        RT.install_counted_view_pins(p, views)
    p = plan(boundary_roles=dict(outputs={}, parents={"pm1": dict(type="mid")}))
    with pytest.raises(RT.ResetError, match="type mid: a counted view and reset.boundary_roles both fix"):
        RT.install_counted_view_pins(p, views)
    text = views["sink"].read_text()
    pin = re.search(r"  PIN arst_n\n.*?  END arst_n\n", text, re.S).group(0)
    views["sink"].write_text(text.replace(pin, pin + pin))
    with pytest.raises(RT.ResetError, match="reset pin arst_n is declared twice"):
        RT.install_counted_view_pins(plan(), views)
    views["sink"].write_text(text.replace(pin, re.sub(r"        RECT .*\n", "", pin)))
    with pytest.raises(RT.ResetError, match="reset pin arst_n has no RECT shape"):
        RT.install_counted_view_pins(plan(), views)


def test_bound_source_with_an_output_number_the_view_lacks_is_not_pinned(tmp_path):
    views = built_views(tmp_path)                 # mid is counted and has rst_o_0..1
    p = plan()
    RT.install_counted_view_pins(p, views, {"pb": ("pm2", 2), "pa": ("pm1", -1), "pm1": ("pm2", 1), "ghost": ("pm2", 0),
                                            "pm2": ("ghost", 0)})
    assert p._counted_bound_sources == {"pm1": ("pm2", 1)}
    assert net(p) == net(plan())                  # and the solve runs: no pin outside the view is addressed


def test_a_view_pin_one_micron_off_a_plan_site_is_not_that_site(tmp_path):
    """VIEW_PIN_TOL_UM: the real pin is taken where the block has it, never where the plan would have put it"""
    assert RT.VIEW_PIN_TOL_UM <= 0.05
    views = built_views(tmp_path)
    text = views["mid"].read_text()
    pin = re.search(r"  PIN rst_o_0\n.*?  END rst_o_0\n", text, re.S).group(0)
    moved = pin.replace("323.6160", "324.6160").replace("324.3840", "325.3840")
    assert moved != pin
    views["mid"].write_text(text.replace(pin, moved))
    p = plan()
    RT.install_counted_view_pins(p, views)
    w, ref = RT.wf_plan(p), RT.wf_plan(plan())
    assert ref["types"]["mid"]["outs"][0] == ["rst_o_0", 854.88, 324.0]
    assert w["types"]["mid"]["outs"][0] == ["rst_o_0", 854.88, 325.0]
    assert not w["unreachable"] and w["parts"]["pb"]["source"] == "pm2.rst_o_0"
    assert w["parts"]["pb"]["hop_um"] == pytest.approx(ref["parts"]["pb"]["hop_um"] - 1.0, abs=0.11)
    n = RR.network(p)
    assert n["bindings"]["pb"]["arst_n"] == "rstw_pm2_rst_o_0"


# ------------------------------------------------------------------ the real commands (what a die kit run relies on)
def tiny_inputs(tmp_path, views, **reset):
    """plan file + views directory for `die_trial kit` / `route-netlist` on the tiny plan"""
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    raw.setdefault("reset", {}).update(release="wavefront", start="broadcast", **reset)
    (tmp_path / "plan.json").write_text(json.dumps(raw))
    return str(tmp_path / "plan.json"), str(next(iter(views.values())).parent.parent)


def tiny_kit(tmp_path, views):
    """a kit directory as route-netlist needs it: route.v, abstracts, placements"""
    kit = tmp_path / "kit0"
    (kit / "grt").mkdir(parents=True)
    (kit / "abstracts").mkdir()
    p = plan()
    (kit / "grt" / "route.v").write_text(route_text(p))
    for f in views.values():
        (kit / "abstracts" / f.name).write_text(f.read_text())
    (kit / "grt" / "grt.tcl").write_text(
        "".join(f"read_lef /work/abstracts/{f.name}\n" for f in views.values())
        + "".join(f"ot_place {DT.sv(n)} {q['origin_um'][0]} {q['origin_um'][1]} {q.get('orient', 'R0')}\n"
                  for n, q in p.parts.items()))
    return str(kit)


@pytest.fixture
def cli(monkeypatch):
    for g in ("REPORT_REACH", "BOUND_RENUMBER"):
        monkeypatch.setattr(DT, g, None)


def test_route_netlist_command_with_a_renumber_row_passes_the_abutment_check(tmp_path, cli, alias):
    views, _bound, sites = swapped_block(tmp_path)
    pf, vd = tiny_inputs(tmp_path, views)
    args = ["route-netlist", pf, "--kit", tiny_kit(tmp_path, views), "--views", vd, "--bound-top",
            str(tmp_path / "bound.sv"), "--route-netlist", "abut"]
    with pytest.raises(ValueError, match="no legal reset source for"):                  # default: no row, named stop
        DT.main(args + ["--out", str(tmp_path / "o1")])
    rc = DT.main(args + ["--out", str(tmp_path / "o2"), "--reset-bound-renumber", str(renumber_file(tmp_path, views, sites))])
    rec = json.loads((tmp_path / "o2" / "route_netlist.json").read_text())
    assert rc == 0 and "provisional_reach" not in rec
    assert rec["netlist_check"]["verdict"] == "PASS" and rec["netlist_check"]["mismatches"] == {}
    assert rec["reset_bound_top"]["same"] == rec["reset_bound_top"]["edges"] == 6
    assert rec["reset_counted_views"]["mid"]["bound_renumber"]["database_sha256"] == "d" * 64
    assert rec["reset_counted_views"]["mid"]["view"].endswith("tiny_mid_part.lef")
    rv = (tmp_path / "o2" / "grt" / "route.v").read_text()
    assert ".arst_n(rstw_pm2_rst_o_1)" in re.sub(r"\s", "", rv.split(" pb ")[1].split(";")[0])


def test_route_netlist_command_abutment_check_is_red_without_the_alias(tmp_path, cli, alias, monkeypatch):
    """the bound top keeps ITS numbers: read without the renaming, the renumbered nets are two different bound nets"""
    views, _bound, sites = swapped_block(tmp_path)
    pf, vd = tiny_inputs(tmp_path, views)

    class Deaf(dict):
        def __setitem__(self, k, v):
            pass
    monkeypatch.setattr(AN, "BOUND_PIN_ALIAS", Deaf(AN.BOUND_PIN_ALIAS))
    with pytest.raises(AN.AbutMismatch, match="route_pair_not_one_bound_net"):
        DT.main(["route-netlist", pf, "--kit", tiny_kit(tmp_path, views), "--views", vd, "--bound-top",
                 str(tmp_path / "bound.sv"), "--route-netlist", "abut", "--out", str(tmp_path / "o"),
                 "--reset-bound-renumber", str(renumber_file(tmp_path, views, sites))])


def far_inputs(tmp_path):
    """views as built + a bound top that feeds pa from pm2.rst_o_1, a leg over the hop"""
    views = built_views(tmp_path / "views")
    ref = plan()
    RT.install_counted_view_pins(ref, views, {"pa": ("pm2", 1)})
    ref._reset_report_reach = True
    (tmp_path / "bound.sv").write_text(route_text(ref))
    return views, *tiny_inputs(tmp_path, views)


def test_route_netlist_command_report_reach_exit_code_and_receipt(tmp_path, cli, capsys):
    views, pf, vd = far_inputs(tmp_path)
    args = ["route-netlist", pf, "--kit", tiny_kit(tmp_path, views), "--views", vd, "--bound-top",
            str(tmp_path / "bound.sv"), "--route-netlist", "abut"]
    with pytest.raises(ValueError, match="no legal reset source for pa"):               # default: stop
        DT.main(args + ["--out", str(tmp_path / "o1")])
    assert not (tmp_path / "o1" / "route_netlist.json").exists()
    out = tmp_path / "o2"
    rc = DT.main(args + ["--out", str(out), "--report-reach", str(tmp_path / "reach.json")])
    assert rc == DT.PROVISIONAL_REACH_EXIT == 4
    rec = json.loads((out / "route_netlist.json").read_text())
    assert rec["provisional_reach"]["verdict"] == "PROVISIONAL-REACH"
    assert [r["consumer"] for r in rec["provisional_reach"]["legs"]] == ["pa"]
    assert json.loads((tmp_path / "reach.json").read_text()) == rec["provisional_reach"]
    assert (out / "PROVISIONAL-REACH").is_file() and (out / "DO_NOT_COUNT").is_file()
    assert rec["netlist_check"]["verdict"] == "PASS" and rec["reset_bound_top"]["same"] == 6
    assert "private kit, DO NOT COUNT" in capsys.readouterr().out


def test_route_netlist_command_report_reach_on_a_legal_die_is_exit_0(tmp_path, cli):
    views = built_views(tmp_path / "views")
    ref = plan()
    RT.install_counted_view_pins(ref, views)
    (tmp_path / "bound.sv").write_text(route_text(ref))
    pf, vd = tiny_inputs(tmp_path, views)
    out = tmp_path / "o"
    rc = DT.main(["route-netlist", pf, "--kit", tiny_kit(tmp_path, views), "--views", vd, "--bound-top",
                  str(tmp_path / "bound.sv"), "--route-netlist", "abut", "--out", str(out),
                  "--report-reach", str(tmp_path / "reach.json")])
    rec = json.loads((out / "route_netlist.json").read_text())
    assert rc == 0 and rec["provisional_reach"]["verdict"] == "REACH-OK"
    assert not (out / "PROVISIONAL-REACH").exists() and not (out / "DO_NOT_COUNT").exists()
    assert sorted(rec["reset_counted_views"]) == ["mid", "sink", "src"]


def moved_inputs(tmp_path):
    """the defect as a kit sees it: blocks built from the tiny plan, bound top of that die, plan moved afterwards"""
    views = built_views(tmp_path / "views")
    ref = plan()
    RT.install_counted_view_pins(ref, views)
    (tmp_path / "bound.sv").write_text(route_text(ref))
    return views, *tiny_inputs(tmp_path, views, in_sites=moved_plan().reset["in_sites"])


def test_route_netlist_command_takes_the_views_the_kit_recorded(tmp_path, cli):
    """no --views: the closed views of kit.json are installed; the same kit without them is the defect"""
    views, pf, _vd = moved_inputs(tmp_path)
    kit = tiny_kit(tmp_path, views)
    args = ["route-netlist", pf, "--kit", kit, "--bound-top", str(tmp_path / "bound.sv"), "--route-netlist", "abut"]
    with pytest.raises(AN.AbutMismatch, match="route_pin_not_in_abstract"):
        DT.main(args + ["--out", str(tmp_path / "o1")])
    (Path(kit) / "kit.json").write_text(json.dumps(dict(abstracts={
        tn: dict(source="closed view", path=str(f)) for tn, f in views.items()})))
    rc = DT.main(args + ["--out", str(tmp_path / "o2")])
    rec = json.loads((tmp_path / "o2" / "route_netlist.json").read_text())
    assert rc == 0 and sorted(rec["reset_counted_views"]) == ["mid", "sink", "src"]
    assert rec["netlist_check"]["verdict"] == "PASS" and rec["reset_bound_top"]["same"] == 6


# The tiny plan has no clock.view_taps (#711: a kit with closed views stops without them); these tests are about the reset
# wavefront, so the three closed types carry the NAMED trial waiver (recorded in kit.json meta), nothing else is relaxed.
KIT = ["--do-not-count", "--reset-infra", "--tree-site-legal", "--route-netlist", "abut",
       "--allow-no-view-taps", "src", "--allow-no-view-taps", "mid", "--allow-no-view-taps", "sink"]


def test_kit_command_installs_counted_views_and_records_them(tmp_path, cli):
    views, pf, vd = moved_inputs(tmp_path)
    args = ["kit", pf, "--bound-top", str(tmp_path / "bound.sv")] + KIT
    with pytest.raises(AN.AbutMismatch, match="abutment netlist mismatch"):
        DT.main(args + ["--out", str(tmp_path / "k1")])
    rc = DT.main(args + ["--out", str(tmp_path / "k2"), "--views", vd])
    meta = json.loads((tmp_path / "k2" / "kit.json").read_text())
    assert not rc and "provisional_reach" not in meta
    assert sorted(meta["reset_infra"]["counted_views"]) == ["mid", "sink", "src"]
    assert meta["reset_infra"]["counted_views"]["mid"]["view"] == str(views["mid"])
    assert meta["reset_infra"]["bound_top"]["same"] == meta["reset_infra"]["bound_top"]["edges"] == 6
    assert not (tmp_path / "k2" / "DO_NOT_COUNT").exists()


def test_kit_command_report_reach_exit_code_and_receipt(tmp_path, cli):
    _views, pf, vd = far_inputs(tmp_path)
    args = ["kit", pf, "--views", vd, "--bound-top", str(tmp_path / "bound.sv")] + KIT
    with pytest.raises(ValueError, match="no legal reset source for pa"):               # default: stop
        DT.main(args + ["--out", str(tmp_path / "k1")])
    assert not (tmp_path / "k1" / "kit.json").exists()
    rc = DT.main(args + ["--out", str(tmp_path / "k2"), "--report-reach", str(tmp_path / "reach.json")])
    meta = json.loads((tmp_path / "k2" / "kit.json").read_text())
    assert rc == 4 and meta["provisional_reach"]["verdict"] == "PROVISIONAL-REACH"
    assert [r["consumer"] for r in meta["provisional_reach"]["legs"]] == ["pa"]
    assert json.loads((tmp_path / "reach.json").read_text()) == meta["provisional_reach"]
    assert "pa (src) <- pm2.rst_o_1" in (tmp_path / "k2" / "DO_NOT_COUNT").read_text()
    assert (tmp_path / "k2" / "PROVISIONAL-REACH").is_file()


def test_kit_command_with_a_renumber_row(tmp_path, cli, alias):
    views, _bound, sites = swapped_block(tmp_path)
    pf, vd = tiny_inputs(tmp_path, views)
    args = ["kit", pf, "--views", vd, "--bound-top", str(tmp_path / "bound.sv")] + KIT
    with pytest.raises(ValueError, match="no legal reset source for"):
        DT.main(args + ["--out", str(tmp_path / "k1")])
    rc = DT.main(args + ["--out", str(tmp_path / "k2"), "--reset-bound-renumber", str(renumber_file(tmp_path, views, sites))])
    meta = json.loads((tmp_path / "k2" / "kit.json").read_text())
    assert not rc and meta["reset_infra"]["counted_views"]["mid"]["bound_renumber"]["mapping"] == {"1": 2, "2": 1}
    assert meta["reset_infra"]["bound_top"]["differ"] == []
    assert meta["reset_infra"]["bound_top"]["bound_renumber"]["mid"]["database_sha256"] == "d" * 64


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
    assert len(rst) == len(stw) == k
    assert [r["xy_um"] for r in stw] == [[x + RR.RELAY_W_UM, y] for x, y in (r["xy_um"] for r in rst)]
    assert n["bindings"]["pa"]["arst_n"] == f"rstw_rl_pa_{k}" and n["bindings"]["pa"]["start_i"] == f"stw_rl_pa_{k}"
    # the route netlist with these relays agrees with itself read as a bound top (the relay walk), output number kept
    rep = DT.reset_bound_agreement(p, n, AN.Top(route_text(p).replace(RR.RELAY_MACRO, "ot_dp_rrelay")))
    assert rep["differ"] == [] and rep["same"] == rep["edges"] == 6


def test_the_qwen_compute_row_file_reads():
    """physical/die_plan/qwen_compute/reset_bound_renumber_r002t.json: the coll_ftc row a QC kit is started with"""
    f = HERE.parents[1] / "physical/die_plan/qwen_compute/reset_bound_renumber_r002t.json"
    p = plan()
    p.types["coll_ftc"] = dict(p.types["mid"])
    row = DT.bound_renumber(p, f)["coll_ftc"]
    assert row["mapping"] == {1: 2, 2: 1} and row["bound_sites_um"] == {1: [8.16, 180.0], 2: [8.16, 900.0]}
    assert row["database_sha256"].startswith("0ef759332d7a") and len(row["view_sha256"]) == 64


# ------------------------------------------------ START relay of a die relay stage: its own site (HEAD-START-SOLVE 12-22)
def relay_boxes(n):
    out = {}
    for inst, r in n["die_relays"].items():
        x, y = RR.relay_origin(r)
        out[inst] = (x, y, x + RR.RELAY_W_UM, y + RR.RELAY_H_UM)
    return out


def overlaps(a, b):
    return a[0] < b[2] - 1e-6 and b[0] < a[2] - 1e-6 and a[1] < b[3] - 1e-6 and b[1] < a[3] - 1e-6


def test_reset_and_start_relay_of_a_stage_are_both_there_apart_and_within_reach(tmp_path):
    decl, _rows = RT.plan_die_relays(far_bound_plan(tmp_path))
    k = len(decl["pa"]["sites_um"])
    p = far_bound_plan(tmp_path, die_relays=decl)
    n = RR.network(p)
    boxes = relay_boxes(n)
    assert sorted(boxes) == sorted(f"u_{kind}_rl_pa_{i}" for kind in ("rstw", "stw") for i in range(1, k + 1))
    names = sorted(boxes)
    assert not any(overlaps(boxes[a], boxes[b]) for i, a in enumerate(names) for b in names[i + 1:])
    # the reset relays stay where the plan put them; every START segment is within the hop
    assert [n["die_relays"][f"u_rstw_rl_pa_{i}"]["xy_um"] for i in range(1, k + 1)] == decl["pa"]["sites_um"]
    hop = RT.wf_plan(p)["hop_um"]
    src = next((x, y) for nm, x, y in RT.start_out_pins(p, "mid") if nm == "start_o_1")
    path = [p.to_die("pm2", src)] + [n["die_relays"][f"u_stw_rl_pa_{i}"]["xy_um"] for i in range(1, k + 1)] \
        + [p.to_die("pa", RT.start_in_pin(p, "src"))]
    seg = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(path, path[1:])]
    assert len(seg) == k + 1 and max(seg) <= hop
    # the chain is wired stage by stage
    assert n["die_relays"]["u_stw_rl_pa_1"]["bindings"] == dict(d="stw_pm2_start_o_1", q="stw_rl_pa_1")
    assert n["die_relays"]["u_stw_rl_pa_2"]["bindings"]["d"] == "stw_rl_pa_1" and k >= 2


def test_plan_start_sites_are_taken_and_checked(tmp_path):
    decl, _rows = RT.plan_die_relays(far_bound_plan(tmp_path))
    sites = decl["pa"]["sites_um"]
    own = [[x, y + 5.4] for x, y in sites]
    n = RR.network(far_bound_plan(tmp_path, die_relays={"pa": dict(decl["pa"], start_sites_um=own)}))
    assert [n["die_relays"][f"u_stw_rl_pa_{i}"]["xy_um"] for i in range(1, len(sites) + 1)] == own
    with pytest.raises(ValueError, match=r"die relay anchors overlap: u_stw_rl_pa_1 at .* and u_rstw_rl_pa_1 at"):
        RR.network(far_bound_plan(tmp_path, die_relays={"pa": dict(decl["pa"], start_sites_um=[list(s) for s in sites])}))
    half = [[sites[0][0] + RR.RELAY_W_UM / 2, sites[0][1]]] + own[1:]              # half an anchor aside: still a short
    with pytest.raises(ValueError, match="die relay anchors overlap"):
        RR.network(far_bound_plan(tmp_path, die_relays={"pa": dict(decl["pa"], start_sites_um=half)}))
    with pytest.raises(ValueError, match=r"1 start_sites_um for \d stages"):
        RR.network(far_bound_plan(tmp_path, die_relays={"pa": dict(decl["pa"], start_sites_um=own[:1])}))
    far = [[own[0][0], own[0][1] + 400.0]] + own[1:]
    with pytest.raises(ValueError, match=r"START die relays of pa: segment \d of \d is \d+\.\d um, hop limit 300"):
        RR.network(far_bound_plan(tmp_path, die_relays={"pa": dict(decl["pa"], start_sites_um=far)}))


def test_kit_places_the_two_relays_of_a_stage_on_two_spots(tmp_path, cli):
    views = built_views(tmp_path / "views")
    decl, _rows = RT.plan_die_relays(far_bound_plan(tmp_path / "x"))
    ref = far_bound_plan(tmp_path / "y", die_relays=decl)
    (tmp_path / "bound.sv").write_text(route_text(ref).replace(RR.RELAY_MACRO, "ot_dp_rrelay"))
    pf, vd = tiny_inputs(tmp_path, views, die_relays=decl)
    rc = DT.main(["kit", pf, "--out", str(tmp_path / "kit"), "--views", vd, "--bound-top", str(tmp_path / "bound.sv")] + KIT)
    assert not rc
    place = dict(re.findall(r"(?m)^ot_place\s+(u_(?:rstw|stw)_rl_pa_\d)\s+(\S+\s+\S+)", (tmp_path / "kit/grt/grt.tcl").read_text()))
    assert len(place) == 2 * len(decl["pa"]["sites_um"]) == len(set(place.values()))
    meta = json.loads((tmp_path / "kit" / "kit.json").read_text())
    assert meta["reset_infra"]["bound_top"]["same"] == meta["reset_infra"]["bound_top"]["edges"] == 6
