"""S81-COL-LANE 12-13: the kit LEF of ot_s81_cfg7_seq_bfp advertises a second clk[0] M5 port (RECT 4.464 29.365 15.96 30.899) over the
macro's own VDD / VSS stripes that the signed child does not have (an open clock when the router lands on it).  clock_pin_reconcile
(clock_pin_access.py Rule A, pins file physical/die_plan/s81/clock_pin_access/ot_s81_cfg7_seq_bfp.pins.json) removes it at kit generation;
shapes copied from COL-CREDIT cfg7_lef_fix.py."""
import hashlib
import json
from pathlib import Path

import pytest

import clock_pin_access as C
import rows_s81_col_bftgeneric as R

MASTER = "ot_s81_cfg7_seq_bfp"
PINS = Path(__file__).resolve().parents[2] / R.PINS[MASTER]
STUB = "        RECT  15.108 30 15.156 30.48 ;\n"
BIG = "        RECT  4.464 29.365 15.96 30.899 ;\n"


def lef(ports):
    body = "".join("    PORT\n      LAYER M5 ;\n%s    END\n" % p for p in ports)
    return ("MACRO %s\n  PIN clk[0]\n    DIRECTION INPUT ;\n    USE SIGNAL ;\n%s  END clk[0]\n  PIN rst_n\n    PORT\n      LAYER M5 ;\n"
            "        RECT 1 1 2 2 ;\n    END\n  END rst_n\n  OBS\n    LAYER M1 ;\n      RECT 0 0 1 1 ;\n  END\nEND %s\n" % (MASTER, body, MASTER))


def stage(tmp_path, text):
    kd = tmp_path / "kit"
    (kd / "macros").mkdir(parents=True)
    (kd / "macros" / (MASTER + ".lef")).write_text(text)
    return kd, kd / "macros" / (MASTER + ".lef")


def test_pins_file_is_the_real_48_by_480_stub():
    assert json.loads(PINS.read_text())["clk[0]"]["pin"] == [["M5", 15108, 30000, 15156, 30480]]


def test_false_second_port_is_removed(tmp_path):
    kd, f = stage(tmp_path, lef([STUB, BIG]))
    rows = C.stage_kit(kd, {MASTER: PINS})
    new = f.read_text()
    pin_part, obs_part = new.split("  OBS\n")
    assert "29.365" not in pin_part                                  # the false rectangle is gone from the pin
    assert pin_part.count("15.108") == 2 and "RECT 15.108 30.000 15.156 30.480" in pin_part   # cut back to the real stub (as BFTILE clk_c5)
    assert "RECT 1 1 2 2" in pin_part and "RECT 0 0 1 1" in obs_part  # other pins and the existing OBS untouched
    # S81-NOMOVER 12-16: the cut-off area stays metal the child's own net1454 runs under: emitted as M5 OBS, as in the counted view 020d5e14
    assert "    LAYER M5 ;\n      RECT 4.464 29.365 15.96 30.899 ;\n" in obs_part and obs_part.count("4.464 29.365") == 1
    assert rows[0]["pins"]["clk[0]"] == dict(kept=1, cut=1, removed=0)
    assert rows[0]["lef_sha256_before"] != rows[0]["lef_sha256_after"]
    r2 = C.stage_kit(kd, {MASTER: PINS})                              # idempotent
    assert r2[0]["lef_sha256_before"] == r2[0]["lef_sha256_after"] == rows[0]["lef_sha256_after"]


def test_clean_lef_is_unchanged(tmp_path):
    clean = lef([STUB])
    kd, f = stage(tmp_path, clean)
    rows = C.stage_kit(kd, {MASTER: PINS})
    assert f.read_text() == clean
    assert rows[0]["lef_sha256_before"] == rows[0]["lef_sha256_after"] == hashlib.sha256(f.read_bytes()).hexdigest()
    assert rows[0]["pins"]["clk[0]"] == dict(kept=1, cut=0, removed=0)


