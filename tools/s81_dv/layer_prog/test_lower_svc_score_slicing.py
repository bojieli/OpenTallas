#!/usr/bin/env python3
"""RD-SVC-HI score slicing date in lower_svc (OT_SVC_SX_SL): the P read moves by one edge per score beat.  Off is pinned to the
unsliced schedule; on moves PIO (and so PO) by 32 at T128, which the 16-slice bench showed the sliced exchange needs."""
import json
import os

os.environ.pop('OT_SVC_SX_SL', None)
from test_lower_svc_link_slicing import L, job, run  # noqa: E402


def dates(on):
    try:
        L.set_score_slicing(on)
        return run(1, 1)
    finally:
        L.set_score_slicing(0)


def test_off_is_unchanged_and_on_moves_the_p_read():
    base, off, on = run(1, 1), dates(0), dates(1)
    assert off == base
    for b, s in zip(base['passes'], on['passes']):
        assert s['pio'] - b['pio'] == 32 and s['po'] - b['po'] == 32


def test_extra_is_one_edge_a_score_beat_and_even():
    try:
        L.set_score_slicing(1)
        assert [L.sx_pio_extra(t) for t in (128, 129, 132, 512, 1)] == [32, 34, 34, 128, 2]
    finally:
        L.set_score_slicing(0)
    assert L.sx_pio_extra(128) == 0


def test_define_in_asbuilt_turns_it_on(tmp_path):
    for defines, want in ((['OT_SVC_SX_SL'], True), (['OT_SVC_SX_SL=1'], True), ([], False)):
        f = tmp_path / 'asbuilt.json'
        f.write_text(json.dumps({'defines': defines}))
        try:
            L.apply_asbuilt_dates(f)
            assert L.SVC_SX_SL is want
        finally:
            L.set_score_slicing(0)
