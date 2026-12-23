"""TOOLFIX 12-23: every key gen_phys / landing_contract read straight off a type's clock dict is known to the schema (clock.tap_reserve_snap
was read by both but refused at G0; fixed by #879, this is the general guard)."""
import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import schema as S  # noqa: E402

CLOCK = S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]


def _clock_reads(fname):
    out = set()
    for n in ast.walk(ast.parse((HERE / fname).read_text())):
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "get" and n.args
                and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str)):
            b = n.func.value
            direct = (isinstance(b, ast.Call) and isinstance(b.func, ast.Attribute) and b.func.attr == "get"
                      and b.args and getattr(b.args[0], "value", None) == "clock")
            sub = isinstance(b, ast.Subscript) and getattr(b.slice, "value", None) == "clock"
            if direct or sub:
                out.add(n.args[0].value)
    return out


def test_every_clock_key_read_by_gen_phys_and_landing_contract_is_known():
    reads = _clock_reads("gen_phys.py") | _clock_reads("landing_contract.py")
    assert "tap_reserve_snap" in reads and "edge_clocks" in reads      # the scan finds the reads it is meant to find
    assert sorted(k for k in reads if k not in CLOCK["properties"]) == []
