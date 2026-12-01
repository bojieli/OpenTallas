"""TOOL-PROTO: rc_calib.py per-layer fit / layer mix / merge / estimate (unit + mutation tests)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rc_calib  # noqa: E402


def wire():
    # short nets on M2/M3, long nets mostly on M6/M7
    w = {}
    for i in range(50):
        w["s%d" % i] = ("SIGNAL", {"M2": 10.0, "M3": 5.0, "V@M1": 2, "V@M2": 2})
    for i in range(10):
        w["l%d" % i] = ("SIGNAL", {"M2": 20.0, "M6": 400.0, "M7": 380.0, "V@M1": 2, "V@M5": 4, "V@M6": 2})
    w["c0"] = ("CLOCK", {"M4": 100.0, "M5": 100.0})
    return w


def test_layer_mix_bins_and_fracs():
    m = rc_calib.layer_mix(wire())
    assert m["0-20"]["nets"] == 50 and m["0-20"]["frac"] == {"M2": 0.6667, "M3": 0.3333}
    assert m["800-1600"]["nets"] == 10 and abs(m["800-1600"]["frac"]["M6"] - 400 / 800) < 1e-3
    assert "c0" not in str(m)  # CLOCK excluded from the SIGNAL mix


def test_effective_rc_uses_mix():
    m = rc_calib.layer_mix(wire())
    R = {"M2": 29.7, "M3": 31.3, "M6": 11.9, "M7": 12.5}
    C = {"M2": 0.18, "M3": 0.13, "M6": 0.2, "M7": 0.18}
    e = rc_calib.effective_rc(m, R, C)
    assert e["0-20"]["r_ohm_um"] > 29 and e["800-1600"]["r_ohm_um"] < 13
    e2 = rc_calib.effective_rc(m, R, C, via_r=17.2)
    assert e2["0-20"]["r_ohm_um"] > e["0-20"]["r_ohm_um"]


def test_clean_fit_rejects_insane_values():
    R, C = rc_calib._clean_fit({"R_ohm_per_um": {"M2": 30.0, "M9": 1e6}, "C_fF_per_um": {"M2": 0.2, "M9": -1.0}}, ["M2", "M9"])
    assert R["M2"] == 30.0 and C["M2"] == 0.2
    assert R["M9"] == rc_calib.STOCK_LAYER["M9"][0] * 1e3 and C["M9"] == rc_calib.STOCK_LAYER["M9"][1]


def fitrec(n=1000):
    m = rc_calib.layer_mix(wire())
    R = {"M2": 29.7, "M3": 31.3, "M4": 18.0, "M5": 19.0, "M6": 11.9, "M7": 12.5}
    C = {"M2": 0.18, "M3": 0.13, "M4": 0.2, "M5": 0.17, "M6": 0.2, "M7": 0.18}
    return {"kit": "/x/runs/s81/kit-wave/s81/p/items/t/gen/t", "fit_signal": {"C_fit": {"n": n}},
            "unit_signal": {"R_ohm_um": R, "C_ff_um": C}, "mix_signal": m, "eff_signal": rc_calib.effective_rc(m, R, C)}


def test_merge_and_estimate_layer_aware():
    t = rc_calib.merge_fits([("s81", fitrec()), ("s81", fitrec(3000))])
    d = t["s81"]
    assert d["n_kits"] == 2
    # routed-length weighted placement value sits between the M6/M7 and M2/M3 unit R: long nets dominate the length
    assert 11.9 < d["wire_rc_signal"]["R_ohm_um"] < 28.8
    short = rc_calib.estimate(t, "s81", 15.0)
    long_ = rc_calib.estimate(t, "s81", 1000.0)
    assert short["bin"] == "0-20" and long_["bin"] == "800-1600"
    assert long_["r_ohm_um"] < short["r_ohm_um"]
    # Elmore 0.5 r c L^2 (ohm*fF = 1e-3 ps)
    assert abs(long_["elmore_ps"] - 1e-3 * 0.5 * long_["r_ohm_um"] * long_["c_ff_um"] * 1e6) < 0.02


def test_emit_proto_tcl_units():
    t = rc_calib.merge_fits([("s81", fitrec())])["s81"]
    tcl = rc_calib.emit_proto_tcl("s81", t)
    ln = [l for l in tcl.splitlines() if l.startswith("set_layer_rc -layer M6")][0]
    # kOhm/um in set_layer_rc (setRC.tcl units): 11.9 Ohm/um -> 1.19E-02
    assert "1.19000E-02" in ln and "2.00000E-01" in ln
    assert "set_wire_rc -signal" in tcl


def test_main_merge_cli(tmp_path):
    p = tmp_path / "f.json"
    p.write_text(json.dumps(fitrec()))
    out = tmp_path / "t.json"
    rc_calib.main(["merge", "--fits", str(p), "--out", str(out), "--tcl-dir", str(tmp_path)])
    d = json.loads(out.read_text())
    assert "s81" in d["dies"] and (tmp_path / "setRC_proto_s81.tcl").exists()
