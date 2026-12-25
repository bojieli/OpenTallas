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


def run(tmp_path, n, after=0, end=True, release=420, hold=2048):
    (tmp_path / "v.hex").write_text(viamap(n, end))
    (tmp_path / "r.json").write_text(json.dumps({"parts": {"glue": {"release": release}}}))
    return C.main([str(tmp_path / "v.hex"), "--bind-reset", str(tmp_path / "r.json"), "--root-travel", "66",
                   "--after-boot", str(after), "--hold", str(hold)])


def test_limit_is_exact(tmp_path):
    assert run(tmp_path, 1026) == 0
    assert run(tmp_path, 1027) == 1          # one row too many


def test_every_term_counts(tmp_path):
    assert run(tmp_path, 1026, after=1) == 1
    assert run(tmp_path, 1026, release=421) == 1
    assert run(tmp_path, 1026, hold=2047) == 1


def test_calendar_load_is_the_floor():
    assert C.needed(1, 420, 66, 0) == C.needed(61, 420, 66, 0) == C.needed(62, 420, 66, 0) - 1


def test_rows_and_missing_end(tmp_path):
    assert C.boot_rows(viamap(67)) == 67
    assert run(tmp_path, 67, end=False) == 1


@pytest.mark.parametrize("rec", [{}, {"parts": {"glue": {"release": None}}}, {"parts": {"glue": {"release": "420"}}}])
def test_no_release_is_no_pass(tmp_path, rec):
    (tmp_path / "v.hex").write_text(viamap(67))
    (tmp_path / "r.json").write_text(json.dumps(rec))
    assert C.main([str(tmp_path / "v.hex"), "--bind-reset", str(tmp_path / "r.json"), "--root-travel", "66", "--after-boot", "0"]) == 2
