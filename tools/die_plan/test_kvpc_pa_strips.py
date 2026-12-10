import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kvpc_pa_strips as S  # noqa: E402

LEF = """MACRO qkd_kvs_pcc
  PIN rst_n[0]
    PORT
      LAYER M5 ;
        RECT 1.000 0.100 1.024 0.200 ;
    END
  END rst_n[0]
  OBS
    LAYER M4 ;
      RECT 0.900 0.000 1.200 0.300 ;
    LAYER M5 ;
      RECT 0.900 0.000 1.200 0.300 ;
      RECT 5.000 0.000 5.300 0.300 ;
      RECT 0.900 0.400 1.200 0.700 ;
  END
END qkd_kvs_pcc
"""


def nm(v):
    return int(round(float(v) * 1000))


def m5_rects(text):
    layer, out = None, []
    for line in text.split("\n"):
        ml = re.match(r"\s*LAYER\s+(\S+)", line)
        if ml:
            layer = ml[1]
        mr = re.match(r"\s*RECT\s+(\S+) (\S+) (\S+) (\S+) ;", line)
        if mr and layer == "M5":
            out.append(tuple(nm(v) for v in mr.groups()))
    return out


def test_strips_rewrite_beside_pin_only(tmp_path):
    a, b = tmp_path / "in.lef", tmp_path / "out.lef"
    a.write_text(LEF)
    S.main(str(a), str(b))
    out = b.read_text()
    assert out.startswith(LEF.split("\n  OBS")[0])           # header and pins byte-identical
    assert "RECT 0.900 0.000 1.200 0.300 ;" in out.split("\n  OBS")[1].split("LAYER M5")[0]   # M4 untouched
    obs = m5_rects(out.split("\n  OBS")[1])
    assert (5000, 0, 5300, 300) in obs and (900, 400, 1200, 700) in obs   # far / out-of-range rects kept
    assert (900, 0, 1200, 300) not in obs
    assert (900, 0, 1200, 100) in obs and (900, 200, 1200, 300) in obs    # parts above/below the pin kept
    strips = [r for r in obs if r[1] == 100 and r[3] == 200]
    assert strips and all(r[2] - r[0] == 24 for r in strips)
    assert all(r[0] + 12 != 1012 for r in strips)            # the pin own track stays free
    # every on-track position the wide rect blocked is still blocked
    for c in range(1012 + 48, 1200, 48):
        assert any(r[0] == c - 12 for r in strips)
    for c in range(1012 - 48, 900, -48):
        assert any(r[0] == c - 12 for r in strips)


def test_strips_needs_a_target_pin(tmp_path):
    a = tmp_path / "in.lef"
    a.write_text(LEF.replace("rst_n[0]", "other_pin"))
    with pytest.raises(AssertionError):
        S.main(str(a), str(tmp_path / "out.lef"))
