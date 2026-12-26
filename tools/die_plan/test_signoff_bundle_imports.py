"""BUNDLE-IMPORTS 12-25 (KV-BRIDGE-PC): route_bind.py imported route_bind_need.py, which no bundle list named; in the repository it lies beside it, in a kit every sign-off
said "route binding not established".  So the bundle is copied into an EMPTY folder and each of its python files is imported from there alone."""
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autopilot"))
import kit_resume  # noqa: E402
import signoff  # noqa: E402

PROBE = """import importlib.util, sys
sys.path.insert(0, sys.argv[1])
s = importlib.util.spec_from_file_location(sys.argv[2], f"{sys.argv[1]}/{sys.argv[2]}.py")
m = importlib.util.module_from_spec(s); sys.modules[sys.argv[2]] = m
try:
    s.loader.exec_module(m)
except ModuleNotFoundError as e:
    print("MISSING", e.name); sys.exit(3)
"""


@pytest.fixture(scope="module")
def kit(tmp_path_factory):
    k = tmp_path_factory.mktemp("elsewhere") / "kit"
    k.mkdir()
    signoff.copy_signoff_bundle(k)
    return k


def probe(kit, mod):
    return subprocess.run([sys.executable, "-I", "-B", "-c", PROBE, str(kit), mod], cwd=kit, capture_output=True, text=True, timeout=120)


@pytest.mark.parametrize("name", [n for n in signoff.SIGNOFF_BUNDLE if n.endswith(".py")])
def test_every_bundled_module_imports_from_the_kit_alone(kit, name):
    r = probe(kit, name[:-3])
    missing = r.stdout.split()[1] if r.returncode == 3 else None
    assert missing is None or not (HERE / f"{missing}.py").is_file(), f"{name} imports {missing}.py, which signoff.SIGNOFF_BUNDLE does not copy into a kit"
    assert r.returncode in (0, 3), r.stderr[-600:]


def test_the_probe_sees_a_missing_file(kit):
    p = kit / "route_bind_need.py"
    text = p.read_text()
    p.unlink()
    try:
        r = probe(kit, "route_bind")
        assert r.returncode == 3 and r.stdout.split() == ["MISSING", "route_bind_need"]
    finally:
        p.write_text(text)


def test_a_run_without_it_goes_on_and_a_resume_heals_it():
    assert "route_bind_need.py" in signoff.ROUTE_BINDING_BUNDLE and set(signoff.ROUTE_BINDING_BUNDLE) == set(kit_resume.ROUTE_BINDING)
    assert set(signoff.ROUTE_BINDING_BUNDLE) <= set(signoff.SIGNOFF_BUNDLE)
