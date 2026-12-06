"""GRT-0042 (HEAD-DECKFIX2 12-06): every START boundary port of grt/route.v (pst_*, wr_*__rst_start_raw_*) gets a place_pin."""
import inspect
import re
import sys
import types
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as D  # noqa: E402


def fake_plan(W=9000.0, H=6000.0):
    return types.SimpleNamespace(
        W=W, H=H, layer_budget={"die_layers": ["M8", "M9"]},
        layers={"M8": {"dir": "V", "offset_um": 0.04, "pitch_um": 0.08}, "M9": {"dir": "H", "offset_um": 0.04, "pitch_um": 0.08}},
        die={"pg": {"grid": [{"layer": "M8", "pitch_um": 17.28, "offset_um": 4.0, "width_um": 0.288, "nets": ["VDD", "VSS"]}]}})


def names(n=1485):
    return [f"pst_t{i}" for i in range(n // 2)] + [f"wr_x{i}__rst_start_raw_{i % 8}" for i in range(n - n // 2)]


def test_every_provisional_port_gets_one_distinct_pin_site():
    P, ns = fake_plan(), names()
    lines = D.provisional_pin_lines(P, ns)
    assert len(lines) == len(ns) == 1485
    seen, sites = set(), set()
    for ln in lines:
        m = re.fullmatch(r"place_pin -pin_name \{(\S+)\} -layer (M\d) -location \{([\d.]+) ([\d.]+)\} -pin_size \{0.32 0.04\}", ln)
        assert m, ln
        seen.add(m.group(1))
        site = (m.group(3), m.group(4))
        assert site not in sites
        sites.add(site)
        assert 0 < float(m.group(3)) < P.W and 0 < float(m.group(4)) < P.H
    assert seen == set(ns)


def test_no_ports_no_lines_and_a_block_that_cannot_fit_is_refused():
    assert D.provisional_pin_lines(fake_plan(), None) == [] and D.provisional_pin_lines(fake_plan(), []) == []
    with pytest.raises(SystemExit):
        D.provisional_pin_lines(fake_plan(W=100.0, H=60.0), names(5000))


def test_grt_script_and_kit_route_the_provisional_names_to_the_placement():
    src = inspect.getsource(D.grt_tcl)
    assert "provisional_pin_lines(P, boundary_ports)" in src and "boundary_ports=None" in src
    assert "boundary_ports=landing['provisional'] if landing else None" in inspect.getsource(D.write_kit)
