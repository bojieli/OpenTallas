import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "actions"))
sys.path.insert(0, HERE)
import cong_rung as R  # noqa: E402
import physio as P  # noqa: E402


def mark(d, x, y, cap, ov, w=0.57):
    return "violation type: %s congestion\n\tsrcs: net:a\n\tcomment: capacity:%d usage:%d congestion:%d\n\tbbox = (%.2f, %.2f) - (%.2f, %.2f) on Layer -\n" % (
        "Horizontal" if d == "H" else "Vertical", cap, cap + ov, ov, x, y, x + w, y + w)


def request(tmp_path):
    req = P.new_request("QC", "t", P.new_kit("/k", "h", "grt"), P.new_sensor("grt"))
    req["sensor"]["overflow_total"] = 100
    P.add_request(req, "CONG-PINFACE", {"bbox_um": [10, 10, 20, 12], "between": ["a", "b"], "axis": "x"}, {"overflow": 90})
    P.add_request(req, "CONG-MACROEDGE", {"bbox_um": [30, 30, 32, 32], "between": ["a"]}, {"overflow": 1})
    p = tmp_path / "phys_request.json"
    p.write_text(json.dumps(req))
    return str(p)


def test_widen_sized_from_map_and_needs_plan_row(tmp_path):
    rpt = tmp_path / "c.rpt"
    rpt.write_text(mark("V", 12, 11, 13, 100) + mark("V", 13, 11, 13, 125) + mark("V", 12, 10, 13, 50) + mark("H", 12, 11, 8, 400))
    um, why = R.size_widen(R.parse_rpt(str(rpt)), [10, 10, 20, 12], "x")
    assert why["cross_section_tracks"] == 225 and um == 13.824   # 225 / (13 / 0.57) * 1.25 = 12.3 um -> 8 x 1.728
    rc = R.main(["apply", "--request", request(tmp_path), "--out", str(tmp_path / "o"), "--rung", "widen", "--rpt", str(rpt)])
    res = {r["id"]: r for r in json.load(open(tmp_path / "o" / "phys_response.json"))["results"]}
    assert rc == 3 and res["p001"]["reason"] == "NEEDS-PLAN-ROW" and res["p001"]["abs"]["widen"]["add_um"] == 13.824


def test_dens_covers_big_spots_only(tmp_path):
    rc = R.main(["apply", "--request", request(tmp_path), "--out", str(tmp_path / "d"), "--rung", "dens"])
    assert rc == 0
    assert open(tmp_path / "d" / "cong_spec.txt").read().split("\n")[0] == "dens 0.000 0.000 32.000 24.000 20"
    res = json.load(open(tmp_path / "d" / "phys_response.json"))["results"]
    assert [r["status"] for r in res] == ["APPLIED", "ALREADY"]


def test_halo_ring_outside_the_nearest_face():
    q = {"region": {"bbox_um": [19, 12, 21, 14], "between": ["a"]}}
    assert R.halo_lines(q, {"a": (5.0, 5.0, 20.0, 25.0)}, 4.0) == ["halo 20.000 5.000 24.000 25.000"]
