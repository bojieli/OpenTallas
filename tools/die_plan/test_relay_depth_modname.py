"""C-RELAYDEPTH-MODNAME: relay_depth.bound_file resolves a plan type to its bound module file by every name bind emits."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import relay_depth as RD  # noqa: E402


def _dir(*names):
    d = Path(tempfile.mkdtemp())
    for n in names:
        (d / n).write_text("module x; endmodule\n")
    return d


def test_type_named_file_wins():
    d = _dir("kv3_a.sv", "kv3_a_part.sv")
    assert RD.bound_file(d, "kv3_a", {"module": "kv3_a_part"}).name == "kv3_a.sv"


def test_bound_suffix_before_plain():
    d = _dir("kv3_a_bound.sv", "kv3_a.sv")
    assert RD.bound_file(d, "kv3_a", {}).name == "kv3_a_bound.sv"


def test_module_key_resolves_part_file():
    d = _dir("kv3_pc_v3_part.sv")
    assert RD.bound_file(d, "kv3_pc_v3", {"module": "kv3_pc_v3_part"}).name == "kv3_pc_v3_part.sv"


def test_part_suffix_without_module_key():
    d = _dir("kv3_pc_v3_part.sv")
    assert RD.bound_file(d, "kv3_pc_v3", {}).name == "kv3_pc_v3_part.sv"


def test_missing_returns_type_file_for_the_error_row():
    d = _dir()
    assert RD.bound_file(d, "kv3_x", {"module": "m"}).name == "kv3_x.sv"
