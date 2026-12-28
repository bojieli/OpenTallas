"""Crossing receipts include receiver padding. Local XR delays are separate."""
import hashlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from layer_prog import emitted_leaf_routes as routes  # noqa: E402


def fixture(tmp_path, monkeypatch, pad):
    # A complete XR port set, five command lanes and their five responses.
    # Both crossing receipts include two boundary registers and one source stage.
    wrapper = tmp_path / "bound.sv"
    latency = tmp_path / "bind_latency.json"
    row = dict(wrapper_file=wrapper, sid=0, part="s_5N_C", xr_instance="u_xr", xr_master="xr")
    die = SimpleNamespace(rows={"u_s_5N": row}, deskew={"u_s_5N": [4, 3, 2, 1, 0]},
                          die_sha="top", source_record={"source_view_sha256": "view"})
    monkeypatch.setattr(routes, "EmittedNormSource", lambda _: die)
    buses = []
    lines = ["wire [4:0] cv;", "wire [159:0] cd;", "wire [4:0] pv;", "wire [159:0] pd;",
             "xr #(.N(5)) u_xr (.c_v(cv), .c_d(cd), .p_v(pv), .p_d(pd)\n);"]
    for k in range(5):
        lo, hi = k * 32, k * 32 + 31
        leaf = f"s_5N_L{k}"
        producer = f"u_s_5N.lf{k}.u_vn.u_b"
        src = [["leaf", producer, "p_d", j] for j in range(32)] + [["leaf", producer, "p_v", 0]]
        up = dict(lane=f"up_{leaf}", src=leaf, dst="s_5N_C", bus_in=f"up{k}",
                  width=33, source_bits=src, bound_stages=3 + pad)
        dn = dict(lane=f"dn_{leaf}", src="s_5N_C", dst=leaf, bus_out=f"dn{k}",
                  width=161, source_bits=[None] * 161, bound_stages=3)
        buses.extend((up, dn))
        lines += [
            f"output wire [161:0] dn{k}, // 161 data + epoch [161]: lane dn_{leaf}, 3 cycles:",
            f"input wire [33:0] up{k}, // 33 data + epoch [33]: lane up_{leaf}, {3 + pad} cycles:",
            f"wire [160:0] cmd{k};",
            f"ot_dp_dly #(.W(161), .D(2)) u_cmd{k} (.d({{cv[{k}], cd}}), .q(cmd{k}));",
            f"ot_dp_st #(.W(161)) u_bout_dn{k} (.d(cmd{k}), .q(dn{k}[160:0]));",
            f"wire [32:0] in{k};",
            f"wire eq{k};",
            f"ot_dp_st #(.W(33)) u_bin_up{k} (.d(up{k}[32:0]), .q(in{k}), .ea(up{k}[33]), .eq(eq{k}));",
        ]
        if pad:
            lines += [
                f"wire [32:0] padded{k};",
                f"wire epoch{k};",
                f"ot_dp_dly #(.W(34), .D({pad})) u_lpad_up{k} "
                f"(.d({{eq{k}, in{k}}}), .q({{epoch{k}, padded{k}}}));",
            ]
        word = f"padded{k}" if pad else f"in{k}"
        lines.append(f"ot_dp_dly #(.W(33), .D(1)) u_local{k} "
                     f"(.d({word}), .q({{pv[{k}], pd[{hi}:{lo}]}}));")
    wrapper.write_text("\n".join(lines))
    latency.write_text(json.dumps(dict(schema="opentallas.die_plan.bind.v1", buses=buses)))
    return wrapper, latency


@pytest.mark.parametrize("pad", [0, 1, 3, 6])
def test_collect_only_adds_local_edges(tmp_path, monkeypatch, pad):
    wrapper, latency = fixture(tmp_path, monkeypatch, pad)
    w = routes.Wiring(wrapper.read_text())
    # Compare the raw physical trace and the local age on the very same bits.
    for bit in [("pv", 0), ("pd", 31)]:
        index = 32 if bit[0] == "pv" else 31
        assert w.trace(bit, set(w.inputs)) == ("in0", index, 1 + pad)
        assert w.trace(bit, set(w.inputs), count_lane_padding=False) == ("in0", index, 1)
    report = routes.collect(None, latency)
    assert len(report["leaves"]) == 5
    for k, leaf in enumerate(report["leaves"]):
        assert leaf["local_command_edges"] == 2
        assert leaf["local_partial_edges"] == 1
        assert leaf["xr_command_to_leaf_boundary_edges"] == 5
        assert leaf["vn_b_partial_to_xr_input_edges"] == 4 + pad
        assert leaf["crossing_plus_pdsk_edges"] == 9 + pad + 4 - k
        assert leaf["partial_bus_bits"] == dict(valid=32, data=list(range(32)))


