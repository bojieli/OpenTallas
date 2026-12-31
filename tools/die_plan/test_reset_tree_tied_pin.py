"""RESET-PIN0-TIED: a tied rst_n[0] core pin gets no reset target; an untied one still does."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reset_tree as R

TIED = {"module": "kv3_astk", "native_port_adapter": {"tie": {"rst_n": "1'b1"}}}
PLAIN = {"module": "qkd_ectlk_q0"}


def kept(core, pin):
    return R.is_core_reset(core.get("module"), pin) and not R.is_tied_reset(core, pin)


def test_tied_vector_reset_pin_is_skipped():
    assert not kept(TIED, "rst_n[0]")


def test_untied_vector_reset_pin_is_kept():
    assert kept(PLAIN, "rst_n[0]")


def test_tie_of_another_port_does_not_skip():
    assert kept({"module": "m", "native_port_adapter": {"tie": {"en": "1'b0"}}}, "rst_n[0]")


def test_loop_uses_the_tie_check():
    src = Path(R.__file__).read_text()
    assert "or is_tied_reset(c, name):" in src
