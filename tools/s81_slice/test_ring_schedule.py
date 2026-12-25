import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ring_schedule as R  # noqa: E402

REAL = "0022220022222222"


def plan(d, skip=()):
    ports = {**{p: d[0] for p in ("ci_b", "ci_dir")}, **{p: d[1] for p in ("dl_ev", "dl_e", "dl_wv", "dl_w", "dl_vv", "dl_vb")}}
    t = lambda n, rows: {"hard_cores": [{"inst": "u_xr", "module": "ot_s81sl_xrt1"}],  # noqa: E731
                         "relay_depth": [{"inst": "u_xr", "port": p, "side": "source" if p[:2] == "ci" else "sink", "D": v} for p, v in ports.items()] if rows else []}
    return {"partitions": [{"name": R.pin(i) + "_C", "type": f"t{i}"} for i in range(16)], "partition_types": {f"t{i}": t(i, i not in skip) for i in range(16)}}


def bound(ci, dl, one=None):
    w = {"ci_b": 1076, "ci_dir": 3, "dl_ev": 1, "dl_e": 1075, "dl_wv": 1, "dl_w": 1075, "dl_vv": 1, "dl_vb": 275}
    out, con = [], []
    for p in w:
        n = ci if p.startswith("ci_") else dl
        n = one.get(p, n) if one else n
        con.append(f".{p}(x_{p}{n if not p.startswith('ci_') else 0})")
        for k in range(n):
            out.append(f"  ot_dp_dly #(.W({w[p]}), .D(1)) r_{p}{k} (.clk(clk), .d(x_{p}{k}), .q(x_{p}{k + 1}));")
    return "module m;\n  ot_s81sl_xrt1 u_xr (" + ", ".join(con) + ");\n" + "\n".join(out) + "\nendmodule\n"


