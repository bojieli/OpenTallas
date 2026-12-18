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


def _store_view(name):
    """the re-formed view from the content-addressed store (not in git); skip where this host does not carry it"""
    row = json.loads((LO.DIR / "map.json").read_text())[name]
    assert row["external"]
    f = LO.store_dir() / row["sha256"] / name
    if not f.is_file():
        pytest.skip("store view not on this host")
    b = f.read_bytes()
    assert hashlib.sha256(b).hexdigest() == row["sha256"] and hashlib.md5(b).hexdigest() == row["md5"]
    return row, f.read_text()


@pytest.mark.parametrize("name,pin,base_rel", CASES)
def test_reformed_bksel_view_keeps_the_narrowed_clock_pin_and_is_gated_by_the_plan_view(name, pin, base_rel):
    row, text = _store_view(name)
    base = ROOT / base_rel
    if base.is_file():
        assert hashlib.sha256(base.read_bytes()).hexdigest() == row["base_sha256"]      # the gate is the PLAN view, as before
    if name == "dsdv_bksel_c.lef":                    # ck[0] is a 0.024-um on-track PORT rect, not the 0.048-um signed one
        x0, y0, x1, y1 = _m5_rect(text, pin)
        assert abs((x1 - x0) - 0.024) < 1e-9 and round(((x0 + x1) / 2 * 1000) % 12) == 0


DETAILED = [("dsdv_bksel_q.lef", ("M6", "M7"), ("M5",)), ("dsdv_bksel_c.lef", ("M6",), ("M4", "M5")), ("dsdv_gunit_l1f_bf.lef", ("M6",), ("M4", "M5"))]


@pytest.mark.parametrize("name,layers,exact_now", DETAILED)
def test_reformed_view_keeps_exact_upper_obs_and_blanket_m1_m3(name, layers, exact_now):
    """DSDV-PG 12-06 exact OBS above the M5 supply pins (PWR-PRECHECK) is kept (> 1000 rects, no blanket rect); M1-M3 stay one blanket rect each;
    the layers abstract_exact replaced on 12-18 (receipt layers, only the blanket-qualified ones) are exact now, not blanket"""
    _row, text = _store_view(name)
    for lay in layers:
        assert _obs_rects(text, lay) > 1000, lay
    for lay in ("M1", "M2", "M3"):
        assert _obs_rects(text, lay) == 1, lay
    for lay in exact_now:
        assert _obs_rects(text, lay) > 1, lay
