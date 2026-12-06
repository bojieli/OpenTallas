"""hold_demand_ilm.rows: demand in the receiver kit's own reference; ring captures and setup-limited bits not placed."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys  # noqa: E402
import hold_demand_die_sta as H  # noqa: E402
import hold_demand_ilm as I  # noqa: E402


def bit(pin, h, arr, cap="rx/u_bound.u_bin_x/q/D", src="tx/x_o[3]"):
    return dict(seam="tx->rx/x_i", dst_pin=pin, src_pin=src, slack_min=str(h), slack_max="NA", port_arr_min=str(arr),
                cap_reg=cap)


def setup(pin, s):
    return dict(dst_pin=pin, slack_max=str(s))


def test_demand_is_the_measured_arrival_in_the_receiver_reference():
    got, skip, tight = I.rows([bit("rx/x_i[3]", -50, 190), bit("rx/arst_n", -20, 200, src="tx/rst_o_0[0]"),
                               bit("rx/x_i[4]", 5, 300), bit("rx/x_i[5]", -9, 100, cap="rx/u_bound.u_cland_x/q/D"),
                               bit("rx/x_i[6]", -200, 20), bit("rx/x_i[7]", -30, 400)],
                              [setup("rx/x_i[7]", 600), setup("rx/x_i[3]", 600), setup("rx/arst_n", 700), setup("rx/x_i[6]", 100)],
                              dict(tx="T", rx="R"), dict(R=300.0), lambda t, b: -85.0)
    d = {(r["dst_bus"], r["bit"]): r for r in got}
    assert set(d) == {("x_i", 3), ("x_i", 7), ("arst_n", -1)}
    assert d[("x_i", 7)]["demand_ps"] == 40.0          # plan min already earlier than the arrival: parent deficit + margin
    assert skip["note: capture flop later than the kit vclk mean (demand = parent deficit + margin)"] == 1
    assert d[("x_i", 3)]["demand_ps"] == 35.0                    # 35 ps tighter than the plan -85
    assert d[("arst_n", -1)]["demand_ps"] == 25.0
    assert [r["bit"] for r in tight] == [6] and skip["ring / forwarded-clock capture"] == 1
    dem, _n = H.harden(got, set())
    assert dem["inputs"]["R"]["x_i"]["3"][1] == 35.0 and "-1" in dem["inputs"]["R"]["arst_n"]


def test_scalar_port_demand_line(monkeypatch):
    monkeypatch.setattr(gen_phys, "die_sta_hold_demand",
                        lambda P, tn: dict(inputs=dict(arst_n={"-1": [3, 25.0]}, x_i={"3": [4, 35.0]}), outputs={}))
    monkeypatch.setattr(gen_phys, "input_hold_min", lambda P, tn: {})
    monkeypatch.setattr(gen_phys, "hold_in_min_ps", lambda P, tn=None: -85.0)

    class P:
        clock = dict(hold_demand=dict(gate_json_sha256="a" * 64, tool_sha256="b" * 64))
    s = gen_phys.die_sta_sdc_lines(P, "R", "inputs")
    assert "set_input_delay -min -110.0000 -clock vclk [get_ports {arst_n}]" in s
    assert "set_input_delay -min -120.0000 -clock vclk [get_ports {x_i[3]}]" in s


def test_scalar_rows_from_a_receipt():
    ports = [dict(port="a->b/arst_n", src="a", dst="b", hold_ff_ps=-2.721), dict(port="a->b/start_i", src="a", dst="b", hold_ff_ps=3.0),
             dict(port="a->b/x_i", src="a", dst="b", hold_ff_ps=-9.0), dict(port="c->d/start_i", src="c", dst="d", hold_ff_ps=-4.668)]
    got = I.scalar_rows(ports, dict(a="TA", b="TB", c="TC", d="TD"), margin=2.0)
    assert [(r["dst_type"], r["dst_bus"], r["bit"], r["demand_ps"], r["k"]) for r in got] == [
        ("TB", "arst_n", -1, 4.721, 1), ("TD", "start_i", -1, 6.668, 1)]
    dem, _n = H.harden(got, set())
    assert dem["inputs"]["TD"]["start_i"]["-1"][1] == 6.668
