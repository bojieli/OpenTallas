import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import capc5r_ck_tap as CKT  # noqa: E402
import signoff  # noqa: E402

ROOT = HERE.parents[1]
D = ROOT / "physical/die_plan/s81/cores/capc5r_1ck"
SDC = D / "ot_s81sl_capc5r_1ck.sdc"


def record(kit, tt, ff, sha=None):
    """tt / ff: one number (all flops alike) or (earliest, latest)"""
    (kit / "die.rpt").write_text("die clock report\n")
    (kit / CKT.RECORD).write_text(json.dumps(dict(
        slice_flop_clock_minus_ck_pin_ps={c: dict(zip(("earliest", "latest"), v if isinstance(v, tuple) else (v, v)))
                                          for c, v in (("TT", tt), ("FF", ff))}, die_clock_report="die.rpt",
        die_clock_report_sha256=sha or hashlib.sha256((kit / "die.rpt").read_bytes()).hexdigest())))


def signed(kit, design):
    rec = dict(verdict="SIGNED", reasons=[], inputs=dict(design=design, kit=str(kit)))
    return signoff.capc5r_ck_tap_guard(rec)


def test_unbuilt_tap_is_not_signed(tmp_path):
    (tmp_path / "constraint.sdc").write_text(SDC.read_text())
    for design in ("ot_s81sl_capc5r_1ck", "ot_s81sl_capc5r"):      # the ECO database keeps the old name
        r = signed(tmp_path, design)
        assert r["verdict"] == "NOT SIGNED" and "NOT BUILT" in r["reasons"][0]


def test_tap_value_decides(tmp_path):
    record(tmp_path, 490.0, 389.5)
    assert signed(tmp_path, "ot_s81sl_capc5r_1ck")["verdict"] == "SIGNED"
    # 310 / 249.5 = the old five-clock rt clock: the unbuilt case the raised vclk would hide
    for tt, ff in ((310.0, 249.5), (418.0, 389.5), (490.0, 276.0), (982.0, 389.5), ((490.0, 982.0), 389.5), (float("nan"), 389.5)):
        record(tmp_path, tt, ff)
        assert signed(tmp_path, "ot_s81sl_capc5r_1ck")["verdict"] == "NOT SIGNED", (tt, ff)
    record(tmp_path, 490.0, 389.5, sha="0" * 64)
    assert CKT.check(tmp_path)["verdict"] == "FAIL"


def test_no_clock_earlier_than_the_listed_delays_assume(tmp_path):
    # the listed delays are the worst pin of each bus at NOMINAL; a flop 1 ps earlier would already miss hold
    import csv
    j = json.loads((D / "slice_obligations.json").read_text())
    rows = list(csv.DictReader((D / "pin_hold_win.tsv").open(), delimiter="\t"))
    for bus, need in j["input_min_delay_to_add_ps"].items():
        if bus == "comment":
            continue
        for c in ("TT", "FF"):
            worst = max(0.0, -min(float(r[c + "_hold"]) for r in rows if r["port"].split("[")[0] == bus))
            assert abs(worst - need[c]) < 0.06, (bus, c)
    for tt, ff in ((489.0, 389.5), (490.0, 388.5), (418.5, 276.2), ((489.0, 600.0), 389.5), (490.0, (388.5, 500.0))):
        record(tmp_path, tt, ff)
        assert CKT.check(tmp_path)["verdict"] == "FAIL", (tt, ff)
    record(tmp_path, (490.0, 600.0), (389.5, 500.0))
    assert CKT.check(tmp_path)["verdict"] == "PASS"


def test_other_blocks_untouched(tmp_path):
    (tmp_path / "constraint.sdc").write_text("create_clock -name clk -period 833 [get_ports {ck_rt}]\n")
    for design in ("ot_s81sl_capc5r", "ot_s81sl_cap_rt"):
        assert signed(tmp_path, design) == dict(verdict="SIGNED", reasons=[], inputs=dict(design=design, kit=str(tmp_path)))


def test_evaluate_calls_the_guard():
    src = (HERE / "signoff.py").read_text()
    assert "\n    capc5r_ck_tap_guard(rec)\n" in src


def test_numbers_match_the_obligations_and_sdc_is_generated():
    j = json.loads((D / "slice_obligations.json").read_text())[CKT.KEY]
    assert {c: j[c] for c in ("TT", "FF")} == CKT.NOMINAL
    assert "may_be_short_by" not in j and j["may_be_over_by"] == CKT.OVER_BY
    subprocess.run([sys.executable, "-I", str(ROOT / "tools/s81_slice/cap_end/capc5r_1ck_sdc.py"), "--check"], check=True)
