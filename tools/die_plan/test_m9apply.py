"""m9apply: the kit keeps signals off the die PG pads AND the clock-tap / reset pin pads; re-running adds nothing twice."""
import os, shutil, subprocess, sys
import pytest
from pathlib import Path
HERE = Path(__file__).resolve().parent

def make_kit(d):
    k = d / "kit"; (k / "run/results/asap7/x/base").mkdir(parents=True)
    (k / "config.mk").write_text("export DIE_AREA = 0 0 100 100\nexport CORE_AREA = 4 4 96 96\nexport MAX_ROUTING_LAYER = M8\n"
                                 "export PRE_GLOBAL_ROUTE_TCL = /work/pre.tcl\n")
    (k / "pre.tcl").write_text("puts pre\n")
    (k / "pdn.tcl").write_text("add_pdn_stripe -layer M7 -width 0.288 -spacing 0.096 -pitch 21.6 -offset 1.0\n")
    return k

def tool(d):
    t = d / "tool"; t.mkdir()
    for f in ("m9apply.py", "m9_tappads.tcl", "m9_bays.tcl"):
        shutil.copy(HERE / f, t / f)
    (t / "stack14.py").write_text("def m7_straps(pdn):\n    return (0.288, 0.096, 21.6, 1.0)\n"
                                  "def pad_rects(die, straps, x0, taps):\n    return [(1.0, 1.0, 1.288, 1.2)]\n")
    return t / "m9apply.py"

def run(t, k):
    return subprocess.run([sys.executable, "-I", str(t), str(k)], capture_output=True, text=True, check=True).stdout

def test_new_kit_has_both_pad_sets_once(tmp_path):
    k, t = make_kit(tmp_path), tool(tmp_path)
    run(t, k)
    m9 = (k / "m9stack.tcl").read_text()
    assert "via-stack pads" in m9 and m9.count("proc s81b_tap_obs") == 1 and "\ns81b_tap_obs\n" in m9
    assert m9.count("BAYS_M89 (") == 1 and m9.index("dbObstruction_destroy") < m9.index("BAYS_M89 (")   # bays go back after the wipe
    assert "export MAX_ROUTING_LAYER = M9" in (k / "config.mk").read_text()
    assert "present" in run(t, k)
    assert (k / "m9stack.tcl").read_text() == m9

def test_old_kit_gets_the_missing_pads_and_keeps_mtime(tmp_path):
    k, t = make_kit(tmp_path), tool(tmp_path)
    (k / "m9stack.tcl").write_text("puts old\n")
    os.utime(k / "m9stack.tcl", (1000, 1000))
    assert "added" in run(t, k)
    assert "proc s81b_tap_obs" in (k / "m9stack.tcl").read_text() and os.stat(k / "m9stack.tcl").st_mtime == 1000

def test_a_stack13_kit_is_skipped_loudly_and_left_byte_identical(tmp_path):
    """LAYER-DEFAULT review 5: stack13 already did the M9 step (config.mk / pdn.tcl / grt_pre_nonport.tcl): m9apply on top rewrites them and adds m9stack.tcl"""
    k, t = make_kit(tmp_path), tool(tmp_path)
    (k / "stack13_kit.json").write_text("{}")
    before = {p.name: p.read_bytes() for p in sorted(k.iterdir()) if p.is_file()}
    out = run(t, k)                                       # check=True: rc 0
    assert "SKIP" in out and "stack13" in out, out
    assert {p.name: p.read_bytes() for p in sorted(k.iterdir()) if p.is_file()} == before and not (k / "m9stack.tcl").exists()
    (k / "stack13_kit.json").unlink()
    run(t, k)                                             # a kit without it is still converted
    assert (k / "m9stack.tcl").exists()

@pytest.mark.parametrize("cap", ["M5", "M6", "M7", "M8"])
def test_a_stack13_cons_kit_with_a_low_cap_gets_only_the_cap_lifted(tmp_path, cap):
    """the one part of m9apply stack13 does not do: OT_CONS_SIGNAL_MAX below M9 on a stack13 kit (the leaf recipe's cons rows asked M9)"""
    import json
    k, t = make_kit(tmp_path), tool(tmp_path)
    (k / "stack13_kit.json").write_text("{}")
    (k / "config.mk").write_text((k / "config.mk").read_text().replace("M8", "M9") + "export OT_CONS_SIGNAL_MAX = %s\n" % cap)
    (k / "cons_kit.json").write_text(json.dumps({"signal_max_layer": {"signal_max": cap}}))
    (k / "stack_ceiling.json").write_text(json.dumps({"effective_signal_max": cap, "pending_m9apply": True}))
    pdn = (k / "pdn.tcl").read_bytes()
    out = run(t, k)
    assert "SKIP" in out and "OT_CONS_SIGNAL_MAX %s -> M9 lifted" % cap in out, out
    assert "export OT_CONS_SIGNAL_MAX = M9" in (k / "config.mk").read_text() and (k / "pdn.tcl").read_bytes() == pdn and not (k / "m9stack.tcl").exists()
    assert json.loads((k / "cons_kit.json").read_text())["signal_max_layer"]["signal_max"] == "M9"
    rec = json.loads((k / "stack_ceiling.json").read_text())
    assert rec["effective_signal_max"] == "M9" and rec["pending_m9apply"] is False
    assert "lifted" not in run(t, k)                                            # idempotent


def test_pin_name_rules_match_the_record_scan(tmp_path):
    tcl = (HERE / "m9_tappads.tcl").read_text()
    assert r"^(clk|ck)(_[tc]\d+)?(\[\d+\])?$" in tcl and r"(^|_)(a?rst|reset)(_?n)?(_|\[|$)|^rst_o" in tcl and '"M7"' in tcl


def test_a_stack13_cons_kit_already_at_m9_is_left_byte_identical(tmp_path):
    k, t = make_kit(tmp_path), tool(tmp_path)
    (k / "stack13_kit.json").write_text("{}")
    (k / "config.mk").write_text((k / "config.mk").read_text().replace("M8", "M9") + "export OT_CONS_SIGNAL_MAX = M9\n")
    before = {p.name: p.read_bytes() for p in sorted(k.iterdir()) if p.is_file()}
    out = run(t, k)
    assert "SKIP" in out and "lifted" not in out
    assert {p.name: p.read_bytes() for p in sorted(k.iterdir()) if p.is_file()} == before
