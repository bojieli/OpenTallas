import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s81_spine_recipe as R  # noqa: E402


def test_balanced_config_adds_once():
    out = R.balanced_config("export DIE_AREA = 0 0 1 1\n")
    assert "OT_TAP_BALANCE_TO = slowest" in out and R.balanced_config(out) == out


def test_not_a_kit_is_refused(tmp_path):
    (tmp_path / "g" / "k").mkdir(parents=True)
    assert R.balance(tmp_path / "g" / "k").startswith("NOT A KIT")
