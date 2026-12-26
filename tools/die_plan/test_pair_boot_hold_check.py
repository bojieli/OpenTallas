import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pair_boot_hold_check as C


def viamap(n, end=True):
    """same bit place as tools/qwen_split/sys_face_image.py viamap(): line a//8, bit b*8 + a%8"""
    rows = {2048 + k: (3 << 68) | (k & 0xFF) for k in range(n)}
    if end:
        rows[2048 + n] = 15 << 68
    phys = [0] * 512
    for a, w in rows.items():
        for b in range(72):
            if (w >> b) & 1:
                phys[a // 8] |= 1 << (b * 8 + a % 8)
    return "".join(f"{r:0144x}\n" for r in phys)


def run(tmp_path, n, after=0, end=True, release=420, hold=2048, travel=66, reset=9, strobe=9, more=()):
    (tmp_path / "v.hex").write_text(viamap(n, end))
    (tmp_path / "r.json").write_text(json.dumps({"parts": {"glue": {"release": release}}}))
    return C.main([str(tmp_path / "v.hex"), "--bind-reset", str(tmp_path / "r.json"), "--root-travel", str(travel),
                   "--after-boot", str(after), "--hold", str(hold), "--reset-path", str(reset), "--strobe-path", str(strobe), *more])


def test_limit_is_exact(tmp_path):
    assert run(tmp_path, 1026) == 0
    assert run(tmp_path, 1027) == 1          # one row too many


def test_every_term_counts(tmp_path):
    assert run(tmp_path, 1026, after=1) == 1
    assert run(tmp_path, 1026, release=421) == 1
    assert run(tmp_path, 1026, hold=2047) == 1


def test_calendar_load_is_the_floor():
    f = lambda n: C.needed(n, 420, 66, 0, 9, 9)
    assert f(1) == f(61) == f(62) - 1


def test_rows_and_missing_end(tmp_path):
    assert C.boot_rows(viamap(67)) == 67
    assert run(tmp_path, 67, end=False) == 1


@pytest.mark.parametrize("rec", [{}, {"parts": {"glue": {"release": None}}}, {"parts": {"glue": {"release": "420"}}}])
def test_no_release_is_no_pass(tmp_path, rec):
    (tmp_path / "v.hex").write_text(viamap(67))
    (tmp_path / "r.json").write_text(json.dumps(rec))
    assert C.main([str(tmp_path / "v.hex"), "--bind-reset", str(tmp_path / "r.json"), "--root-travel", "66", "--after-boot", "0",
                   "--reset-path", "9", "--strobe-path", "9"]) == 2


def test_slower_reset_on_the_kv_side_counts(tmp_path):
    assert run(tmp_path, 1026, reset=10) == 1
    assert run(tmp_path, 1025, reset=10) == 0
    assert run(tmp_path, 1027, strobe=30) == 1          # a slower strobe is no credit


def test_default_allowance_is_ten(tmp_path):
    assert run(tmp_path, 1036, more=("--allowance", "0")) == 0 and run(tmp_path, 1027) == 1


@pytest.mark.parametrize("bad", [dict(after=-1), dict(travel=-1), dict(reset=-1), dict(strobe=-1), dict(release=0),
                                 dict(more=("--allowance", "-1"))])
def test_impossible_counts_are_refused(tmp_path, bad):
    assert run(tmp_path, 67, **bad) == 2


@pytest.mark.parametrize("miss", ["--root-travel", "--after-boot", "--reset-path", "--strobe-path"])
def test_path_lengths_must_be_given(tmp_path, miss):
    a = ["x.hex", "--bind-reset", "r.json"]
    for k in ("--root-travel", "--after-boot", "--reset-path", "--strobe-path"):
        a += [] if k == miss else [k, "1"]
    with pytest.raises(SystemExit):
        C.main(a)
