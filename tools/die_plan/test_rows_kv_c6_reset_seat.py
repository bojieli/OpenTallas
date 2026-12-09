"""rows_kv_c6_reset_seat_1208.py with a stand-in reset solver: pins prior parents, moves one face site, refuses anything else"""
import json
import subprocess
import sys
from pathlib import Path

ROW = Path(__file__).resolve().parent / "rows_kv_c6_reset_seat_1208.py"

SCHEMA = '''
class Plan:
    def __init__(self, raw, path):
        self.raw, self.types = raw, raw["partition_types"]
        self.parts = {p["name"]: p for p in raw["partitions"]}
    def to_die(self, part, xy):
        o = self.parts[part]["origin_um"]
        return (o[0] + xy[0], o[1] + xy[1])
'''
RESET = '''
def _site(P):
    return (P.types["kv3_io_ft_v1"].get("reset") or {}).get("face_sites_um", {}).get("W0", [8.16, 129.568])
def _dist(P):
    return abs(100 + _site(P)[0] - 108.16) + abs(_site(P)[1] - 0.0) + P.raw.get("extra_um", 145.9)
def wf_plan(P):
    pins = (P.raw.get("reset") or {}).get("parent_pins", {})
    return {"parts": {"sys_SE": {"parent": pins.get("sys_SE", P.raw["parent_now"]), "release": 5}, "io_E6": {"release": 4}}}
def pinned_out_of_reach(P):
    d = _dist(P)
    return [("sys_SE", "io_E6", round(d, 3))] if (P.raw.get("reset") or {}).get("parent_pins") and d > 275 else []
def wf_solve(P):
    return {"unreachable": [], "choice": {"kv3_sys_SD_v1": [0.0, 0.0]}}
def face_sites(P, t):
    return [{"face": "W", "j": 0, "xy": _site(P)}]
def _snap(P, x, y):
    return (round(x, 3), round(y, 3))
def for_type(P, t):
    return {}
'''


def run(tmp_path, **plan_extra):
    tools = tmp_path / "tools"
    tools.mkdir(exist_ok=True)
    (tools / "schema.py").write_text(SCHEMA)
    (tools / "reset_tree.py").write_text(RESET)
    base = dict(partition_types={"kv3_io_ft_v1": {}, "kv3_sys_SD_v1": {}},
                partitions=[dict(name="io_E6", type="kv3_io_ft_v1", origin_um=[100, 0]),
                            dict(name="sys_SE", type="kv3_sys_SD_v1", origin_um=[108.16, 0])])
    (tmp_path / "record.json").write_text(json.dumps(dict(base, parent_now="io_E6")))
    (tmp_path / "plan.json").write_text(json.dumps(dict(base, parent_now="elsewhere", **plan_extra)))
    return subprocess.run([sys.executable, "-B", str(ROW), str(tmp_path / "record.json"), str(tmp_path / "plan.json"),
                           str(tmp_path / "out.json"), "--tools", str(tools), "--tree", str(tmp_path)], capture_output=True, text=True)


def test_pins_the_record_parent_and_reseats_the_site(tmp_path):
    r = run(tmp_path)
    assert r.returncode == 0, r.stderr
    out = json.loads((tmp_path / "out.json").read_text())
    assert out["reset"]["parent_pins"] == {"sys_SE": "io_E6"}
    assert out["partition_types"]["kv3_io_ft_v1"]["reset"]["face_sites_um"]["W0"] == [8.16, 120.928]


def test_refuses_when_one_pitch_is_not_enough_and_writes_nothing(tmp_path):
    r = run(tmp_path, extra_um=170.0)
    assert r.returncode != 0 and "C6 reset" in r.stderr and not (tmp_path / "out.json").exists()
