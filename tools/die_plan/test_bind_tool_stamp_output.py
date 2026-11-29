"""BTS-OUTPUT-1129: a byte change in a kit-time generator (relay_bay.py) never refuses a bind; a bind-consumed one still does."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_tool_stamp as B  # noqa: E402


def _rt(root, **over):
    d = root / "tools" / "die_plan"
    d.mkdir(parents=True)
    for n in B.GENERATORS:
        (d / n).write_text(over.get(n, "# " + n + "\n"))
    return root


def test_relay_bay_byte_change_is_noted_not_refused(tmp_path):
    a = _rt(tmp_path / "a")
    b = _rt(tmp_path / "b", **{"relay_bay.py": "# relay_bay, edited\n"})
    bind = tmp_path / "bind"
    B.stamp(bind, a)
    rec = json.loads((bind / B.STAMP).read_text())
    rec["tools_sha"] = "a" * 40
    (bind / B.STAMP).write_text(json.dumps(rec))
    note = []
    assert B.check(bind, b, note=note) == ""
    assert note and "relay_bay.py" in note[0] and "kit-time" in note[0]
    assert B.main(["check", "--bind-out", str(bind), "--tools", str(b)]) == 0


def test_bind_consumed_generator_still_refused_and_kit_one_not_listed(tmp_path):
    a = _rt(tmp_path / "a")
    b = _rt(tmp_path / "b", **{"relay_bay.py": "# x\n", "reset_tree.py": "# changed\n"})
    bind = tmp_path / "bind"
    B.stamp(bind, a)
    rec = json.loads((bind / B.STAMP).read_text())
    rec["tools_sha"] = "a" * 40
    (bind / B.STAMP).write_text(json.dumps(rec))
    why = B.check(bind, b)
    assert why.startswith(B.CLASS_LINE) and "reset_tree.py" in why and "relay_bay.py" not in why


def test_kit_applied_generators_are_not_bind_time():
    """the exemption holds only while no bind-time module imports or runs a KIT_APPLIED generator"""
    d = Path(__file__).resolve().parent
    for n in B.KIT_APPLIED:
        mod = n[:-3]
        for f in sorted(d.glob("bind*.py")) + [d / "gen_phys.py", d / "reset_tree.py", d / "bound_reset_contract.py"]:
            if f.name.startswith("bind_tool_stamp") or not f.is_file():
                continue
            txt = f.read_text(errors="replace")
            assert f"import {mod}" not in txt and f"{mod}.py" not in txt, f"{f.name} uses {n} at bind/gen time"
