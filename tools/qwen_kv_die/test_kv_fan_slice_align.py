"""KV-HG 12-25: each fan's four Q slices have to arrive with their valid / beat (kv_fan_slice_align.py): the sum per path, and the real RTL with
exactly those delays (32 of 32 beats right in all 16 slices).  The simulation is skipped without Verilator; the sums are always checked."""
import copy
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import kv_fan_slice_align as A  # noqa: E402

TB = ROOT / "rtl/test/kv_hubboot_1225/tb_fan_slice_align.sv"
RTL = ["rtl/qwen_sys/static_kv_20261014/qkd_seq_static_s.sv", "rtl/lib/ot_rst_relay.sv", "rtl/qwen_sys/kv_die_20261009/ot_qkvd_kv_desc.sv",
       "rtl/qwen_sys/kv_die_20261009/ot_qkvd_kv_seq_merged.sv"]
CYC = {"L1429": 22, "L1430": 21, "L2043": 20, "L2044": 19, "L2040": 20, "L2041": 12, "L2036": 19, "L2035": 20, "L2031": 44, "L2032": 44, "L2033": 38, "L2034": 39}
DEPTH = {"WS": (81, 80, 80, 43, 42), "WN": (47, 46, 46, 9, 8), "ES": (75, 31, 31, 76, 76), "EN": (50, 6, 6, 51, 51)}      # valid / beat, slices 0..3
NATIVE = {"WS": 81, "WN": 20, "ES": 75, "EN": 15}


def plan(cyc=CYC, depth=DEPTH):
    rows = {}
    for n, (st, _side, typ) in enumerate(A.STACKS):
        c, *s = depth[st]
        rows.setdefault(typ, []).append({"src": rf"g_fan_{n}__u_fan$", "port": "^aq$", "sink": f"^astk_{st}", "native": NATIVE[st], "width": 540,
                                         "bits": [[128 * k, 128 * k + 127, d] for k, d in enumerate(s)] + [[512, 539, c]]})
    return {"latency": {"lanes": {k: {"cycles": v} for k, v in cyc.items()}}, "budgets": {"intra_bit_stages": rows}}


def errors(p):
    return A.check(A.lanes(p), A.depths(p))


def test_table_is_aligned():
    p = plan()
    assert errors(p) == []
    assert {k: v[0] for k, v in A.table(A.lanes(p), A.depths(p)).items()} == {"WS": 100, "WN": 66, "ES": 95, "EN": 70}


def test_netlist_depths_are_not():
    assert len(errors(plan(depth={k: (n,) * 5 for k, n in NATIVE.items()}))) == 16


@pytest.mark.parametrize("st, k", [(s, k) for s in DEPTH for k in range(5)])
def test_one_depth_off_by_one(st, k):
    d = copy.deepcopy(DEPTH)
    d[st] = tuple(x + (i == k) for i, x in enumerate(d[st]))
    e = errors(plan(depth=d))
    assert len(e) == (4 if k == 0 else 1) and all(x.startswith(st) for x in e)


@pytest.mark.parametrize("lane", sorted(set(CYC) - {"L2041"}))
def test_one_lane_off_by_one(lane):
    assert errors(plan(cyc={**CYC, lane: CYC[lane] + 1}))


def test_late_pop_is_seen():
    assert errors(plan(cyc={**CYC, "L2041": 20}))                   # below 19 the landing pad fills up to x_v, above it moves the slices


def test_gap_overlap_and_missing_rule():
    for f in (lambda r: r[0]["bits"].pop(), lambda r: r[0]["bits"].append([0, 0, 80]), lambda r: r.pop(0)):
        p = plan()
        f(p["budgets"]["intra_bit_stages"]["kv3_hub_Wo"])
        with pytest.raises(A.AlignError):
            A.depths(p)


