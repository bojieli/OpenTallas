"""stack13 ("ASAP7 + 4 added layers", OWNER 12-08): definition, kit patch, and the negative checks.  No OpenROAD.
    python3 -m pytest -q tools/die_plan/test_stack13.py"""
import hashlib
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import signoff as SO  # noqa: E402
import stack13 as S  # noqa: E402

F = S.FILES


def test_committed_files():
    man = json.loads((F / "stack13.json").read_text())
    for n, sha in man["sha256"].items():
        assert hashlib.sha256((F / n).read_bytes()).hexdigest() == sha, n
    lef = (F / "stack13.lef").read_text()
    routing = re.findall(r"(?m)^LAYER (\S+)\n  TYPE ROUTING ;\n  DIRECTION (\w)", lef)
    assert [n for n, _ in routing] == ["M%d" % i for i in range(1, 14)] + ["Pad"]
    d = dict(routing)
    assert [d["M%d" % i] for i in range(10, 14)] == ["H", "V", "H", "V"]
    for n in ("M10", "M11"):
        b = re.search(r"LAYER %s\n.*?END %s\n" % (n, n), lef, re.S)[0]
        assert " PITCH 0.124 0.124 ;" in b and " WIDTH 0.062 ;" in b and "0.08" not in b and " 0.04 " not in b, b
    for n in ("M12", "M13"):
        assert " PITCH 0.72 0.72 ;" in re.search(r"LAYER %s\n.*?END %s\n" % (n, n), lef, re.S)[0]
    rcx = (F / "stack13.rcx.rules").read_text()
    assert "LayerCount 14\n" in rcx and rcx.count("DIST count") == rcx.count("END DIST\n")
    assert "Metal 10 RESOVER\nWIDTH Table 1 entries:  0.062" in rcx
    drc = (F / "stack13.lydrc").read_text()
    assert "m10.width(62.nm)" in drc and '"V10.S.1"' in drc


PDN = "add_pdn_stripe -grid {top} -layer {M7} -width {0.288} -spacing {0.096} -pitch {8.64} -offset {8.448}\n"
OLD80 = "make_tracks M12 -x_offset 0.04 -x_pitch 0.08 -y_offset 0.04 -y_pitch 0.08\nmake_tracks M10 -x_offset 0.04 -x_pitch 0.08 -y_offset 0.04 -y_pitch 0.08\n"


def make_kit(tmp_path):
    k = tmp_path / "kit"
    k.mkdir()
    (k / "config.mk").write_text("export MAX_ROUTING_LAYER = M12\noverride export TECH_LEF = /work/stack14.lef\n")
    (k / "pdn.tcl").write_text(PDN)
    (k / "make_tracks.tcl").write_text(OLD80 + "make_tracks M9 -x_offset 0.04 -x_pitch 0.08 -y_offset 0.04 -y_pitch 0.08\n")
    (k / "setRC_rcx.tcl").write_text("set_layer_rc -layer M9 -resistance 1 -capacitance 1\n")
    (k / "stack14_kit.json").write_text("{}")
    (k / "plan_pins.json").write_text(json.dumps({"pins": [{"name": "arst_n", "x": 5.0, "y": 6.0}]}))
    return k


def test_patch_default_is_m9_and_removes_every_80nm_fine_layer(tmp_path):
    k = make_kit(tmp_path)
    r = S.patch(k, [(10.0, 20.0)])
    cfg, tr = (k / "config.mk").read_text(), (k / "make_tracks.tcl").read_text()
    assert r["max_routing_layer"] == "M9" and "MAX_ROUTING_LAYER = M9" in cfg and "stack14" not in cfg
    assert "TECH_LEF = /work/stack13.lef" in cfg and "make_tracks M10 -x_offset 0.062 -x_pitch 0.124" in tr
    assert not re.search(r"make_tracks M1[01] .*0\.08", tr) and tr.count("make_tracks M12 ") == 1
    assert (k / "stack13_kit.json").is_file() and not (k / "stack14_kit.json").exists()
    pdn = (k / "pdn.tcl").read_text()
    assert "{M8 M9}" in pdn and "M12" not in pdn.split("STACK13 BEGIN")[1]
    S.patch(k, [(10.0, 20.0)], max_layer="M11")
    assert "{M8 M9 M10 M11}" in (k / "pdn.tcl").read_text()


def test_no_block_signal_on_m12(tmp_path):
    with pytest.raises(ValueError, match="M12 or above"):
        S.patch(make_kit(tmp_path), [(1.0, 1.0)], max_layer="M12")


def test_negative_check_catches_80nm_tracks_and_the_old_tech(tmp_path):
    k = make_kit(tmp_path)
    S.patch(k, [(1.0, 1.0)])
    (k / "make_tracks.tcl").write_text((k / "make_tracks.tcl").read_text() + OLD80.split("\n")[1] + "\n")
    with pytest.raises(ValueError, match="superseded M10 / M11"):
        S.check_no_fine_80nm(k)
    S.patch(k, [(1.0, 1.0)])
    (k / "config.mk").write_text((k / "config.mk").read_text() + "override export TECH_LEF = /work/stack14.lef\n")
    with pytest.raises(ValueError, match="TECH_LEF"):
        S.check_no_fine_80nm(k)


def scan(wl, pitch):
    return dict(shapes=10, shorts=0, short_pairs=0, per_layer={}, sites=[], stats=dict(wired=5, wire_layers=wl, tech_pitch_nm=pitch))


def test_record_scan_refuses_m12_signal_and_80nm_wire():
    new, old = {"M10": 124, "M11": 124}, {"M10": 80, "M11": 80}
    assert SO.short_scan_result(scan({"M9": 3, "M11": 2}, new), 0)["verdict"] == "PASS"
    assert SO.short_scan_result(scan({"M12": 1}, new), 0)["verdict"] == "FAIL"
    r = SO.short_scan_result(scan({"M10": 1}, old), 0)
    assert r["verdict"] == "FAIL" and "superseded" in r["reason"]
    assert SO.short_scan_result(scan({"M9": 1}, old), 0)["verdict"] == "PASS"       # an old build using <= M9 stays valid
