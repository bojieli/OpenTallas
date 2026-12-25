"""Exercise the private RF1 M5 change with the real PG phase and both poses."""

import json
from pathlib import Path
import sys
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pinband_site as pb  # noqa: E402
import s81_xrt_m5_obs as m  # noqa: E402
import s81_xrt_m7_obs as prior  # noqa: E402

POSES = {"A": ("R0", 69.276), "B": ("MX", 993.636)}
PRIMARY = b"""      LAYER M6 ;
        RECT  0 14.9 0.284 14.932 ;
"""
BLOCKED = b"        RECT  0.24 14.869 0.264 14.953 ;\n"
MARK = b"    LAYER M5 ;\n"
INPUT = (
    b"""MACRO sample
  SIZE 207.36 BY 164.16 ;
  PIN z[1]
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
"""
    + PRIMARY
    + b"      LAYER M5 ;\n"
    + BLOCKED
    + b"""        RECT  0.24 14 0.264 14.3 ;
    END
  END z[1]
  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M5 ;
        RECT  0.34 14.869 0.364 14.953 ;
    END
  END VDD
  OBS
    LAYER M5 ;
      RECT  2 2 3 3 ;
  END
END sample
"""
)
TARGET = INPUT.replace(BLOCKED, b"").replace(
    MARK + b"      RECT  2", MARK + BLOCKED[2:] + b"      RECT  2"
)
ROWS = [
    dict(
        owner="z[1]",
        port=1,
        rect=BLOCKED.decode().strip(),
        bbox_nm=[240, 14869, 264, 14953],
        blocked_in=["A", "B"],
        retained_layers=["M6"],
    )
]


def test_pose_union_matches_stock_pdn():
    assert pb.stripes(pb.PARTITION_M6) == [(1.824, 4.32, 0.672)]
    assert m.BANDS == [(1.824 + 4.32, 4.32, 0.672)]
    assert m.blocked([0, 93109, 24, 93279], POSES) == ["B"]
    assert m.blocked([0, 126853, 24, 127199], POSES) == ["A"]
    assert m.blocked([0, 14869, 24, 14953], POSES) == ["A", "B"]
    assert [len(m.POSES[k]) for k in sorted(m.POSES)] == [14, 2]


def test_exact_obs_preserve_pg_clear_and_primary():
    assert m._rewrite(INPUT, POSES) == (TARGET, ROWS)
    assert m._rewrite(TARGET, POSES) == (TARGET, [])
    for data, expected in [(INPUT, 1), (TARGET, 0)]:
        body = pb.macro_body(data.decode(), "sample")
        rows = pb.pin_rows(body)[2]
        for orient, y in POSES.values():
            actual = pb.abs_rows(rows, 164.16, orient, y)
            assert sum(pb.row_bad(a, b, m.BANDS) for a, b, _ in actual) == expected


def test_no_empty_layer():
    data = INPUT.replace(b"        RECT  0.24 14 0.264 14.3 ;\n", b"")
    output, rows = m._rewrite(data, POSES)
    assert rows == ROWS and b"      LAYER M5 ;\n    END" not in output


@pytest.mark.parametrize(
    "data",
    [
        INPUT.replace(PRIMARY, b""),
        INPUT.replace(PRIMARY, b"    PORT\n" + PRIMARY),
        INPUT.replace(b"0.284", b"0.24"),
        INPUT.replace(b"USE SIGNAL", b"USE CLOCK"),
    ],
)
def test_ineligible(data):
    with pytest.raises(ValueError):
        m._rewrite(data, POSES)


@pytest.fixture
def pair(tmp_path, monkeypatch):
    d = tmp_path / "prior"
    d.mkdir()
    (d / "DO_NOT_COUNT").touch()
    (d / "ownership.json").write_bytes(b"[]")
    (d / "sample.lef").write_bytes(INPUT)
    view = prior.View("sample", 1, 0, 0, m.digest(INPUT), m.digest(b"[]"))
    monkeypatch.setitem(m.VIEWS, "fixed", view)
    proof = dict(source="fixed", **view._asdict(), parent_access_qualified=False)
    (d / "obs-receipt.json").write_text(json.dumps(proof))
    ledger = (json.dumps(ROWS, indent=1) + "\n").encode()
    monkeypatch.setitem(
        m.VARIANTS, "sample", m.Variant(m.digest(TARGET), m.digest(ledger), 1, 1)
    )
    monkeypatch.setitem(m.POSES, "sample", POSES)
    return d, tmp_path / "out"


def test_fresh_directory_and_chain(pair):
    src, out = pair
    info = m.stage(src, out)
    assert info["parent_access_qualified"] is False
    assert (src / "sample.lef").read_bytes() == INPUT
    assert (out / "sample.lef").read_bytes() == TARGET
    for name in ["obs-receipt.json", "ownership.json", "DO_NOT_COUNT"]:
        assert (src / name).read_bytes() == (out / name).read_bytes()
    assert json.loads((out / "m5-ownership.json").read_text()) == ROWS
    with pytest.raises(FileExistsError):
        m.stage(src, out)


@pytest.mark.parametrize(
    "name", ["ownership.json", "sample.lef", "DO_NOT_COUNT", "obs-receipt.json"]
)
def test_bad_chain(pair, name):
    src, out = pair
    if name == "DO_NOT_COUNT":
        (src / name).unlink()
    else:
        (src / name).write_text("stale")
    with pytest.raises(ValueError):
        m.stage(src, out)
    assert not out.exists()


@pytest.mark.parametrize(
    "data,rows",
    [
        (INPUT, ROWS),
        (TARGET.replace(BLOCKED[2:], b""), ROWS),
        (TARGET, [dict(ROWS[0], owner="swapped")]),
        (TARGET, [dict(ROWS[0], blocked_in=["A"])]),
    ],
)
def test_wrong_result(pair, monkeypatch, data, rows):
    src, out = pair
    monkeypatch.setattr(m, "_rewrite", lambda *_: (data, rows))
    with pytest.raises(ValueError):
        m.stage(src, out)
    assert not out.exists()
