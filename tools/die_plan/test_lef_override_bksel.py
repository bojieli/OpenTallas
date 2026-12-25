"""S81-BKSEL-R6 11-21 (DRT-0073 on bk_sel__t2: dsdv_bksel_c ck[0] / dsdv_bksel_q ck, the only 0.048-um M5 pins of the signed views,
no access point under the blanket OBS).  The corrections narrow only that PORT rect to the 0.024-um on-track centre of the same metal."""
import hashlib
import json
import re
from pathlib import Path

import pytest

import lef_override as LO

ROOT = Path(__file__).resolve().parents[2]
CASES = [("dsdv_bksel_c.lef", "ck[0]", "physical/die_plan/s81/cores/views/bksel_c_qrx_1117/dsdv_bksel_c/dsdv_bksel_c.lef"),
         ("dsdv_bksel_q.lef", "ck", "physical/die_plan/s81/cores/views/bksel_eco3_1117/dsdv_bksel_q/dsdv_bksel_q.lef")]


def _head(text):
    return text[:text.index("\n  OBS\n")]


def _obs_rects(text, layer):
    m = re.search(r"\n  OBS\n(.*?)\n  END\n", text, re.S)
    b = re.search(r"LAYER " + layer + r" ;\n((?:\s*RECT [^;]+;\n?)+)", m.group(1))
    return len(re.findall(r"RECT", b.group(1))) if b else 0


def _m5_rect(text, pin):
    m = re.search(r"  PIN " + re.escape(pin) + r"\n.*?LAYER M5 ;\n\s*RECT\s+([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ;", text, re.S)
    assert m, pin
    return tuple(map(float, m.groups()))


@pytest.mark.parametrize("name,pin,base_rel", CASES)
def test_corrected_bksel_lef_matches_map_and_narrows_only_the_clock_pin(name, pin, base_rel):
    new = LO.DIR / name
    row = json.loads((LO.DIR / "map.json").read_text())[name]
    b = new.read_bytes()
    assert hashlib.sha256(b).hexdigest() == row["sha256"] and hashlib.md5(b).hexdigest() == row["md5"]
    x0, y0, x1, y1 = _m5_rect(new.read_text(), pin)
    assert abs((x1 - x0) - 0.024) < 1e-9
    assert round(((x0 + x1) / 2 * 1000) % 12) == 0     # centre on the 0.024-um half-pitch grid of the 0.048 M5 tracks
    base = ROOT / base_rel
    if not base.is_file():
        pytest.skip("plan view not in this checkout")
    assert hashlib.sha256(base.read_bytes()).hexdigest() == row["base_sha256"]
    # DSDV-PG 12-06: the row also replaces the blanket upper-layer OBS by the exact metal of the signed routed ODB (PWR-PRECHECK
    # UNPOWERED: M5 supply pins sealed under one M6 / M7 OBS rect); everything before the OBS section still differs by one line
    old, cur = _head(base.read_text()).splitlines(), _head(new.read_text()).splitlines()
    assert len(old) == len(cur)
    diff = [(a, c) for a, c in zip(old, cur) if a != c]
    assert len(diff) == 1                               # only the clock PORT rect changed outside the OBS section
    ox0, oy0, ox1, oy1 = _m5_rect(base.read_text(), pin)
    assert abs((ox1 - ox0) - 0.048) < 1e-9 and (oy0, oy1) == (y0, y1)
    assert ox0 < x0 < x1 < ox1                          # a subset of the signed metal


DETAILED = [("dsdv_bksel_q.lef", ("M6", "M7"), "physical/die_plan/s81/cores/views/bksel_eco3_1117/dsdv_bksel_q/dsdv_bksel_q.lef"),
            ("dsdv_bksel_c.lef", ("M6",), "physical/die_plan/s81/cores/views/bksel_c_qrx_1117/dsdv_bksel_c/dsdv_bksel_c.lef"),
            ("dsdv_gunit_l1f_bf.lef", ("M6",), "physical/die_plan/s81/cores/views/dsdv_gunit_l1f_bf_signed_1116/dsdv_gunit_l1f_bf.lef")]


@pytest.mark.parametrize("name,layers,base_rel", DETAILED)
def test_detailed_upper_layer_obs_rows_keep_pins_and_lower_obs(name, layers, base_rel):
    """DSDV-PG 12-06 (bk_sel__t2 / gunit__t1 PWR-PRECHECK UNPOWERED): exact OBS on the layers above the M5 supply pins, from the
    signed routed ODB; the receipt names the base, the map row the shipped file."""
    new = LO.DIR / name
    row = json.loads((LO.DIR / "map.json").read_text())[name]
    rec = json.loads((LO.DIR / name.replace(".lef", ".splice.json")).read_text())
    assert hashlib.sha256(new.read_bytes()).hexdigest() == row["sha256"] and hashlib.md5(new.read_bytes()).hexdigest() == row["md5"]
    assert rec["base_sha256"] == row["base_sha256"] and rec["check_ok"] and rec["detail_pins_equal_base"]
    assert tuple(rec["layers_detailed"]) == layers
    text = new.read_text()
    for lay in layers:
        assert _obs_rects(text, lay) == rec["rects"][lay] > 1000          # no blanket rect left, and enough rects for pg_macro_jog
    for lay in ("M1", "M2", "M3", "M4", "M5"):
        assert _obs_rects(text, lay) == 1                                  # lower layers stay blanket
    base = ROOT / base_rel
    if not base.is_file():
        pytest.skip("plan view not in this checkout")
    assert hashlib.sha256(base.read_bytes()).hexdigest() == row["base_sha256"]
    old, cur = _head(base.read_text()).splitlines(), _head(text).splitlines()
    assert len(old) == len(cur) and sum(a != c for a, c in zip(old, cur)) <= 1     # at most the earlier clock-pin narrowing
    for lay in ("M1", "M2", "M3", "M4", "M5"):
        b = re.search(r"\n  OBS\n(.*?)\n  END\n", base.read_text(), re.S).group(1)
        c = re.search(r"\n  OBS\n(.*?)\n  END\n", text, re.S).group(1)
        pat = r"LAYER " + lay + r" ;\n\s*RECT [^;]+;"
        assert re.search(pat, b).group(0).split() == re.search(pat, c).group(0).split()