def test_landing_file_wins():
    p, sink = plan(), {"L1429": "u_xs", "L1430": "u_xs"}
    land = {"members": [{"lane": l, "sink": "seq__g_xs_0__" + sink.get(l, "u_xs"), "landed": 19 if l == "L2041" else c} for l, c in CYC.items()]}
    assert A.check(A.lanes(p, land), A.depths(p)) == []
    land["members"].append({"lane": "L2031", "sink": "seq__g_fan_2__u_fan", "landed": 45})
    with pytest.raises(A.AlignError):
        A.lanes(p, land)


def params(p):
    v, d = A.lanes(p), A.depths(p)
    q = {"PW": v["prg_W"] - A.PRG_CORE, "PE": v["prg_E"] - A.PRG_CORE, "XVW": v["xv_W"], "XVE": v["xv_E"], "QW": v["pop_W"], "QE": v["pop_E"], "WE0": v["xs0_E"],
         "WE1": v["xs1_E"], "EW2": v["xs2_W"], "EW3": v["xs3_W"], "AW": v["aqm_W"], "AE": v["aqm_E"]}
    for n, (st, _s, _t) in enumerate(A.STACKS):
        q[f"C{n}"] = A.field(d, st, *A.CONTROL)
        q.update({f"D{n}{k}": A.field(d, st, 128 * k, 128 * k + 127) for k in range(4)})
    return q


def verilator5():
    """the first Verilator of version 5 or later, None = none here (a distribution's 4.x knows no --binary)"""
    for v in (os.environ.get("OT_VERILATOR"), str(Path.home() / ".local/opentallas-tools/verilator-5.050/bin/verilator"), shutil.which("verilator")):
        if v and Path(v).is_file():
            m = re.match(r"Verilator (\d+)", subprocess.run([v, "--version"], capture_output=True, text=True).stdout)
            if m and int(m[1]) >= 5:
                return v
    return None


def simulate(p, tmp, name):
    """{stack: (beats, [right beats per slice])}"""
    ver = verilator5()
    if not ver:
        pytest.skip("no verilator 5 (--binary --timing)")
    top = tmp / f"{name}.sv"
    top.write_text(f"`timescale 1ns/1ps\nmodule {name}; reg ck=0; always #1 ck=~ck; tb_fan_slice_align #("
                   + ",".join(f".{k}({v})" for k, v in params(p).items()) + ") t(ck); endmodule\n")
    env = {**os.environ, "CCACHE_DISABLE": "1"}
    r = subprocess.run([ver, "--binary", "--timing", "-j", "4", "-Wno-fatal", "-Wno-WIDTH", "--top-module", name, "-Mdir", str(tmp / f"o_{name}"), str(top), str(TB)]
                       + [str(ROOT / f) for f in RTL], capture_output=True, text=True, env=env)
    assert r.returncode == 0, r.stderr[-1500:]
    o = subprocess.run([str(tmp / f"o_{name}" / f"V{name}")], capture_output=True, text=True, timeout=300).stdout
    got = {m[1]: (int(m[2]), [int(x) for x in m[3].split()]) for m in re.finditer(r"STACK (\w\w) beats (\d+) right ((?:\d+ ){4})start", o)}
    assert set(got) == set(DEPTH), o[-800:]
    return got


def test_simulation(tmp_path):
    assert simulate(plan(), tmp_path, "good") == {s: (32, [32] * 4) for s in DEPTH}


def test_simulation_one_depth_off(tmp_path):
    want = {s: (32, [32] * 4) for s in DEPTH}
    want["WN"] = (32, [32, 32, 32, 0])
    assert simulate(plan(depth={**DEPTH, "WN": (47, 46, 46, 9, 9)}), tmp_path, "red_depth") == want


def test_simulation_one_lane_off(tmp_path):
    got = simulate(plan(cyc={**CYC, "L2031": 45}), tmp_path, "red_lane")     # xs_0 to the east hub one later: slice 0 of ES and EN
    assert got["ES"][1] == got["EN"][1] == [0, 32, 32, 32] and got["WS"][1] == got["WN"][1] == [32] * 4


def test_simulation_netlist_depths(tmp_path):
    got = simulate(plan(depth={k: (n,) * 5 for k, n in NATIVE.items()}), tmp_path, "red_today")
    assert all(b == 32 and max(r) < 32 for b, r in got.values())
