"""Exercise the private XRT converter without shipping either routed LEF."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pin_track as pt  # noqa: E402
import s81_xrt_m7_obs as xrt  # noqa: E402

PRIMARY = b"""      LAYER M6 ;
        RECT  0 0.016 0.200 0.048 ;
"""
EXT = b"""      LAYER M7 ;
        RECT  0.044 0 0.076 0.120 ;
        RECT  0.108 0 0.140 0.120 ;
"""
M7 = b"    LAYER M7 ;\n"
SOURCE = (
    b"""MACRO sample
  SIZE 6.4 BY 6.4 ;
  PIN a[0]
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
"""
    + PRIMARY
    + EXT
    + b"""    END
  END a[0]
  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M8 ;
        RECT  0 1 0.1 2 ;
    END
  END VDD
  OBS
    LAYER M7 ;
      RECT  2 2 3 3 ;
  END
END sample
"""
)
OBS = b"""      RECT  0.044 0 0.076 0.120 ;
      RECT  0.108 0 0.140 0.120 ;
"""
TARGET = SOURCE.replace(EXT, b"").replace(M7, M7 + OBS)
ROWS = [
    dict(
        owner="a[0]",
        port=1,
        rect="RECT  0.044 0 0.076 0.120 ;",
        bbox_nm=[44, 0, 76, 120],
    ),
    dict(
        owner="a[0]",
        port=1,
        rect="RECT  0.108 0 0.140 0.120 ;",
        bbox_nm=[108, 0, 140, 120],
    ),
]


@pytest.mark.parametrize("orient", ["R0", "MX"])
def test_m7_delta_and_track_negative(orient):
    result, rows = xrt._rewrite(SOURCE)
    assert result == TARGET and rows == ROWS

    def off(data, y=0):
        spec = pt.lef_masters(data.decode())["sample"]
        return pt.judge(spec, 0, y, orient, pt.DEFAULT_GRID)[0]

    assert set(off(SOURCE)) == {"M7"}
    assert not off(result)
    assert set(off(result, 0.016)) == {"M6"}


@pytest.mark.parametrize(
    "bad",
    [
        SOURCE.replace(PRIMARY, b""),
        SOURCE.replace(b"USE SIGNAL", b"USE POWER"),
        SOURCE.replace(EXT, b"    PORT\n" + EXT),
        SOURCE.replace(b"0.200", b"0.108"),
        SOURCE.replace(M7 + b"      RECT  2", b"    LAYER M8 ;\n      RECT  2"),
    ],
)
def test_ineligible(bad):
    with pytest.raises(ValueError):
        xrt._rewrite(bad)


@pytest.fixture
def pair(tmp_path, monkeypatch):
    src = tmp_path / "original.lef"
    src.write_bytes(SOURCE)
    pin = xrt.View(
        "sample",
        1,
        2,
        1,
        xrt.digest(TARGET),
        xrt.digest((json.dumps(ROWS, indent=1) + "\n").encode()),
    )
    monkeypatch.setitem(xrt.VIEWS, xrt.digest(SOURCE), pin)
    return src, tmp_path / "out"


def test_no_activation_or_clobber(pair):
    src, out = pair
    receipt = xrt.stage(src, out)
    assert (out / "sample.lef").read_bytes() == TARGET and src.read_bytes() == SOURCE
    assert json.loads((out / "ownership.json").read_text()) == ROWS
    assert (out / "DO_NOT_COUNT").is_file() and receipt[
        "parent_access_qualified"
    ] is False
    assert json.loads((out / "obs-receipt.json").read_text()) == receipt
    with pytest.raises(FileExistsError):
        xrt.stage(src, out)


def test_stale_source(pair):
    src, out = pair
    src.write_bytes(SOURCE + b" ")
    with pytest.raises(ValueError, match="source"):
        xrt.stage(src, out)
    assert not out.exists()


@pytest.mark.parametrize(
    "result,rows",
    [
        (TARGET.replace(OBS, b""), ROWS),
        (TARGET.replace(OBS, 2 * OBS), ROWS),
        (TARGET.replace(PRIMARY, b""), ROWS),
        (TARGET, [dict(ROWS[0], owner="b"), ROWS[1]]),
        (TARGET, [dict(ROWS[0], port=2), ROWS[1]]),
    ],
)
def test_corrupt_result(pair, monkeypatch, result, rows):
    src, out = pair
    monkeypatch.setattr(xrt, "_rewrite", lambda data: (result, rows))
    with pytest.raises(ValueError, match="ownership"):
        xrt.stage(src, out)
    assert not out.exists()
