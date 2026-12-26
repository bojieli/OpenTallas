"""V port ages come from the landed count; an image that was made for another die is refused."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_boot_v36 as B  # noqa: E402

LANES = [106, 106, 104, 104, 104, 82, 82]
IMAGE = "// die stages {'CS_TXS': 7, " + ', '.join(f"'{k}': {n}" for k, n in zip(B.K_STAGES, LANES)) + '}\n'


def member(asb, bnd):
    return dict(asb=asb, bnd=bnd, lane='L1', src='a', src_port='b', sink='c', sink_port='d')


@pytest.mark.parametrize('key, table, asb, bnd', [('pvrq_ES_2', 40, 41, 107), ('O_ES_2', 45, 48, 103), ('O_WS_3', 19, 23, 41)])
def test_v_port_age_is_the_landed_count(key, table, asb, bnd):
    v, r = B.bound_value(table, [member(asb, bnd)], key)
    assert v == bnd and r['cls'] == 'LANDED'


def test_other_paths_keep_the_segment_rule():
    assert B.bound_value(12, [member(40, 108)], 'ks_acal_WN')[0] == 80


def test_matching_image_passes():
    assert B.image_fits_die(IMAGE, LANES, 48, 48) == []


@pytest.mark.parametrize('lane', range(7))
def test_each_lane_is_compared(lane):
    die = [n + (i == lane) for i, n in enumerate(LANES)]
    bad = B.image_fits_die(IMAGE, die, 48, 48)
    assert len(bad) == 1 and bad[0].startswith(B.K_STAGES[lane])


def test_wrong_hxk_and_missing_stages_are_named():
    assert 'D_QK would be -33 off' in B.image_fits_die(IMAGE, LANES, 48, 15)[0]
    assert B.image_fits_die('no stages', LANES, 48, 48)


def test_image_of_record_needs_the_die():
    import argparse
    with pytest.raises(ValueError, match='--groups and --hxk'):
        B.check_image(argparse.Namespace(groups=None, hxk=48))
