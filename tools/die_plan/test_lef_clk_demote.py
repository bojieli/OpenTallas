import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lef_clk_demote as D  # noqa: E402

LEF = """MACRO qkd_kvs_pcc
  PIN ft_ck_i_1
    DIRECTION INPUT ;
    PORT
      LAYER M5 ;
        RECT 90.060 63.749 93.036 63.803 ;
    END
    PORT
      LAYER M4 ;
        RECT 91.000 63.700 91.100 63.800 ;
    END
  END ft_ck_i_1
  OBS
    LAYER M5 ;
      RECT 1.000 1.000 2.000 2.000 ;
  END
END qkd_kvs_pcc
"""


def test_demote_moves_false_port_to_obs(tmp_path):
    a, b = tmp_path / "in.lef", tmp_path / "out.lef"
    a.write_text(LEF)
    D.main(str(a), str(b))
    out = b.read_text()
    assert "90.060 63.749 93.036 63.803" not in out          # false PORT removed
    assert "91.000 63.700 91.100 63.800" in out              # real port kept
    assert "RECT  90.192 63.749 93.036 63.803 ;" in out      # opened area added as OBS
    assert out.index("90.192") > out.index("  OBS")
    assert out.endswith("  END\nEND qkd_kvs_pcc\n")


def test_demote_fails_when_false_port_missing(tmp_path):
    a = tmp_path / "in.lef"
    a.write_text(LEF.replace("90.060", "90.061"))
    with pytest.raises(AssertionError):
        D.main(str(a), str(tmp_path / "out.lef"))
