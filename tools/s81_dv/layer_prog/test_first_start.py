"""no boot programme for a first word or first job before the die is ready (first_start.py)"""
import hashlib
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import pipeline_boot as PB  # noqa: E402
from layer_prog import first_start as F  # noqa: E402
from test_reset_after_fault import BOOK, CAL, OK  # noqa: E402

CLK = dict(host_release=2061, last_release=2544, last_start=5905, ring_empty=160)


def record(d, **kw):
    (d / 'trace.log').write_text('trace\n')
    r = dict(schema=F.SCHEMA, physical_plan_fingerprint='plan-a', **CLK,
             sources=[dict(file='trace.log', sha256=hashlib.sha256(b'trace\n').hexdigest())])
    r.update(kw)
    (d / 'first.json').write_text(json.dumps({k: v for k, v in r.items() if v is not None}))
    return d / 'first.json'


def booking(h=7000, ks=5000, host=1000, epoch=0):
    return dict(hbc_book=dict(boot_header_edge=h, local_epoch_at_config_body_capture=epoch), ks_slots=dict(receiver_edge=ks),
                host_slots=[dict(receiver_header_edge=host + 16 * i) for i in range(3)])


def test_dates_are_counted_from_the_reset_pin():
    assert F.check(CLK, booking(h=7000, ks=5700, host=1700, epoch=700)) == dict(
        boot_header=9061, start=14065, first_host_word=10065, earliest=dict(boot_header=9000, start=6066, first_host_word=9000))


def test_boot_header_limit():
    h = 9000 - 2061
    assert F.check(CLK, booking(h=h))['boot_header'] == 9000
    for bad in (h - 1, 5906 - 2061, 20, 501, 2501):
        with pytest.raises(ValueError, match='boot_header at clock .* earliest allowed 9000'):
            F.check(CLK, booking(h=bad))


def test_first_words_wait_for_a_late_start():
    """last START 6,100 + 2,900 = 9,000; a later START moves the limit"""
    assert F.check(dict(CLK, last_start=6100), booking(h=9000 - 2061))['earliest']['boot_header'] == 9000
    clk = dict(CLK, last_start=6101)
    with pytest.raises(ValueError, match='boot_header at clock 9000 .* earliest allowed 9001'):
        F.check(clk, booking(h=9000 - 2061))
    assert F.check(clk, booking(h=9001 - 2061))['earliest']['first_host_word'] == 9001


def test_start_waits_until_the_lanes_are_empty():
    b = 2061 + 7000 + 4
    at = lambda clock: booking(h=7000, ks=0, host=9000 - clock, epoch=b - clock)      # the start alone is early
    assert F.check(CLK, at(6066))['start'] == 6066
    with pytest.raises(ValueError, match='start at clock 6065 .* earliest allowed 6066'):
        F.check(CLK, at(6065))


def test_start_waits_for_the_last_reset_release():
    clk = dict(CLK, last_release=5905, ring_empty=1)
    b = 2061 + 7000 + 4
    with pytest.raises(ValueError, match='earliest allowed 5916'):
        F.check(clk, booking(h=7000, ks=0, host=3085, epoch=b - 5915))
    assert F.check(clk, booking(h=7000, ks=0, host=3084, epoch=b - 5916))['start'] == 5916


def test_first_host_word_limit():
    at = lambda clock: booking(h=7000, host=0, epoch=2061 + 7004 - clock, ks=9000)
    assert F.check(CLK, at(9000))['first_host_word'] == 9000
    with pytest.raises(ValueError, match='first_host_word at clock 8999 .* earliest allowed 9000'):
        F.check(CLK, at(8999))


@pytest.mark.parametrize('b', [{}, dict(hbc_book={}), dict(booking(), ks_slots={}), booking(h=None), booking(h=True), booking(ks=-1), booking(host=1.5)])
def test_missing_date_is_refused(b):
    with pytest.raises(ValueError, match='first start'):
        F.check(CLK, b)


@pytest.mark.parametrize('kw,why', [
    (dict(schema='x'), 'no record of schema'), (dict(physical_plan_fingerprint='plan-b'), 'made for plan plan-b'),
    (dict(last_start=None), 'last_start None'), (dict(ring_empty=0), 'ring_empty 0'), (dict(host_release=True), 'host_release True'),
    (dict(last_start=2500), 'needs host_release'), (dict(last_release=2000), 'needs host_release'), (dict(sources=[]), 'no sources'),
    (dict(sources=[dict(file='trace.log', sha256='0')]), 'missing or changed'), (dict(sources=[dict(file='nix', sha256='0')]), 'missing or changed')])
def test_record_is_checked(tmp_path, kw, why):
    with pytest.raises(ValueError, match=why):
        F.load(record(tmp_path, **kw), 'plan-a')


def test_good_record_and_no_plan_selected(tmp_path):
    assert F.load(record(tmp_path), 'plan-a')['last_start'] == 5905
    with pytest.raises(ValueError, match='selected is None'):
        F.load(record(tmp_path, physical_plan_fingerprint=None), None)


def test_pipeline_refuses(tmp_path):
    base = dict(BOOK, reset_after_fault=OK, jobs=[booking()])
    record(tmp_path)
    ok = dict(first_start_record='first.json', selected_physical_plan_fingerprint='plan-a')
    for n, (kw, why) in enumerate([({}, 'first_start_record missing'), (dict(ok, first_start_record='nix.json'), 'not readable'),
                                   (dict(ok, selected_physical_plan_fingerprint='plan-b'), 'made for plan'),
                                   (dict(ok, jobs=[booking(h=2501)]), 'boot_header at clock 4562')]):
        with pytest.raises(ValueError, match=why):
            PB.compile_pipeline(CAL, dict(base, **kw), tmp_path, tmp_path / f'o{n}')
    with pytest.raises(KeyError, match='stage'):              # good dates go on to the next check
        PB.compile_pipeline(CAL, dict(base, **ok), tmp_path, tmp_path / 'ok')
