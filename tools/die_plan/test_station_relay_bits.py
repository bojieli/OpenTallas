"""STATION-RELAY 12-25: a relay_depth sink row on a native station delays some payload bits of one bus, and the cycle is declared
at exactly the final leaf inputs those bits reach (KV L2383: bits 396..511 of o_vport_W_N_vo_d2 one register later)."""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind
import kit_relay_depth
import kv_pvalign_tables as PV
import native_istations as NI

ROW = {"inst": "ist_o_x_0", "port": "d", "side": "sink", "D": 1, "bits": [3, 5]}


def vehicle(rows, parts=("m0", "m1")):
    """src -> mid (passes 8 bits through 2 native stations) -> hop (sinks + forwards) -> far.  Two mid instances."""
    w = 8
    b = bind.Binder.__new__(bind.Binder)
    mid = dict(module="mid", outline_um=[100, 100], relay_depth=rows, internal_stations=[dict(conn="bus:o_x", regs_um=[[10, 10], [20, 10]])],
               buses=[dict(name="i_x", dir="in", width=w), dict(name="o_x", dir="out", width=w)])
    b.plan = {"partition_types": {"mid": mid}}
    b.ab = {"internal_stations_types": ["mid"]}
    b.types = {"mid": mid}
    b.by_type = {"mid": list(parts)}
    b.F = SimpleNamespace(cells=[])
    b.sinks, b.bitpos, b.out_bus = {}, {}, defaultdict(list)

    def leaf(path):
        b.F.cells.append(SimpleNamespace(path=path))
        return len(b.F.cells) - 1

    def sink(ci, pn, i, L, j, src):
        """leaf input bit fed by lane bit j; src = (cell, port, bit) of its driver"""
        b.sinks[(ci, pn, i)] = d = ("x", "s", src[0], src[1], src[2], 0, L["dst"])
        b.bitpos[("s", L["dst"], *src)] = (L, j)
        return d
    for n, p in enumerate(parts):
        drv = leaf(f"src{n}")
        a = dict(oname="o_s", iname="i_x", src="s", dst=p, width=w, items=[("leaf", drv, "q", k) for k in range(w)])
        m = dict(oname="o_x", iname="i_h", src=p, dst=f"h{n}", width=w, items=[("fwd", a, k) for k in range(w)])
        # the hop reorders the bits it passes on and drops bits 0 and 7
        f = dict(oname="o_h", iname="i_f", src=f"h{n}", dst=f"f{n}", width=6, items=[("fwd", m, k) for k in (6, 5, 4, 3, 2, 1)])
        for L in (a, m, f):
            b.out_bus[L["src"]].append(L)
        near, far, own = leaf(f"near{n}"), leaf(f"far{n}"), leaf(f"own{n}")
        for k in range(w):
            sink(near, "d", k, m, k, (drv, "q", k))
        for j, k in enumerate((6, 5, 4, 3, 2, 1)):
            sink(far, "y", j, f, j, (drv, "q", k))
        sink(own, "z", 0, a, 4, (drv, "q", 4))            # read inside mid, before the station: never delayed
    return b


TEXT = """module mid (
    input  wire clk,
    input  wire arst_n,
    input  wire [8:0] i_x,
    output wire [8:0] o_x
);
    wire rst_n = arst_n;
    wire [7:0] i_x_q;
    wire i_x_eq;
    ot_dp_st #(.W(8)) u_bin_i_x (.clk(clk), .rst_n(rst_n), .d(i_x[7:0]), .ea(i_x[8]), .q(i_x_q), .eq(i_x_eq));
    ot_dp_st #(.W(8)) u_bout_o_x (.clk(clk), .rst_n(rst_n), .d(i_x_q), .ea(rst_n), .q(o_x[7:0]), .eq(o_x[8]));
endmodule
"""


def built(tmp_path, rows, text=TEXT):
    b = vehicle(rows)
    b._station_relay = {"mid": rows}
    L = b.out_bus["m0"][0]
    f = tmp_path / "rtl" / "mid.sv"
    f.parent.mkdir()
    f.write_text(text)
    assert L["width"] == 8
    NI.materialize(b, "mid", f)
    plain = f.read_text()
    NI.apply_relay_rows(b, "mid", f, bind.sv_id)
    return b, plain, f.read_text()