def test_negative_control_lef_that_is_neither_is_refused_and_left_alone(tmp_path):
    other = "        RECT  30 40 31 41 ;\n"                            # a clk[0] whose only port touches no real shape
    kd, f = stage(tmp_path, lef([other]))
    before = f.read_bytes()
    with pytest.raises(ValueError, match="no geometry left"):
        C.stage_kit(kd, {MASTER: PINS})
    assert f.read_bytes() == before
    kd2, f2 = stage(tmp_path / "b", "MACRO %s\nEND %s\n" % (MASTER, MASTER))          # no clk[0] pin at all
    with pytest.raises(ValueError, match="no PIN clk"):
        C.stage_kit(kd2, {MASTER: PINS})


def test_row_script_marks_every_column_type_that_binds_the_master_and_nothing_else():
    hc = lambda *m: [dict(inst="u%d" % i, module=x) for i, x in enumerate(m)]   # noqa: E731
    plan = {"partition_types": {"col_a": {"hard_cores": hc(MASTER)}, "col_b": {"hard_cores": hc(MASTER, "ot_v41_bf_col3_c")},
                                "col_c": {"hard_cores": hc("ot_rom_4096x72_m8")}, "kv_x": {"hard_cores": hc(MASTER)}}}
    R.apply(plan)
    t = plan["partition_types"]
    assert t["col_a"]["clock_pin_reconcile"] == t["col_b"]["clock_pin_reconcile"] == {MASTER: R.PINS[MASTER]}
    assert "clock_pin_reconcile" not in t["col_c"] and "clock_pin_reconcile" not in t["kv_x"]


def test_removed_port_is_also_emitted_as_obs_and_obs_is_created_when_absent(tmp_path):
    no_obs = lef([STUB, BIG]).replace("  OBS\n    LAYER M1 ;\n      RECT 0 0 1 1 ;\n  END\n", "")
    assert "OBS" not in no_obs
    kd, f = stage(tmp_path, no_obs)
    C.stage_kit(kd, {MASTER: PINS})
    new = f.read_text()
    assert new.count("4.464 29.365 15.96 30.899") == 1 and "  OBS\n    LAYER M5 ;" in new and new.rstrip().endswith("END %s" % MASTER)
    far = "        RECT  4.464 29.365 15.96 30.899 ;\n"                      # a port that touches no real shape is removed -> OBS too
    text = lef([STUB]).replace("    END\n  END clk[0]", "    END\n    PORT\n      LAYER M5 ;\n%s    END\n  END clk[0]" % far)
    kd2, f2 = stage(tmp_path / "c", text)
    rows = C.stage_kit(kd2, {MASTER: PINS})
    n2 = f2.read_text()
    assert rows[0]["pins"]["clk[0]"]["removed"] + rows[0]["pins"]["clk[0]"]["cut"] == 1
    assert n2.count("4.464 29.365 15.96 30.899") == 1 and n2.index("29.365") > n2.index("OBS")
    r2 = C.stage_kit(kd2, {MASTER: PINS})                                    # idempotent: no second OBS rect
    assert f2.read_text() == n2 and r2[0]["lef_sha256_before"] == r2[0]["lef_sha256_after"]


def test_obs_goes_into_the_pins_own_macro_even_with_other_macros_and_end_library(tmp_path):
    other = "MACRO other_m\n  OBS\n    LAYER M1 ;\n      RECT 0 0 1 1 ;\n  END\nEND other_m\n"
    no_obs = lef([STUB, BIG]).replace("  OBS\n    LAYER M1 ;\n      RECT 0 0 1 1 ;\n  END\n", "")
    kd, f = stage(tmp_path, other + no_obs + "END LIBRARY\n")
    C.stage_kit(kd, {MASTER: PINS})
    new = f.read_text()
    mine = new[new.index("MACRO " + MASTER):new.index("END " + MASTER)]
    assert "LAYER M5 ;\n      RECT 4.464 29.365 15.96 30.899 ;" in mine and new.count("4.464 29.365") == 1
    assert new.rstrip().endswith("END LIBRARY") and new[new.index("MACRO other_m"):new.index("END other_m")].count("RECT") == 1
