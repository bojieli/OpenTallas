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


def booking(h=6000, ks=5000, host=1000, epoch=0):
    return dict(hbc_book=dict(boot_header_edge=h, local_epoch_at_config_body_capture=epoch), ks_slots=dict(receiver_edge=ks),
                host_slots=[dict(receiver_header_edge=host + 16 * i) for i in range(3)])


def test_dates_are_counted_from_the_reset_pin():
    assert F.check(CLK, booking(h=6000, ks=5700, host=1700, epoch=700)) == dict(
        boot_header=8061, start=13065, first_host_word=9065, earliest=dict(boot_header=5906, start=6066, first_host_word=5906))


def test_boot_header_limit():
    h = 5906 - 2061
    assert F.check(CLK, booking(h=h))['boot_header'] == 5906
    for bad in (h - 1, 20, 501, 2501):
        with pytest.raises(ValueError, match='boot_header at clock .* earliest allowed 5906'):
            F.check(CLK, booking(h=bad))


def test_start_waits_until_the_lanes_are_empty():
    b = 2061 + 3900 + 4
    assert F.check(CLK, booking(h=3900, ks=6066 - b, host=6066 - b))['start'] == 6066
    with pytest.raises(ValueError, match='start at clock 6065 .* earliest allowed 6066'):
        F.check(CLK, booking(h=3900, ks=6065 - b, host=6065 - b))


def test_start_waits_for_the_last_reset_release():
    clk = dict(CLK, last_release=5905, ring_empty=1)
    b = 2061 + 3850 + 4
    with pytest.raises(ValueError, match='earliest allowed 5912'):
        F.check(clk, booking(h=3850, ks=0, host=0, epoch=b - 5911))
    assert F.check(clk, booking(h=3850, ks=0, host=0, epoch=b - 5912))['start'] == 5912


def test_first_host_word_limit():
    with pytest.raises(ValueError, match='first_host_word at clock 5905'):
        F.check(CLK, booking(h=6000, host=0, epoch=2061 + 6004 - 5905, ks=9000))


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