def test_only_named_bits_get_one_register(tmp_path):
    _b, plain, text = built(tmp_path, [ROW])
    assert "u_ist_o_x_0 " in plain and "u_y_xd_" not in plain
    assert re.findall(r"ot_dp_dly #\(\.W\((\d+)\), \.D\((\d+)\)\) (u_y_xd_\w+)", text) == [("3", "1", "u_y_xd_ist_o_x_0_d_k0_0")]
    assert re.search(r"assign \w+_out\[5:3\] = u_y_xd_ist_o_x_0_d_k0_s0_q;", text)
    assert re.search(r"assign (\w+)_out\[2:0\] = \1_in\[2:0\];", text) and re.search(r"assign (\w+)_out\[7:6\] = \1_in\[7:6\];", text)
    # kit-rtl sees the row as already bound
    again, rep = kit_relay_depth.apply(text, "mid", [ROW], lambda i: "u_" + bind.sv_id(i), bind.sv_id)
    assert again == text and rep["bound"] == 1 and rep["applied"] == 0


def test_cycle_simulation(tmp_path):
    import shutil
    import subprocess
    if not shutil.which("iverilog"):
        pytest.skip("iverilog missing")
    _b, plain, text = built(tmp_path, [ROW])
    tb = """module tb; reg clk=0; always #5 clk=~clk; reg rst=0; reg [7:0] v=0; wire [8:0] o; integer c=0, k, bad=0;
 reg [7:0] h[0:63]; mid u(.clk(clk), .arst_n(rst), .i_x({1'b1, v}), .o_x(o));
 always @(posedge clk) begin h[c%64] <= v; c <= c+1; v <= $random; rst <= c>3;
  if (c>30) for (k=0;k<8;k=k+1) if (o[k] !== h[(c-((k>=3&&k<=5)?LATE:4)+64)%64][k]) bad=bad+1;
  if (c==300) begin if (bad) $fatal(1,"bad"); $finish; end end endmodule"""
    for name, src, late, want in (("row", text, 5, 0), ("no_row", plain, 4, 0), ("no_row_read_as_late", plain, 5, 1)):
        f = tmp_path / f"{name}.sv"
        f.write_text(bind.CELLS + "\n" + src + "\n" + tb.replace("LATE", str(late)))
        r = subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", str(tmp_path / name), str(f)], capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        assert bool(subprocess.run(["vvp", str(tmp_path / name)], capture_output=True).returncode) == bool(want), name


def expected():
    return {f"near{n}.d[{k}]": 1 for n in (0, 1) for k in (3, 4, 5)} | {f"far{n}.y[{j}]": 1 for n in (0, 1) for j in (1, 2, 3)}


def test_declared_pins_are_exactly_the_delayed_bits():
    """every pin behind bits 3..5 of BOTH instances (direct and over the forwarding hop), no pin of another bit, none before the station"""
    b = vehicle([ROW])
    b.declare_station_relays()
    assert b.core_input_pipe == expected()


def test_declared_cycle_adds_to_an_existing_record():
    b = vehicle([ROW])
    b.core_input_pipe = {"near0.d[3]": 2, "far0.y": 4}               # per-bit and whole-port form
    b.declare_station_relays()
    assert b.core_input_pipe["near0.d[3]"] == 3 and b.core_input_pipe["far0.y[1]"] == 5 and b.core_input_pipe["far0.y"] == 4


def test_depth_readers_see_the_cycle():
    """the reader of the receiver pad tables (kv_pvalign_tables.depths) adds the declared cycle of exactly those pins"""
    b = vehicle([ROW])
    b.declare_station_relays()
    pipes = json.loads(json.dumps(b.core_input_pipe))
    depth = PV.depths({}, pipes)[3]
    pins = [f"{s}{n}.{p}[{i}]" for n in (0, 1) for s, p, w in (("near", "d", 8), ("far", "y", 6)) for i in range(w)]
    got = {k: depth(k, ["pin", "x.q[0]", 7, False]) for k in pins}
    assert {k for k, v in got.items() if v == 8} == set(expected()) and set(got.values()) == {7, 8}


def grouped(rows):
    """bus_groups() of the vehicle: {(sink, port, bit): bound_stages}, members and replica depths"""
    b = vehicle(rows)
    b.plan["die"] = {"name": "die"}
    for c in b.F.cells:
        c.ports = {pn: range(sum(1 for (ci, q, _i) in b.sinks if q == pn and b.F.cells[ci] is c)) for pn in "dyz"}
    b.cpart = {ci: re.sub(r"^(src|near|far|own)", lambda m: {"src": "s", "near": "h", "far": "f", "own": "m"}[m[1]], c.path)
               for ci, c in enumerate(b.F.cells)}
    b.bitcyc = {k: 6 + 2 * (v[0]["oname"] == "o_h") for k, v in b.bitpos.items()}
    bg = b.bus_groups()
    per = {(g["sink"], m["sink_port"], i): (m["bound_stages"], m["landed_stages"]) for g in bg["landing"] for m in g["members"]
           for lo, hi in m["sink_bits"] for i in range(lo, hi + 1)}
    return b, bg, per


