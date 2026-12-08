"""DIE-INTEG NETLIST 12-01: the die route netlist is the bound netlist: touching pins are one net (checked from the pin
geometry), no die net from a block's feedthrough input to its own output, die wire only where pins do not touch."""
import pytest

import abut_netlist as AN
import die_trial as DT
import schema as S


def _pin(name, direction, x0, y0, layer="M4"):
    return (f"  PIN {name}\n    DIRECTION {direction} ;\n    USE SIGNAL ;\n    PORT\n      LAYER {layer} ;\n"
            f"        RECT {x0:.3f} {y0:.3f} {x0 + 0.1:.3f} {y0 + 0.024:.3f} ;\n    END\n  END {name}\n")


def _lef(macro, pins):
    return f"MACRO {macro}\n  CLASS BLOCK ;\n  ORIGIN 0 0 ;\n  SIZE 10.000 BY 10.000 ;\n{''.join(pins)}END {macro}\n"


def _ft_lef(macro, w=2):
    """one feedthrough slot: y_i on the W face, y_o on the E face."""
    return _lef(macro, [_pin(f"y_i[{k}]", "INPUT", 0.0, 1.0 + k) for k in range(w)]
                + [_pin(f"y_o[{k}]", "OUTPUT", 9.9, 1.0 + k) for k in range(w)]
                + [_pin("arst_n", "INPUT", 5.0, 5.0, "M5")])


class Chain:
    """a | b | c: feedthrough y through three blocks; a|b abutted, b..c across a channel (port bc)."""
    name = "t"

    def __init__(self, gap=5.0):
        self.types = {"A": dict(outline_um=[10.0, 10.0], ft_slots=[dict(name="y", width=2)])}
        self.parts = {n: dict(type="A", origin_um=[x, 0.0]) for n, x in (("a", 0.0), ("b", 10.0), ("c", 20.0 + gap))}
        self.ports = {"ab": dict(src=dict(part="a", bus="y_o"), dst=dict(part="b", bus="y_i"), width=2),
                      "bc": dict(src=dict(part="b", bus="y_o"), dst=dict(part="c", bus="y_i"), width=2)}

    def channel_of(self, pid):
        return dict(name="x") if pid == "bc" else None


BITS = {"A": {"y_i": 2, "y_o": 2}}


@pytest.fixture(autouse=True)
def _no_standin(monkeypatch):
    monkeypatch.setattr(DT, "standin_module_names", lambda P: {t: f"m_{t}" for t in P.types})
    monkeypatch.setattr(S, "port_pins_count", lambda pr: int(pr["width"]))
    monkeypatch.delenv("OT_ROUTE_NETLIST", raising=False)


def _geometry(P, route):
    macros = AN.lef_macros(_ft_lef("m_A"))
    inst = {n: ("m_A", tuple(round(v * 1000) for v in p["origin_um"]), "R0") for n, p in P.parts.items()}
    return inst, macros, AN.Top(route)


def test_abut_form_is_default_and_has_one_net_per_port():
    v, nft = DT.route_netlist(Chain(), BITS)
    assert "wire [1:0] w_ab;" in v and "wire [1:0] w_bc;" in v and "ft_" not in v
    assert "m_A a (.arst_n(rst_n), .y_o(w_ab));" in v
    assert "m_A b (.arst_n(rst_n), .y_i(w_ab), .y_o(w_bc));" in v
    assert nft == 6 and DT.route_netlist.channel == dict(ports=1, bits=2, new_net_bits=2, ft_joined_bits=0)


def test_abut_form_passes_geometry_and_needs_wire_only_across_the_channel():
    P = Chain()
    v, _ = DT.route_netlist(P, BITS)
    inst, macros, top = _geometry(P, v)
    rep = AN.require(AN.check(inst, macros, top))
    assert rep["touching_pairs"] == 2 and rep["pairs_joined"] == 2 and rep["mismatches"] == {}
    assert rep["wire_demand"]["nets_needing_die_wire"] == 3          # the two channel bits + rst_n
    assert not AN.intra_instance_nets(top, inst, macros)


