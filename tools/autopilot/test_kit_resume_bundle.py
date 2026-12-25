"""Check the kit's declared signoff tools, including members after commented rows."""
import json
from pathlib import Path
import shutil
import sys

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_flow_refresh as refresh  # noqa: E402
import kit_resume as resume  # noqa: E402


@pytest.mark.parametrize("source", [
    HERE / "fixtures/stale_kit/place1__signoff.py.txt",
    HERE.parent / "die_plan/signoff.py",
])
def test_complete_registered_bundle(tmp_path, source):
    text = source.read_text()
    expected = refresh.signoff_bundle_names(text)
    assert {"pg_fast.py", "pg_uf.cpp"} <= set(expected)
    if source.name == "signoff.py":
        assert {"die_bays.py", "die_real_block_check.py", "routed_tier_check.py"} <= set(expected)
    assert resume.signoff_bundle_names(text) == expected

    kit = tmp_path / "kit"
    kit.mkdir()
    (kit / "signoff.py").write_text(text)
    (kit / resume.RUN_BIND_FILE).write_text(json.dumps({"sha12": "a" * 12}))
    rt = tmp_path / "rt"
    sources = {}
    for name in expected:
        sub = "tools/die_plan" if (HERE.parent / "die_plan" / name).is_file() else "physical/common_flow"
        sources[name] = HERE.parents[1] / sub / name
        tools = rt / ("a" * 12) / sub
        tools.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(sources[name], tools / name)
    fallback = rt / "current/tools/die_plan"
    fallback.mkdir(parents=True)
    (fallback / "pg_fast.py").write_text("wrong snapshot")
    wanted = set(expected) - set(resume.ROUTE_BINDING) - {"signoff.py"}
    check = resume.toolcheck(kit, heal=False, rt_root=rt)
    assert not check["healed"]
    assert {"pg_fast.py", "pg_uf.cpp"} <= set(check["advisory"])
    assert "signoff_profile.py" in check["missing"]
    assert set(check["missing"] + check["advisory"]) == wanted
    result = resume.toolcheck(kit, rt_root=rt)
    assert not (result["missing"] or result["advisory"])
    assert [n for n, _ in result["healed"]] == [n for n in expected if n in wanted]
    assert all((kit / name).read_bytes() == sources[name].read_bytes() for name in wanted)
    assert (kit / "signoff.py").read_text() == text
    assert not resume.toolcheck(kit, rt_root=rt)["healed"]


def test_comments_and_decoys_do_not_declare_tools():
    text = '''
"""
SIGNOFF_BUNDLE = ("docstring.py",)
"""
raise RuntimeError("do not execute")
SIGNOFF_BUNDLE = ("signoff.py",  # "ghost.py" )
                  'pg_uf.cpp',   # (a historical comment)
                  "die_bays.py", "routed_tier_check.py")
OPTIONAL_SIGNOFF_BUNDLE = ("optional.py",)
'''
    assert resume.signoff_bundle_names(text) == (
        "signoff.py", "pg_uf.cpp", "die_bays.py", "routed_tier_check.py")
    assert resume.signoff_bundle_names("SIGNOFF_BUNDLE: tuple = ('a.py',)") == ("a.py",)
    assert resume.signoff_bundle_names("SIGNOFF_BUNDLE = ['a.py', 'b.tcl']") == ("a.py", "b.tcl")


@pytest.mark.parametrize("text", [
    "", "OPTIONAL_SIGNOFF_BUNDLE = ('optional.py',)",
    "def f():\n    SIGNOFF_BUNDLE = ('local.py',)",
    "SIGNOFF_BUNDLE = ('a.py',) + extras",
    "SIGNOFF_BUNDLE = ('a.py', *extras)",
    "SIGNOFF_BUNDLE = ('a.py', get_name())",
    "SIGNOFF_BUNDLE = ('a.py', 3)",
    "SIGNOFF_BUNDLE = ('a.py', '../b.py')",
    "SIGNOFF_BUNDLE = ('a.py', '/b.py')",
    "SIGNOFF_BUNDLE = ('a.py', '..')",
    "SIGNOFF_BUNDLE = ('a.py',)\nSIGNOFF_BUNDLE += extras",
    "SIGNOFF_BUNDLE = ('a.py',)\nSIGNOFF_BUNDLE = ('b.py',)",
    "SIGNOFF_BUNDLE = ('a.py')",
    "SIGNOFF_BUNDLE = ('a.py',",
])
def test_no_partial_bundle(text):
    assert resume.signoff_bundle_names(text) == ()


def test_every_member_of_the_real_bundle_is_in_the_heal_list():
    """the list is the real SIGNOFF_BUNDLE tuple: no member (pg_fast.py, pg_uf.cpp, die_bays.py, die_real_block_check.py, pg_connectivity.py / .tcl ...) is lost
    behind a closing round bracket in a comment"""
    sys.path.insert(0, str(HERE.parent / "die_plan"))
    import signoff
    got = resume.signoff_bundle_names((HERE.parent / "die_plan/signoff.py").read_text())
    assert set(got) == set(signoff.SIGNOFF_BUNDLE) and len(got) == len(signoff.SIGNOFF_BUNDLE) >= 29
    commented = "SIGNOFF_BUNDLE = (\"a.py\",\n  # one (comment) with ) inside\n  \"b.py\", \"c.tcl\")\n"
    assert resume.signoff_bundle_names(commented) == ("a.py", "b.py", "c.tcl")
