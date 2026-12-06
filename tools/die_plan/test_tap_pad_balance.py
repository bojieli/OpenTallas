"""tap_pad_balance.py: measured tap arrivals -> die_trial --tap-pad counts (closed-loop die clock tap balance)."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_trial as D  # noqa: E402
import tap_pad_balance as B  # noqa: E402


def arrivals(tmp_path, rows):
    """rows {port: (part, TT late, FF late)} -> ['TT=file', 'FF=file']"""
    out = []
    for i, c in enumerate(("TT", "FF")):
        f = tmp_path / f"tap_arrivals_{c}.json"
        f.write_text(json.dumps({"taps": [dict(port=p, part=r[0], late_ps=r[1 + i], early_ps=r[1 + i] - 50.0,
                                               fall_late_ps=r[1 + i] + 3.0, cppr_node="reg_" + r[0][:1])
                                          for p, r in rows.items()]}))
        out.append(f"{c}={f}")
    return out


ROWS = {"t_a__clk": ("a", 1000.0, 800.0), "t_a__clk_t1": ("a", 1100.0, 880.0), "t_a__clk_t2": ("a", 1209.0, 962.0),
        "t_a__clk_c0": ("a", 700.0, 560.0), "t_b__clk": ("b", 1050.0, 840.0), "t_c__clk": ("c", 500.0, 400.0)}


def test_solve_pads_early_taps_to_the_latest_in_even_inverter_counts(tmp_path):
    arr = B.load_arrivals(arrivals(tmp_path, ROWS))
    groups = B.make_groups(arr, ["g=a,b"])
    assert groups == {"g": ["t_a__clk", "t_a__clk_c0", "t_a__clk_t1", "t_a__clk_t2", "t_b__clk"]}
    pad, rep = B.solve(arr, groups, cell="inv", keep_re=r"clk_c\d+$")
    assert "t_c__clk" not in pad, "a tap outside every group is left alone"
    assert "t_a__clk_t2" not in pad, "the latest tap gets no pad"
    assert all(n > 0 and n % 2 == 0 for n in pad.values())
    u = B.PAD_CELLS["inv"][1]
    for p in ("t_a__clk", "t_a__clk_t1", "t_b__clk"):
        for i, c in enumerate(("TT", "FF")):
            after = ROWS[p][1 + i] + pad[p] // 2 * u[c]
            assert abs(after - ROWS["t_a__clk_t2"][1 + i]) <= u[c], (p, c)
    g = rep["groups"]["g"]
    assert g["balanced"] == 4 and g["kept"] == 1
    for c in ("TT", "FF"):
        assert g["corners"][c]["predicted_max_ps"] - g["corners"][c]["predicted_min_ps"] < u[c] + 1e-6
        assert g["corners"][c]["measured_max_ps"] - g["corners"][c]["measured_min_ps"] > 150
    # the kept (early by contract) tap rides the common shift: its offset to the median moves by less than one unit
    shift = g["corners"]["TT"]["common_shift_ps"]
    assert abs(pad["t_a__clk_c0"] // 2 * u["TT"] - shift) <= u["TT"]
    assert rep["cells"] == sum(pad.values())


def test_buf_cell_and_base_trim(tmp_path):
    arr = B.load_arrivals(arrivals(tmp_path, ROWS))
    groups = B.make_groups(arr, None, by_part=True)
    assert set(groups) == {"a", "b", "c"}
    pad, _ = B.solve(arr, {"a": groups["a"]}, cell="buf", keep_re=r"clk_c\d+$")
    assert pad and all(n > 0 for n in pad.values())
    # second pass: the arrivals were measured WITH base pads; a tap that overshot is trimmed, never below 0
    over = dict(ROWS)
    over["t_a__clk"] = ("a", 1250.0, 995.0)          # padded tap now 41 ps (TT) later than the latest unpadded tap
    arr2 = B.load_arrivals(arrivals(tmp_path, over))
    base = {"t_a__clk": 14, "t_a__clk_t1": 6}
    pad2, _ = B.solve(arr2, {"a": groups["a"]}, cell="inv", keep_re=r"clk_c\d+$", base=base)
    assert 0 < pad2["t_a__clk"] <= 14 and pad2["t_a__clk"] % 2 == 0
    assert pad2["t_a__clk_t1"] > 6
    with pytest.raises(ValueError, match="multiple"):
        B.solve(arr2, {"a": groups["a"]}, cell="inv", base={"t_a__clk": 3})


def test_groups_and_inputs_are_checked(tmp_path):
    specs = arrivals(tmp_path, ROWS)
    arr = B.load_arrivals(specs)
    with pytest.raises(ValueError, match="no tap"):
        B.make_groups(arr, ["g=zz"])
    with pytest.raises(ValueError, match="is in groups"):
        B.make_groups(arr, ["g=a", "h=a*"])
    assert B.make_groups(arr, ["g=a*"]) == B.make_groups(arr, ["g=a"])
    assert set(B.make_groups(arr, None, by_region=True)) == {"reg_a", "reg_b", "reg_c"}
    bad = tmp_path / "x.json"
    bad.write_text(json.dumps({"taps": [dict(port="t_z__clk", part="z", late_ps=1.0)]}))
    with pytest.raises(ValueError, match="same tap ports"):
        B.load_arrivals([specs[0], f"FF={bad}"])
    sp = B.spread(arr, {"a": ["t_a__clk", "t_a__clk_t1", "t_a__clk_t2", "t_a__clk_c0"]}, r"clk_c\d+$")
    assert sp["a"]["TT"]["spread_ps"] == 209.0 and sp["a"]["kept"] == 1
    assert sp["a"]["TT"]["fall_minus_rise_ps"] == [3.0, 3.0]


def test_cli_writes_the_die_trial_tap_pad_file(tmp_path):
    specs = arrivals(tmp_path, ROWS)
    out, rep = tmp_path / "tap_pad.json", tmp_path / "rep.json"
    argv = ["solve", "--arr", specs[0], "--arr", specs[1], "--group", "g=a,b", "--keep-offset", r"clk_c\d+$",
            "--out", str(out), "--report", str(rep)]
    assert B.main(argv) == 0
    doc = json.loads(out.read_text())
    assert doc["cell"] == "inv" and doc["pad"]
    loaded = D.load_tap_pad(out)
    assert loaded["cell"] == "inv" and all(loaded[k] == v for k, v in doc["pad"].items())
    assert json.loads(rep.read_text())["measured"]["g"]["TT"]["spread_ps"] == 209.0
    # second pass through the CLI with --base
    out2 = tmp_path / "tap_pad2.json"
    assert B.main(argv[:-4] + ["--base", str(out), "--out", str(out2)]) == 0
    assert all(v >= doc["pad"].get(k, 0) for k, v in json.loads(out2.read_text())["pad"].items())


def test_die_trial_inverter_pads_keep_polarity():
    def nodes():
        return {0: dict(x=10., y=10., parent=None, level=0, kids=[], region_root="A",
                        taps=[("part", "ck", 70., 60.), ("part", "ck2", 80., 60.)])}
    pads = {"t_part__ck": 2, "t_part__ck2": 4}
    v, place, taps, nb, po = D.tree_netlist(nodes(), [], tap_pad=pads, tap_pad_cell="inv")
    assert v.count(f"  {D.CLK_INV} p0_t_part__ck") == 6 and f"  {D.BUF} p0_" not in v
    assert po["p0_t_part__ck2_3"] == "p0_t_part__ck2_2"
    with pytest.raises(ValueError, match="odd pad count"):
        D.tree_netlist(nodes(), [], tap_pad={"t_part__ck": 3}, tap_pad_cell="inv")
    with pytest.raises(ValueError, match="tap_pad_cell"):
        D.tree_netlist(nodes(), [], tap_pad=pads, tap_pad_cell="x")
    # default cell: the BUF netlist, unchanged
    assert D.tree_netlist(nodes(), [], tap_pad=pads) == D.tree_netlist(nodes(), [], tap_pad=pads, tap_pad_cell="buf")
    assert f"  {D.BUF} p0_t_part__ck_0" in D.tree_netlist(nodes(), [], tap_pad=pads)[0]


def test_measured_pad_unit_replaces_the_chain_calibration(tmp_path):
    """a padded measurement of the same tree gives the delay one pair really delivered on each tap"""
    arr = B.load_arrivals(arrivals(tmp_path, ROWS))
    groups = {"a": ["t_a__clk", "t_a__clk_t1", "t_a__clk_t2", "t_a__clk_c0"]}
    pad1, _ = B.solve(arr, groups, cell="inv", keep_re=r"clk_c\d+$")
    # the routed pairs delivered 26 ps TT / 20 ps FF on t_a__clk and 40 / 31 on t_a__clk_t1 (a spread chain)
    gain = {"t_a__clk": (26.0, 20.0), "t_a__clk_t1": (40.0, 31.0)}
    padded = {p: (r[0], r[1] + pad1.get(p, 0) // 2 * gain.get(p, (26.0, 20.0))[0],
                  r[2] + pad1.get(p, 0) // 2 * gain.get(p, (26.0, 20.0))[1]) for p, r in ROWS.items()}
    d2 = tmp_path / "cal"
    d2.mkdir()
    cal = B.load_arrivals(arrivals(d2, padded))
    u = B.measured_units(arr, cal, pad1, "inv")
    assert abs(u["TT"]["t_a__clk"] - 26.0) < 1e-9 and abs(u["FF"]["t_a__clk_t1"] - 31.0) < 1e-9
    assert "t_a__clk_t2" not in u["TT"]
    pad2, rep = B.solve(arr, groups, cell="inv", keep_re=r"clk_c\d+$", units=u)
    assert pad2["t_a__clk"] < pad1["t_a__clk"] and pad2["t_a__clk_t1"] < pad1["t_a__clk_t1"]
    for p in ("t_a__clk", "t_a__clk_t1"):
        after = ROWS[p][1] + pad2[p] // 2 * gain[p][0]
        assert abs(after - ROWS["t_a__clk_t2"][1]) <= gain[p][0]
    assert rep["measured_unit_ps"]["TT"]["taps"] == 3 and rep["measured_unit_ps"]["TT"]["max"] == 40.0
    # CLI form
    out = tmp_path / "p1.json"
    out.write_text(json.dumps({"pad": pad1, "cell": "inv"}))
    out2 = tmp_path / "p2.json"
    sp, sc = arrivals(tmp_path, ROWS), arrivals(d2, padded)
    assert B.main(["solve", "--arr", sp[0], "--arr", sp[1], "--group", "a=a", "--keep-offset", r"clk_c\d+$",
                   "--cal-arr", sc[0], "--cal-arr", sc[1], "--cal-pad", str(out), "--out", str(out2)]) == 0
    assert json.loads(out2.read_text())["pad"] == pad2