def test_every_beat_reaches_every_slice_once_without_a_shared_slot():
    ring = R.Ring(R.declared(REAL))
    starts, arr = R.gather(ring, 10, "x")
    assert len(starts) == 80 and all(s == b // 5 for b, (s, _, _) in starts.items())
    for i, a in arr.items():
        assert sorted(b for _, _, b in a) == list(range(80))
        assert len({(d, s) for d, s, _ in a}) == 80                       # one beat a gather output a cycle
        for d, s, b in a:
            c = b // 5 // 2
            assert s == (0 if c == i // 2 else 1 if c < i // 2 else 2)
    assert max(d for a in arr.values() for d, _, _ in a) - 10 <= 83


def test_second_gather_overlaps_and_shares_no_slot():
    ring = R.Ring(R.declared(REAL))
    _, a = R.gather(ring, 0, "q")
    _, b = R.gather(ring, 0, "b")
    assert min(d for v in b.values() for d, _, _ in v) < max(d for v in a.values() for d, _, _ in v)
    for i in range(16):
        assert not {(d, s) for d, s, _ in a[i]} & {(d, s) for d, s, _ in b[i]}


def test_command_dates_follow_the_registers():
    z = R.Ring(R.declared("0" * 16)).command_dates(0, 0)[0]
    d = R.Ring(R.declared(REAL)).command_dates(0, 0)[0]
    assert z == {8: 5, 6: 12, 10: 12, 4: 14, 12: 14, 2: 16, 14: 16, 0: 18}
    assert {i: d[i] - z[i] for i in z} == {8: 1, 6: 3, 10: 4, 4: 4, 12: 4, 2: 4, 14: 4, 0: 3}       # root dl, then dl + ci of the root + dl of the slice


def test_taken_slot_is_refused_and_books_nothing():
    ring = R.Ring(R.declared(REAL))
    ring.command(0, 5, "a")
    n = len(ring.used)
    with pytest.raises(R.ScheduleError):
        ring.command(0, 5, "b")
    assert len(ring.used) == n


def test_depths_from_plan_and_netlist():
    p = plan((2, 1), skip=(0, 1, 6, 7))
    st = R.depths(p, {13: bound(2, 1), 0: bound(0, 0)})
    assert (st[13].ci, st[13].dl, st[13].source) == (2, 1, "netlist") and (st[0].ci, st[0].dl, st[0].source) == (0, 0, "netlist")
    assert (st[12].ci, st[12].dl, st[12].source) == (2, 1, "plan rows") and (st[6].ci, st[6].dl) == (0, 0)


@pytest.mark.parametrize("text", [bound(1, 1), bound(2, 0), bound(0, 0), bound(2, 1, {"dl_w": 0}), "module m; endmodule"])
def test_netlist_that_differs_from_the_plan_stops(text):
    with pytest.raises(R.ScheduleError):
        R.depths(plan((2, 1)), {13: text})


def test_missing_slice_and_router_option_stop():
    p = plan((2, 1))
    p["partition_types"]["t3"]["verilog_defines"] = ["OT_S81SL_RSTOP_XMID1"]
    with pytest.raises(R.ScheduleError, match="XMID"):
        R.depths(p)
    p = plan((2, 1))
    p["partitions"] = p["partitions"][:-1]
    with pytest.raises(R.ScheduleError, match="s_7N"):
        R.depths(p)


def test_command_line_writes_the_arrivals(tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(plan((2, 1), skip=(0, 1, 6, 7))))
    b = tmp_path / "b.v"
    b.write_text(bound(2, 1))
    assert R.main(["--plan", str(f), "--bound", f"s_6N={b}", "--out", str(tmp_path / "r.json")]) == 0
    r = json.loads((tmp_path / "r.json").read_text())
    assert r["stops"]["s_6N"]["source"] == "netlist" and len(r["arrivals"]["s_0S"]) == 80


@pytest.mark.parametrize("digit", "34")
def test_ci_counts_only_at_the_roots_and_dl_everywhere(digit):
    def dates(text):
        ring = R.Ring(R.declared(text))
        c = [ring.command(k, 5, k) for k in (0, 1)]
        return c, R.gather(ring, 40, "x")
    for i in (2, 5, 8, 9, 12, 15):
        same = dates(REAL) == dates(REAL[:i] + digit + REAL[i + 1:])
        assert same == (digit == "4" and i not in (8, 9))


def test_layer_calendar_takes_the_compiled_arrivals(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(HERE.parent / "s81_dv" / "layer_prog"))
    monkeypatch.syspath_prepend(str(HERE.parent / "s81_static_control"))
    import xs_calendar as XC
    f = tmp_path / "r.json"
    assert R.main(["--declared", REAL, "--out", str(f)]) == 0
    P, S = [5120 << 1 | 80 << 14 | 80 << 46, 0], [1 | n // 8 << 1 | n % 8 << 9 | 3 << 12 for n in range(80)]
    arr = json.loads(f.read_text())["arrivals"]
    old = XC.compile_phase(P, S, 0, 5)
    for i in range(16):
        c = XC.compile_phase(P, S, 0, i, ring=str(f))
        want = arr[R.pin(i)]
        assert [(s, g) for _, s, _, g in c["arr"]] == [(s, b) for _, s, b in want] and c["slack"] >= 0
        assert {a[0] - d for a, (d, _, _) in zip(c["arr"], want)} == {XC.GA0 - min(d for v in arr.values() for d, _, _ in v)}
        assert c["packed"] == XC.compile_phase(P, S, 0, i)["packed"] and c["D"] == old["D"]       # only the arrivals move
    monkeypatch.setenv("OT_XS_RING_SCHEDULE", str(f))
    assert XC.compile_phase(P, S, 0, 5)["arr"] == XC.compile_phase(P, S, 0, 5, ring=str(f))["arr"] != old["arr"]
    slack = XC.compile_phase(P, S, 0, 5)["slack"]
    monkeypatch.setattr(XC, "TS", XC.TS - slack)                                                  # the first read just in time
    assert XC.compile_phase(P, S, 0, 5)["slack"] == 0
    monkeypatch.setattr(XC, "TS", XC.TS - 1)                                                      # one edge too early
    with pytest.raises(ValueError, match="edges before it arrives"):
        XC.compile_phase(P, S, 0, 5)
    monkeypatch.undo()
    late = json.loads(f.read_text())
    late["arrivals"]["s_2N"].pop()
    f.write_text(json.dumps(late))
    with pytest.raises(ValueError, match="every beat once"):
        XC.compile_phase(P, S, 0, 5, ring=str(f))
