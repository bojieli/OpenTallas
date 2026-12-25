"""Crossing receipts include receiver padding. Local XR delays are separate."""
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


def test_unpriced_postkit_station_is_not_treated_as_local_wiring(tmp_path, monkeypatch):
    wrapper, latency = fixture(tmp_path, monkeypatch, 1)
    wrapper.write_text(wrapper.read_text().replace(".d(cmd0)", ".d(station_q)") + """
    wire [160:0] station_q;
    ot_dp_st #(.W(161)) u_ist_dn0_0 (.d(cmd0), .q(station_q));
    """)
    with pytest.raises(ValueError, match="actual selected command bit missing/duplicated"):
        routes.collect(None, latency)
