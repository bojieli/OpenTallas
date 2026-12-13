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
    assert "4.464 29.365 15.96 30.899" not in new and "29.365" not in new
    assert new.count("15.108") == 2 and "RECT 15.108 30.000 15.156 30.480" in new      # the false rectangle is cut back to the real stub (as BFTILE clk_c5)
    assert "RECT 1 1 2 2" in new and "OBS" in new                     # other pins and OBS untouched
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