def test_ft_slots_form_stays_selectable_and_fails_the_geometry_check(monkeypatch):
    P = Chain()
    v, _ = DT.route_netlist(P, BITS, form="ft_slots")
    assert ".y_i(ft_a__y), .y_o(ft_a__y)" in v
    monkeypatch.setenv("OT_ROUTE_NETLIST", "ft_slots")
    assert DT.route_netlist(P, BITS)[0] == v
    inst, macros, top = _geometry(P, v)
    assert len(AN.intra_instance_nets(top, inst, macros)) >= 2
    with pytest.raises(AN.AbutMismatch, match="touching_not_one_route_net"):
        AN.require(AN.check(inst, macros, top))


def test_bit_permutation_and_split_against_the_bound_top():
    P = Chain()
    v, _ = DT.route_netlist(P, BITS)
    inst, macros, route = _geometry(P, v)
    text = ("module b (rst_n); input rst_n; wire [1:0] p, q; m_A a (.arst_n(rst_n), .y_o(p)); "
            "m_A b (.arst_n(rst_n), .y_i(p), .y_o(q)); m_A c (.arst_n(rst_n), .y_i(q)); endmodule")
    assert AN.check(inst, macros, route, AN.Top(text))["verdict"] == "PASS"
    spare = AN.Top(text.replace(".y_i(p), ", "").replace(".y_o(p)", ".y_o()"))     # a plan port the bound leaves open
    r = AN.check(inst, macros, route, spare)
    assert r["verdict"] == "PASS" and r["route_nets_unused_in_bound"] == 2
    half = AN.Top(text.replace(".y_i(p), ", ""))                                     # driven, but one end open
    assert AN.check(inst, macros, route, half)["verdict"] == "FAIL"
    swapped = AN.Top(text.replace(".y_i(p)", ".y_i({p[0], p[1]})"))
    r = AN.check(inst, macros, route, swapped)
    assert r["verdict"] == "FAIL" and r["mismatches"]["touching_not_one_bound_net"] == 2


def test_unconnected_side_of_a_touching_pair_is_a_mismatch():
    P = Chain()
    del P.ports["ab"]                                                   # pins still touch, netlist leaves them apart
    P.ports["ax"] = dict(src=dict(part="a", bus="y_o"), dst=dict(part="c", bus="y_i"), width=2)
    del P.ports["bc"]
    v, _ = DT.route_netlist(P, BITS)
    inst, macros, top = _geometry(P, v)
    r = AN.check(inst, macros, top)
    assert r["mismatches"] == {"touching_not_one_route_net": 2}


def test_two_drivers_on_one_bus_refused_and_fanout_is_one_net():
    P = Chain()
    P.ports["x"] = dict(src=dict(part="c", bus="y_o"), dst=dict(part="b", bus="y_i"), width=2)
    with pytest.raises(ValueError, match="two drivers"):
        DT.route_netlist(P, BITS)
    P.ports["x"] = dict(src=dict(part="a", bus="y_o"), dst=dict(part="a", bus="y_i"), width=2)
    v, _ = DT.route_netlist(P, BITS)
    assert v.count(".y_o(w_ab)") == 1 and ".y_i(w_ab)" in v.split(" a (")[1].split(";")[0]


def test_route_pin_missing_from_the_abstract_is_reported():
    P = Chain()
    v, _ = DT.route_netlist(P, BITS)
    inst, macros, _ = _geometry(P, v)
    r = AN.check(inst, macros, AN.Top(v.replace(".arst_n(rst_n), .y_o(w_ab)", ".nopin(rst_n), .y_o(w_ab)")))
    assert r["mismatches"]["route_pin_not_in_abstract"] >= 1


