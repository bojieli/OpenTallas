import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ring_stage_rows as R  # noqa: E402


def good():
    rows = [{"inst": "u_s_1S_u_lp_u_xr", "port": p, "side": s, "D": 1, "stages_existing": 0} for p, s in R.SIDE.items()]
    return {"partition_types": {"c1x": {"hard_cores": [{"inst": "u_c.u_xr", "module": "ot_s81sl_xrt1"}],
                                        "relay_depth": rows + [{"inst": "u_s_1S_u_lp_u_xr", "port": "rb_v", "side": "source", "D": 1}]},
                                "other": {"hard_cores": [], "relay_depth": [{"inst": "u_a", "port": "i", "side": "sink", "D": 3}]}}}


def rows(p):
    return p["partition_types"]["c1x"]["relay_depth"]


def test_complete_set_passes_and_full_bits_pass():
    p = good()
    assert R.check_plan(p, require=["c1x"], require_all=True) == ([], ["c1x"])
    for r in rows(p):
        if r["port"] in R.WIDTH:
            r["bits"] = [0, R.WIDTH[r["port"]] - 1]
    assert R.check_plan(p)[0] == []


def test_every_single_missing_port_is_refused():
    for port in R.WIDTH:
        p = good()
        rows(p)[:] = [r for r in rows(p) if r["port"] != port]
        assert R.check_plan(p)[0] == [f"c1x: {port} has no row"]


def test_every_single_other_depth_or_side_or_short_bits_is_refused():
    for i, port in enumerate(R.WIDTH):
        for key, val in (("D", 2), ("side", "sink" if R.SIDE[port] == "source" else "source"), ("bits", [1, R.WIDTH[port]])):
            p = good()
            rows(p)[i][key] = val
            bad = R.check_plan(p)[0]
            assert len(bad) == 1 and port in bad[0], (port, key, bad)


def test_double_rows_two_instances_wrong_core_and_absent():
    p = good()
    rows(p).append(copy.deepcopy(rows(p)[0]))
    assert any("listed twice" in b for b in R.check_plan(p)[0])
    p = good()
    rows(p)[0]["inst"] = "u_s_2S_u_xr"
    assert any("2 instances" in b for b in R.check_plan(p)[0])
    p = good()
    p["partition_types"]["c1x"]["hard_cores"] = []
    assert any("without an ot_s81sl_xrt core" in b for b in R.check_plan(p)[0])
    p = good()
    rows(p).clear()
    assert R.check_plan(p) == ([], [])
    assert R.check_plan(p, require_all=True)[0] == ["c1x: no ring stage rows (required)"]
    assert R.check_plan(p, require=["zz"])[0] == ["zz: required type is not in the plan"]


def test_command_line(tmp_path, capsys):
    f = tmp_path / "p.json"
    p = good()
    f.write_text(json.dumps(p))
    assert R.main([str(f), "--require", "c1x"]) == 0
    rows(p)[2]["D"] = 3
    f.write_text(json.dumps(p))
    assert R.main([str(f)]) == 1
    assert "dl_ev has D 3, not 1" in capsys.readouterr().out


def test_stage_depth_is_zero_one_or_an_error():
    p = good()
    t = p["partition_types"]
    assert R.stage_depth(t["c1x"]) == 1 and R.stage_depth(t["other"]) == 0
    for r in rows(p):
        r["D"] = 2
    assert R.stage_depth(t["c1x"]) == 2                    # the caller compares: a calendar made for 1 must refuse this
    for port in R.WIDTH:                                   # partial set, uneven set, unusable depth
        for change in ("drop", 3, None, 0):
            p = good()
            r = next(r for r in rows(p) if r["port"] == port)
            rows(p).remove(r) if change == "drop" else r.update(D=change)
            with pytest.raises(ValueError):
                R.stage_depth(p["partition_types"]["c1x"], "c1x")


def two(p, ci=2):
    for r in rows(p):
        if r["port"].startswith("ci_"):
            r["D"] = ci
    return p


def test_ci_depth_of_its_own():
    p = two(good())
    assert R.check_plan(p, 1, ci_depth=2)[0] == []
    assert R.check_plan(p, 1)[0]                                   # not the D 1 form
    assert R.check_plan(good(), 1, ci_depth=2)[0]                  # one ci register where two are asked for
    assert R.stage_depths(p["partition_types"]["c1x"]) == (2, 1)
    with pytest.raises(ValueError):
        R.stage_depth(p["partition_types"]["c1x"])                 # no single depth
    assert R.stage_depths({"relay_depth": []}) == (0, 0)


@pytest.mark.parametrize("port,d", [("ci_b", 1), ("ci_dir", 1), ("dl_vb", 2), ("dl_ev", 2)])
def test_uneven_depths_inside_a_type_are_refused(port, d):
    p = two(good())
    next(r for r in rows(p) if r["port"] == port)["D"] = d
    assert R.check_plan(p, 1, ci_depth=2)[0]
    with pytest.raises(ValueError):
        R.stage_depths(p["partition_types"]["c1x"])


def bound(ci=2, dl=1, skip=()):
    """a bound slice in the binder's text form: ci registers one instance each, dl registers in front of the core"""
    s, c = [], []
    for p, w in R.WIDTH.items():
        lo = 1 if p in ("dl_e", "dl_w", "dl_vb") else 0
        src = f"w_{'u_xr' if p.startswith('ci_') else 'u_xg'}_{p}"
        net, rng = src, f"[{w - 1 + lo}:{lo}]" if w > 1 else "[0]"
        for k in range(0 if p in skip else ci if p.startswith("ci_") else dl):
            q = f"lp_{p}_{k}"
            s.append(f"    ot_dp_dly #(.W({w}), .D(1)) u_y_xd_{p}_{k} (.clk(clk), .d({net}{rng}), .q({q}));  // relay_depth: stage {k + 1} (x)")
            net, rng = q, ""
        c.append(f"        .{p}({src if p.startswith('ci_') else net + ('[0]' if w == 1 else '')})")
    return "module s81p_x (clk);\n" + "\n".join(s) + "\n    ot_s81sl_xrt1 #(.FACE_LAND(2), .PDSK(15'b0)) u_u_xr (\n        .clk(clk),\n" + ",\n".join(c) + "\n    );\nendmodule\n"


def test_bound_rtl_depth_per_word():
    assert R.check_bound("t", bound(2, 1), 1, 2) == []
    assert R.check_bound("t", bound(0, 0), 1, 2) == []                          # a type without the stage
    assert R.check_bound("t", bound(0, 0), 1, 2, may_be_bare=False)
    assert len(R.check_bound("t", bound(1, 1), 1, 2)) == 2                      # ci_b and ci_dir one short
    assert R.bound_depths(bound(2, 1))["u_u_xr"]["ci_dir"] == 2


@pytest.mark.parametrize("p", sorted(R.WIDTH))
def test_bound_rtl_word_without_its_register_is_found(p):
    assert len(R.check_bound("t", bound(2, 1, skip=(p,)), 1, 2)) == 1
    assert R.check_bound("t", bound(2, 1).replace("module s81p", "module x") .replace("ot_s81sl_xrt1", "other"), 1, 2)