def test_bound_stages_of_the_solver_table_differ_by_one_on_exactly_those_bits():
    """bus_groups.json landing[].members[].bound_stages is all r8.py (the pad solver) reads: +1 on the pins of bits 3..5, members
    split where only part of their bits is delayed, and the same pins and cycles as bind_core_input_pipe.json"""
    b, bg, on = grouped([ROW])
    _, bg0, off = grouped([])
    assert set(on) == set(off)
    diff = {f"{s}.{p}[{i}]": on[(s, p, i)][0] - off[(s, p, i)][0] for s, p, i in on if on[(s, p, i)] != off[(s, p, i)]}
    b.declare_station_relays()
    assert diff == expected() == b.core_input_pipe
    assert all(on[k][1] - on[k][0] == off[k][1] - off[k][0] for k in on)
    near = next(g for g in bg["landing"] if g["sink"] == "near0")
    assert sorted((m["bound_stages"], m["sink_bits"]) for m in near["members"]) == [(6, [[0, 2], [6, 7]]), (7, [[3, 5]])]
    assert len(next(g for g in bg0["landing"] if g["sink"] == "near0")["members"]) == 1


def test_pad_solver_pads_the_other_bits():
    """r8.solve on that table: the delayed bits get one pad less than the rest of the same word, so the word lands whole"""
    import r8
    _, bg, _ = grouped([ROW])
    parts = {"partitions": [dict(name=f"{p}{n}", type=p) for p in "smhf" for n in (0, 1)]}
    near = [m for m in r8.solve(bg, parts)[0] if m["sink"] == "near0"]
    assert sorted((m["pad"], m["bound"], m["landed"]) for m in near) == [(2, 7, 9), (3, 6, 9)]      # all land with the deepest reader (far: 8 + 1)


def test_depth_views_and_r8_check_use_the_same_cycle():
    b, _, _ = grouped([ROW])
    assert b.depth("near0", "d") == {k: 7 if k in (3, 4, 5) else 6 for k in range(8)}
    assert {k: v["landed_stages"] for k, v in b.timing_depths("near0", "d").items()} == b.depth("near0", "d")
    import inspect
    assert "+ self.station_relay_cycles().get((ci, pn, i), 0)" in inspect.getsource(bind.Binder.align_r8)


def test_no_station_row_changes_nothing(tmp_path):
    b, plain, text = built(tmp_path, [])
    b.declare_station_relays()
    assert text == plain and b.station_relay_cycles() == {} and not hasattr(b, "core_input_pipe")


@pytest.mark.parametrize("inst", ["ist_o_y_0", "ist_i_x_0", "ist_o_x_2", "ist_o_x"])
def test_unknown_bus_or_station_is_no_target(inst):
    assert NI.relay_station(vehicle([ROW]), "mid", inst) is None


def test_station_of_a_kit_only_type_is_no_target():
    b = vehicle([ROW])
    assert NI.relay_station(b, "mid", "ist_o_x_0") == ("o_x", 0)
    b.ab = {}
    assert NI.relay_station(b, "mid", "ist_o_x_0") is None


def test_bits_outside_the_bus_stop(tmp_path):
    with pytest.raises(ValueError, match=r"bits \[3, 8\] outside the 8-bit"):
        built(tmp_path, [dict(ROW, bits=[3, 8])])


def test_a_bit_that_reaches_no_pin_stops():
    b = vehicle([ROW])
    for k in [k for k in b.sinks if b.F.cells[k[0]].path in ("near0", "far0")]:
        del b.sinks[k]
    with pytest.raises(bind.BindError, match="reaches no leaf input"):
        b.declare_station_relays()


def test_a_pin_shared_with_another_driver_stops():
    b = vehicle([ROW])
    k = next(k for k in b.sinks if b.F.cells[k[0]].path == "near0" and k[2] == 4)
    b.sinks[k] = ("or", [b.sinks[k], ("int", 0, "q", 0, 0)])
    with pytest.raises(bind.BindError, match="or / and"):
        b.declare_station_relays()