@pytest.mark.parametrize("old,new,reason", [
    ("u_lpad_up0", "u_lpad_wrong", "priced lane pad"),
    (".d(padded0)", ".d(in0)", "priced lane pad"),
    (".d(padded0)", ".d({in0[32], padded0[31:0]})", "priced lane pad"),
    (".D(3)) u_lpad_up0", ".D(5)) u_lpad_up0", "width or depth"),
    (".d(cmd0)", ".d(untraced_station)", "wire width absent"),
])
def test_rejects_unproved_paths(tmp_path, monkeypatch, old, new, reason):
    wrapper, latency = fixture(tmp_path, monkeypatch, 3)
    text = wrapper.read_text()
    assert text.count(old) == 1
    wrapper.write_text(text.replace(old, new))
    with pytest.raises(ValueError, match=reason):
        routes.collect(None, latency)


def test_pad_width_must_match_the_crossing(tmp_path, monkeypatch):
    # the crossing is 33 data + epoch = 34 bits wide, so its pad is 35 wide with the epoch; a data-only 33-bit pad on the
    # same lane is a different bus and must not be priced as the crossing's pad
    wrapper, latency = fixture(tmp_path, monkeypatch, 3)
    old = ("ot_dp_dly #(.W(34), .D(3)) u_lpad_up0 (.d({eq0, in0}), .q({epoch0, padded0}));")
    text = wrapper.read_text()
    assert text.count(old) == 1
    wrapper.write_text(text.replace(old, "ot_dp_dly #(.W(33), .D(3)) u_lpad_up0 (.d(in0), .q(padded0));"))
    with pytest.raises(ValueError, match="pad width or depth"):
        routes.collect(None, latency)


def test_duplicate_receiver_pad_is_refused(tmp_path, monkeypatch):
    wrapper, latency = fixture(tmp_path, monkeypatch, 3)
    wrapper.write_text(wrapper.read_text() + """
    wire [32:0] padded0b;
    wire epoch0b;
    ot_dp_dly #(.W(34), .D(3)) u_lpad_up0 (.d({eq0, in0}), .q({epoch0b, padded0b}));
""")
    with pytest.raises(ValueError, match="duplicate receiver lane pad"):
        routes.collect(None, latency)


def stations(tmp_path, monkeypatch, count=2, own=2, far=1, cycles=6, old=None, new=None, sha=None, lane=None):
    """lane dn_s_5N_L0 with `count` emitted u_ist stations; the plan has `own` in the slice and `far` in the leaf"""
    wrapper, latency = fixture(tmp_path, monkeypatch, 1)
    text = wrapper.read_text().replace("lane dn_s_5N_L0, 3 cycles", f"lane dn_s_5N_L0, {cycles} cycles")
    text = text.replace(".d(cmd0)", f".d(st{count - 1})")
    for j in range(count):
        text += f"\nwire [160:0] st{j};\not_dp_st #(.W(161)) u_ist_dn0_{j} (.d({f'st{j - 1}' if j else 'cmd0'}), .q(st{j}));"
    if old:
        assert text.count(old) == 1
        text = text.replace(old, new)
    wrapper.write_text(text)
    d = json.loads(latency.read_text())
    bus = next(b for b in d["buses"] if b["lane"] == "dn_s_5N_L0")
    bus.update(bound_stages=cycles, bus_in="leaf_i")
    latency.write_text(json.dumps(d))

    def row(bus, n):
        return [dict(conn="bus:" + bus, regs_um=[[0, 0]] * n)]
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps(dict(
        partitions=[dict(name="s_5N_C", type="C"), dict(name="s_5N_L0", type="L")],
        partition_types=dict(C=dict(internal_stations=row("dn0", own)), L=dict(internal_stations=row("leaf_i", far))),
        latency=dict(lanes=dict(dn_s_5N_L0=dict(dict(boundary=2, clock_landing=1, fixed=own + far, stations=0, pad=0, cycles=cycles),
                                                **(lane or {})))))))
    (tmp_path / "provenance_bind.json").write_text(json.dumps(dict(provenance=dict(
        plan_sha256=sha or hashlib.sha256(plan.read_bytes()).hexdigest()))))
    return latency, plan


def test_priced_stations_add_no_edge_of_their_own(tmp_path, monkeypatch):
    latency, plan = stations(tmp_path, monkeypatch)
    leaf = routes.collect(None, latency, plan)["leaves"][0]
    assert (leaf["xr_command_to_leaf_boundary_edges"], leaf["local_command_edges"]) == (6 + 2, 2)


def test_stations_without_a_price_stop(tmp_path, monkeypatch):
    latency, plan = stations(tmp_path, monkeypatch)
    with pytest.raises(ValueError, match="without a price"):
        routes.collect(None, latency)


@pytest.mark.parametrize("change,reason", [
    (dict(count=3), "without a price"),                                      # one more in the wrapper than in the plan
    (dict(own=3, far=0), "without a price"),                                 # the same sum, other places
    (dict(own=3, cycles=6), "do not add up"),
    (dict(cycles=7), "do not add up"),
    (dict(lane=dict(fixed=2, stations=1)), "do not add up"),                 # the sum fits, the rows do not
    (dict(lane=dict(stations=1, cycles=7)), "do not add up"),                # the plan fits itself, the bind has 6
    (dict(sha="0"), "not the plan of this bind"),
    (dict(old=".d(st1)", new=".d({st1[160:1], st0[0]})"), "every station"),
])
def test_station_controls(tmp_path, monkeypatch, change, reason):
    latency, plan = stations(tmp_path, monkeypatch, **change)
    with pytest.raises(ValueError, match=reason):
        routes.collect(None, latency, plan)


