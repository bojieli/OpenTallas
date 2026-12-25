"""check_x_after_go on the committed native-S8 component lowering, plus an injected late x write."""
import copy
import json
from pathlib import Path

import pytest

import check_x_after_go as C

ROOT = Path(__file__).resolve().parents[2]
LOW = ROOT / 'results/rtl/qc_xhead_native_1116/lowered_candidate.json'
RDBANK = [2, 3, 4, 5]                      # chain slices dvs_W3 .. dvs_W0 (the slw_hc1 types of row B)


def low():
    if not LOW.exists():
        pytest.skip('committed lowering not in this (sparse) checkout')
    return json.loads(LOW.read_text())


def test_programme_has_x_after_go_on_down_slice0():
    bad = C.check(low())
    assert [(v['matvec'], v['slice'], v['go_minus_last_x']) for v in bad] == [('down', 0, -2)]


def test_rdbank_slices_clean():
    assert C.check(low(), RDBANK, 1) == []


def test_injected_late_write_is_caught():
    d = copy.deepcopy(low())
    c = next(x for x in d['consumers'] if x['matvec'] == 'gu')
    go_tap = c['go_w5'] + d['hr_arrival'][3] + 1
    late = go_tap + 1 - c['last_xt']['3']
    c['last_xt']['3'] += late              # one x word one edge after the go at slice 3
    c['slack_go']['3'] -= late
    assert [(v['kind'], v['matvec'], v['slice']) for v in C.check(d, RDBANK)] == [('after', 'gu', 3)]


def test_zero_slack_is_caught_for_rdbank():
    d = low()
    c = next(x for x in d['consumers'] if x['matvec'] == 'down')
    c['slack_go']['2'] = 0
    assert [(v['kind'], v['slice']) for v in C.check(d, RDBANK, 1)] == [('slack', 2)]