def test_lockup_on_a_station_row_stops(tmp_path):
    with pytest.raises(ValueError, match="lockup is not supported"):
        built(tmp_path, [dict(ROW, lockup=True)])


# ---- the bind itself: emit() on the smallest raw vehicle
def emitted(tmp_path, rows):
    from test_bind_wavefront import emitter, plan
    raw = plan()
    tn = "src"
    t = raw["partition_types"][tn]
    t["relay_depth"] = rows
    b = emitter(raw)
    b.ab["internal_stations_types"] = [tn]
    t["buses"] = [dict(name="o_x", dir="out", width=8)]
    t["internal_stations"] = [dict(conn="bus:o_x", from_um=[1, 1], to_um=[50, 0], regs_um=[[10, 10], [20, 10]])]
    for p in b.by_type[tn]:
        b.F.cells.append(SimpleNamespace(path=f"{p}.u_l", ports={"q": list(range(8))}, module="lf", params={}))
        ci = len(b.F.cells) - 1
        b.G.dirs[ci] = {"q": "output"}
        b.members[p] = [ci]
        b.out_bus[p] = [dict(oname="o_x", iname="i_x", width=8, cycles=6, src=p, dst="z", lane="L0", id="L0", ft=[],
                             items=[("leaf", ci, "q", k) for k in range(8)])]
    b.G.kind = ["leaf"] * len(b.F.cells)
    b.rel_of = lambda ci: "u_l"
    b.sinks, b.bitpos = {}, {}
    (tmp_path / "rtl").mkdir()
    text, _ = b.emit_type(tn, b.by_type[tn][0])
    return b, tn, text


def test_emit_hands_the_row_to_the_station_step(tmp_path):
    b, tn, text = emitted(tmp_path, [ROW])
    assert b._station_relay == {tn: [ROW]} and "u_y_xd_" not in text
    b, tn, plain = emitted(tmp_path / "off", []) if (tmp_path / "off").mkdir() is None else None
    assert plain == text and not hasattr(b, "_station_relay")


@pytest.mark.parametrize("rows,why", [
    ([dict(ROW, inst="ist_o_nope_0")], "matched no internal sink"),
    ([dict(ROW, inst="ist_o_x_7")], "matched no internal sink"),
    ([ROW, dict(ROW)], "bit runs overlap"),
])
def test_bind_stops_on_a_bad_row(tmp_path, rows, why):
    with pytest.raises(bind.BindError, match=why):
        emitted(tmp_path, rows)


def test_bind_runs_both_steps_in_order():
    src = (Path(bind.__file__)).read_text()
    assert src.index("native_istations.materialize(self, tn, f)") < src.index("native_istations.apply_relay_rows(self, tn, f, sv_id)")
    assert src.index("B.declare_station_relays()") < src.index('_fresh_write_text(out / "bind_core_input_pipe.json"')


def test_pins_changed_after_the_tables_were_built_stop_the_bind():
    """bus_groups.json and bind_core_input_pipe.json must name the same pins: a sink re-pointed in between is refused"""
    b = vehicle([ROW])
    b.station_relay_cycles()
    k = next(k for k in b.station_relay_cycles())
    del b.sinks[k]
    with pytest.raises(bind.BindError, match="changed after bus_groups|reaches no leaf input"):
        b.declare_station_relays()


def test_cycles_are_known_before_check_types_sets_by_type():
    """align_landings reads the cycles first; the binder sets by_type only later, in check_types, from the same members"""
    want = vehicle([ROW]).station_relay_cycles()
    b = vehicle([ROW])
    del b.by_type
    b.parts = {p: {"type": t} for p, t in (("m0", "mid"), ("m1", "mid"), ("h0", "hop"), ("h1", "hop"))}
    b.members = {p: [] for p in b.parts}
    assert want and b.station_relay_cycles() == want
    b.by_type = {"mid": ["m0", "m1"], "hop": ["h0", "h1"]}
    b.declare_station_relays()                         # the same pins once check_types has run
    b = vehicle([ROW])
    b._station_cycles = want
    b.types["mid__v1"] = dict(b.types["mid"], split_of="mid")          # check_types split the type: every part counts once
    b.by_type = {"mid": ["m0"], "mid__v1": ["m1"]}
    b.declare_station_relays()


def test_the_real_binder_asks_before_check_types():
    src = Path(bind.__file__).read_text()
    assert src.index("B.align_landings()") < src.index("B.check_types()")
