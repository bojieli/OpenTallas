import copy
import json
import sys
from pathlib import Path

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
