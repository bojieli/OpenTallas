"""QC-VWC-SEAT 12-24: rows_qc_suc_vwc_seat.py drops the stale u_vwc relay_sites seats far from vc; check_qc_suc_vwc_seat.py proves reach / no-macro / taps-stay before placement."""
import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_qc_suc_vwc_seat as C  # noqa: E402

ROW = HERE / "rows_qc_suc_vwc_seat.py"
CHK = HERE / "check_qc_suc_vwc_seat.py"
T = "slw_su_c__cl19bb38ef"


def core(inst, x, y, w=250.0, h=216.0):
    return dict(inst=inst, origin_um=[x, y], orient="R0", outline_um=[w, h])


def plan():
    t = dict(outline_um=[1537.92, 1477.44], clock=dict(taps=[dict(name="t0", xy=[1, 2])], view_taps=[["clk", 1, 2]]),
             hard_cores=[core("u_suvm_u_vm8q_u_va", 43, 60), core("u_suvm_u_vm8q_u_vb", 320, 60), core("u_suvm_u_vm8q_u_vc", 665, 60),
                         core("u_suvm_u_vm8q_u_ch", 544, 557, 250, 216)],
             relay_sites={"u_u_suvm_u_vm8q_u_vwa/q[0]": [100.0, 320.0], "u_u_suvm_u_vm8q_u_vwb/q[0]": [400.0, 320.0],
                          "u_u_suvm_u_vm8q_u_vwc/q[0]": [640.0, 200.0],       # west of vc, 25 um: kept
                          "u_u_suvm_u_vm8q_u_vwc/q[1]": [750.0, 553.0],       # 277 um above vc: dropped
                          "u_u_suvm_u_vm8q_u_vwc/q[2]": [700.0, 100.0],       # inside the vc box: dropped
                          "u_other/q[0]": [10.0, 10.0]})
    return dict(partition_types={T: t, "other": dict(clock={}, relay_sites={})})


def run_row(tmp, p, extra=()):
    a = tmp / "in.json"; a.write_text(json.dumps(p)); o = tmp / "out.json"; r = tmp / "rep.json"
    res = subprocess.run([sys.executable, "-I", str(ROW), str(a), str(o), str(r), "--types", T, *extra], capture_output=True, text=True)
    return res, o, r


def test_the_row_drops_far_and_inside_seats_and_nothing_else(tmp_path):
    p = plan(); res, o, r = run_row(tmp_path, p)
    assert res.returncode == 0, res.stderr
    out = json.loads(o.read_text()); t = out["partition_types"][T]
    assert sorted(k for k in t["relay_sites"] if "vwc" in k) == ["u_u_suvm_u_vm8q_u_vwc/q[0]"]
    assert "u_other/q[0]" in t["relay_sites"] and "u_u_suvm_u_vm8q_u_vwa/q[0]" in t["relay_sites"]
    assert json.loads(r.read_text())[T]["dropped"] == 2
    for k in ("clock", "hard_cores", "outline_um"):
        assert t[k] == p["partition_types"][T][k]
    assert out["partition_types"]["other"] == p["partition_types"]["other"]


def test_the_row_is_idempotent(tmp_path):
    res, o, _ = run_row(tmp_path, plan()); once = o.read_text()
    d2 = tmp_path / "b"; d2.mkdir(); (d2 / "in.json").write_text(once)
    res2 = subprocess.run([sys.executable, "-I", str(ROW), str(d2 / "in.json"), str(d2 / "o.json"), str(d2 / "r.json"), "--types", T], capture_output=True, text=True)
    assert res2.returncode == 0 and (d2 / "o.json").read_text() == once


def test_the_row_refuses_a_type_without_the_vc_core(tmp_path):
    p = plan(); p["partition_types"][T]["hard_cores"] = p["partition_types"][T]["hard_cores"][:2]
    res, _, _ = run_row(tmp_path, p)
    assert res.returncode != 0 and "REFUSED" in (res.stderr + res.stdout)


def test_check_passes_on_the_row_output_and_fails_on_the_stale_plan(tmp_path):
    p = plan(); _, o, _ = run_row(tmp_path, p); new = json.loads(o.read_text())
    bad, info = C.check(new, T, p)
    assert bad == [] and info["relay_sites_dropped"] == 2 and info["taps_equal"] is True
    bad, _ = C.check(p, T, p)
    assert any(b.startswith("(a)") for b in bad) and any(b.startswith("(b)") for b in bad)     # far seat; seat inside the vc box


def test_check_fails_when_a_tap_or_another_key_changed(tmp_path):
    p = plan(); _, o, _ = run_row(tmp_path, p); new = json.loads(o.read_text())
    n2 = copy.deepcopy(new); n2["partition_types"][T]["clock"]["taps"][0]["xy"] = [9, 9]
    assert any(b.startswith("(c)") for b in C.check(n2, T, p)[0])
    n3 = copy.deepcopy(new); n3["partition_types"][T]["relay_sites"]["u_new/q[0]"] = [1.0, 1.0]
    assert any("added or moved" in b for b in C.check(n3, T, p)[0])
    n4 = copy.deepcopy(new); n4["partition_types"]["other"]["clock"] = {"x": 1}
    assert any("differs from the reference outside" in b for b in C.check(n4, T, p)[0])
    n5 = copy.deepcopy(new); del n5["partition_types"][T]["relay_sites"]["u_other/q[0]"]
    assert any("outside the u_vwc bank was dropped" in b for b in C.check(n5, T, p)[0])


def test_check_cli_exit_codes(tmp_path):
    p = plan(); _, o, _ = run_row(tmp_path, p)
    ref = tmp_path / "in.json"
    ok = subprocess.run([sys.executable, "-I", str(CHK), str(o), T, "--ref", str(ref)], capture_output=True, text=True)
    assert ok.returncode == 0 and ok.stdout.strip().endswith("PASS")
    no = subprocess.run([sys.executable, "-I", str(CHK), str(ref), T, "--ref", str(ref)], capture_output=True, text=True)
    assert no.returncode == 1 and "FAIL (a)" in no.stdout