def test_other_users_of_the_wiring_do_not_pass_a_station(tmp_path, monkeypatch):
    stations(tmp_path, monkeypatch)
    w = routes.Wiring((tmp_path / "bound.sv").read_text())
    with pytest.raises(ValueError, match="lacks a direct driver"):
        w.trace(("st1", 0), {"cv", "cd"})


def test_crossings_without_a_lane_are_not_duplicates(tmp_path, monkeypatch):
    wrapper, latency = fixture(tmp_path, monkeypatch, 1)
    d = json.loads(latency.read_text())
    d["buses"] += [dict(lane=None), dict(lane=None)]
    latency.write_text(json.dumps(d))
    assert len(routes.collect(None, latency)["leaves"]) == 5
    d["buses"].append(d["buses"][0])
    latency.write_text(json.dumps(d))
    with pytest.raises(ValueError, match="duplicate actual lane"):
        routes.collect(None, latency)


def test_cascaded_landing_is_read(tmp_path, monkeypatch):
    wrapper, latency = fixture(tmp_path, monkeypatch, 1)
    text = wrapper.read_text().replace(".d(up0[32:0]), .q(in0), .ea(up0[33])", ".d(land0[32:0]), .q(in0), .ea(land0[33])") + """
    wire [33:0] land0;
    ot_dp_clk_landing_cas #(.W(34), .DEPTH(4)) u_cland_up0 (
        .fclk(f), .t_rst_n(r), .clk(clk), .d(up0), .q(land0),
        .ready(rd));
    """
    wrapper.write_text(text)
    assert routes.collect(None, latency)["leaves"][0]["local_partial_edges"] == 1
    wrapper.write_text(text.replace(".q(land0),", ".q({land0[32:0], land0[33]}),"))
    with pytest.raises(ValueError):
        routes.collect(None, latency)


def test_unpriced_postkit_station_is_not_treated_as_local_wiring(tmp_path, monkeypatch):
    wrapper, latency = fixture(tmp_path, monkeypatch, 1)
    wrapper.write_text(wrapper.read_text().replace(".d(cmd0)", ".d(station_q)") + """
    wire [160:0] station_q;
    ot_dp_st #(.W(161)) u_ist_dn0_0 (.d(cmd0), .q(station_q));
    """)
    with pytest.raises(ValueError, match="without a price"):
        routes.collect(None, latency)


def test_two_plan_rows_for_one_bus_stop(tmp_path, monkeypatch):
    latency, plan = stations(tmp_path, monkeypatch)
    doc = json.loads(plan.read_text())
    doc["partition_types"]["C"]["internal_stations"] *= 2
    plan.write_text(json.dumps(doc))
    (tmp_path / "provenance_bind.json").write_text(json.dumps(dict(provenance=dict(
        plan_sha256=hashlib.sha256(plan.read_bytes()).hexdigest()))))
    with pytest.raises(ValueError, match="more than one row"):
        routes.collect(None, latency, plan)


def test_a_bit_through_another_lanes_station_stops(tmp_path, monkeypatch):
    # as many stations on the way as the lane has, but one of them belongs to dn1
    latency, plan = stations(tmp_path, monkeypatch, old=".d(st1)", new=".d({st1[160:1], alt[0]})")
    wrapper = tmp_path / "bound.sv"
    wrapper.write_text(wrapper.read_text() + "\nwire [160:0] alt;\not_dp_st #(.W(161)) u_ist_dn1_0 (.d(st0), .q(alt));")
    with pytest.raises(ValueError, match="every station"):
        routes.collect(None, latency, plan)


def test_two_stations_on_one_bit_stop(tmp_path, monkeypatch):
    latency, plan = stations(tmp_path, monkeypatch)
    wrapper = tmp_path / "bound.sv"
    wrapper.write_text(wrapper.read_text() + "\not_dp_st #(.W(161)) u_ist_dn1_0 (.d(cmd0), .q(st0));")
    with pytest.raises(ValueError, match="multiple emitted station drivers"):
        routes.collect(None, latency, plan)


def test_cascaded_landing_of_two_widths_stops(tmp_path, monkeypatch):
    wrapper, latency = fixture(tmp_path, monkeypatch, 1)
    wrapper.write_text(wrapper.read_text() + """
    wire [33:0] land0;
    ot_dp_clk_landing_cas #(.W(34), .DEPTH(4)) u_cland_up0 (
        .fclk(f), .t_rst_n(r), .clk(clk), .d(up0), .q(land0[32:0]),
        .ready(rd));
    """)
    with pytest.raises(ValueError, match="landing width differs"):
        routes.collect(None, latency)