def test_orientation_transform():
    r = ("M4", 9900, 1000, 10000, 1024)
    assert AN.place_rect(r, (10000, 10000), (10000, 0), "MY") == ("M4", 10000, 1000, 10100, 1024)
    assert AN.place_rect(r, (10000, 10000), (0, 0), "R180") == ("M4", 0, 8976, 100, 9000)


def test_netlist_reader_selects_assigns_constants_and_open_pins():
    t = AN.Top("module m (a); input [3:0] a; wire [3:0] w; wire s; assign w = a; "
               "X u (.p({w[3:2], 1'b0}), .q(), .r(s), .z(w[0]));\nendmodule")
    assert [t.bit("u", f"p[{k}]") for k in range(3)] == [("const", 0), t.uf.find(("a", 2)), t.uf.find(("a", 3))]
    assert t.bit("u", "q") is None and t.bit("u", "r") == ("s", 0) and t.bit("u", "z") == t.uf.find(("a", 0))


def test_clock_only_kit_strips_every_instance_connection():
    import die_infra
    v, _ = DT.route_netlist(Chain(), BITS)
    for text in (v, v.replace(".arst_n(rst_n)", ".arst_n(rstw_a_o)")):
        out = die_infra.strip_route(text)
        assert "m_A a ();" in out and "m_A c ();" in out and ".y_o(" not in out
    assert die_infra.strip_route(v, keep_reset=True) == v


def test_start_anchor_is_moved_off_a_block_pin_and_not_compared_with_the_bound_top():
    P = Chain()
    macros = AN.lef_macros(_ft_lef("m_A") + _lef("ot_landing_start_route_80s", [_pin("start_o", "OUTPUT", 0.0, 0.0)]))
    blocks = {"a": ("m_A", (0, 0), "R0")}
    on_pin = {"u_st_h": ("ot_landing_start_route_80s", (0, 1000))}            # its pin sits on a.y_i[0]
    moved = AN.clear_anchor_origins(on_pin, macros, blocks)
    assert moved["u_st_h"] != (0, 1000)
    assert AN.clear_anchor_origins({"u_st_h": ("ot_landing_start_route_80s", moved["u_st_h"])}, macros, blocks) == {}
    inst = {"a": blocks["a"], "u_st_h": ("ot_landing_start_route_80s", moved["u_st_h"], "R0")}
    route = AN.Top("module r (); wire p; m_A a (.arst_n(p)); ot_landing_start_route_80s u_st_h (.start_o(p)); endmodule")
    bound = AN.Top("module b (pst); input pst; m_A a (.arst_n(pst)); endmodule")
    rep = AN.check(inst, macros, route, bound)
    assert rep["verdict"] == "PASS" and rep["route_anchors_not_in_bound"] == 1


def test_reset_parent_difference_is_advisory_only_for_reset_pins(monkeypatch):
    import pytest
    monkeypatch.delenv("OT_LATENCY_STRICT", raising=False)
    rep = dict(verdict="FAIL", mismatches={"route_pair_not_one_bound_net": 1},
               mismatch_examples={"route_pair_not_one_bound_net": [["sl_E1_a.arst_n", "sl_E1_b.rst_o_0[0]", "x", "None"]]})
    assert AN.require(rep) is rep
    monkeypatch.setenv("OT_LATENCY_STRICT", "1")
    with pytest.raises(AN.AbutMismatch):
        AN.require(rep)
    monkeypatch.delenv("OT_LATENCY_STRICT")
    for bad in (dict(rep, mismatch_examples={"route_pair_not_one_bound_net": [["a.d_i[0]", "b.d_o[0]", "x", "None"]]}),
                dict(rep, mismatches={"route_pair_not_one_bound_net": 1, "touching_not_one_route_net": 1})):
        bad.setdefault("mismatch_examples", {}).setdefault("touching_not_one_route_net", [["a.arst_n", "b.rst_o_0", "x", "y"]])
        with pytest.raises(AN.AbutMismatch):
            AN.require(bad)
