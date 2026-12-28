import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import bound_boot as BB  # noqa: E402
import pipeline_boot as PB  # noqa: E402
import reset_after_fault as R  # noqa: E402

OK = dict(host_hold_clocks=64, root_counter_clocks=2047, clock_running=True)


def test_contract_value():
    assert json.loads(R.CONTRACT.read_text())['min_low_clocks_at_root'] == 2047


@pytest.mark.parametrize('host,root', [(64, 2047), (2047, 0), (1, 2046), (5000, 0)])
def test_long_enough(host, root):
    assert R.check(dict(OK, host_hold_clocks=host, root_counter_clocks=root))['low_clocks_at_root'] == host + root


@pytest.mark.parametrize('host,root', [(2046, 0), (1, 2045), (64, 1023), (64, 0)])
def test_too_short(host, root):
    with pytest.raises(ValueError, match='contract needs 2047'):
        R.check(dict(OK, host_hold_clocks=host, root_counter_clocks=root))


@pytest.mark.parametrize('bad,match', [
    (None, 'missing'), ({}, 'host_hold_clocks'), (dict(OK, host_hold_clocks='64'), 'host_hold_clocks'),
    (dict(OK, host_hold_clocks=0), 'no reset'), (dict(OK, host_hold_clocks=5000, root_counter_clocks=-1), 'root_counter_clocks'), (dict(OK, root_counter_clocks=True), 'root_counter_clocks'),
    ({k: v for k, v in OK.items() if k != 'root_counter_clocks'}, 'root_counter_clocks'),
    (dict(OK, clock_running=False), 'clock_running'), ({k: v for k, v in OK.items() if k != 'clock_running'}, 'clock_running')])
def test_missing_or_wrong(bad, match):
    with pytest.raises(ValueError, match=match):
        R.check(bad)


CAL = dict(pipeline_graph=dict(positions=6, stages=[]), checker=dict(result='PASS', source_sha256='x'), mode='mtp',
           job_contexts=1, slots=[])
BOOK = dict(tp_ranks=[0, 1, 2, 3], jobs=[])


def test_pipeline_boot_refuses(tmp_path):
    for n, hold in enumerate((None, dict(OK, root_counter_clocks=1023))):
        book = copy.deepcopy(BOOK)
        if hold:
            book['reset_after_fault'] = hold
        with pytest.raises(ValueError, match='missing|contract needs 2047'):
            PB.compile_pipeline(CAL, book, tmp_path, tmp_path / f'o{n}')
        assert not (tmp_path / f'o{n}').exists()


def test_pipeline_boot_records(tmp_path):
    PB.compile_pipeline(CAL, dict(BOOK, reset_after_fault=OK), tmp_path, tmp_path / 'ok')
    m = json.loads((tmp_path / 'ok/manifest.json').read_text())
    assert m['reset_after_fault']['low_clocks_at_root'] == 2111
    # a long enough reset says nothing about when the last block leaves it: that stays open in every programme
    assert m['status'] == 'PARTIAL' and dict(cause='host_first_event_after_the_last_block_left_reset_not_checked') in m['gaps']


def test_bound_boot_refuses_before_anything_else():
    with pytest.raises(ValueError, match='reset_after_fault missing'):
        BB.compose({}, {}, {}, {})
    with pytest.raises(ValueError, match='contract needs 2047'):
        BB.compose({}, {}, {}, {}, reset_after_fault=dict(OK, root_counter_clocks=0))
    with pytest.raises(KeyError, match='die_sha256'):      # a good value goes on to the next check
        BB.compose({}, {}, {}, {}, reset_after_fault=OK)
