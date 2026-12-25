"""pin_width.py travels with every kit: the staged tools must start from the kit folder alone (PR 1262 review)."""
import copy
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autopilot"))
import gen_phys, kit_flow_refresh as K, master_slice, schema  # noqa: E401,E402
from test_cons_kit import TINY  # noqa: E402
from test_kit_contract import kit as clocked_kit  # noqa: E402,F401  (a kit with interior clock pins)

TOOLS = ("kit_preflight", "kit_contract", "master_slice", "core_infra")


def start(kit, name):
    """import one staged tool in a fresh interpreter that sees the kit folder and the standard library, nothing of the repository"""
    code = ("import sys; sys.path.insert(0, %r); import %s as m, pin_width as w; print(m.__file__); print(w.__file__)" % (str(kit), name))
    env = {k: v for k, v in os.environ.items() if not k.startswith(("PYTHON", "OT_"))}
    return subprocess.run([sys.executable, "-I", "-c", code], cwd=kit, env=env, capture_output=True, text=True)


@pytest.fixture
def kit(tmp_path):
    return Path(gen_phys.write_type_kit(schema.Plan(copy.deepcopy(TINY)), "src", str(tmp_path), []))


@pytest.mark.parametrize("name", TOOLS)
def test_tools_of_a_generated_kit_start_from_the_kit_alone(kit, name):
    r = start(kit, name)
    assert r.returncode == 0, r.stderr
    assert [Path(p).parent for p in r.stdout.split()] == [kit, kit]
    (kit / "pin_width.py").unlink()                       # control: without the file the same start fails
    r = start(kit, name)
    assert r.returncode != 0 and "No module named 'pin_width'" in r.stderr


def test_sink_refresh_of_a_core_kit_brings_the_file(tmp_path):
    assert master_slice.stage_sink_refresh(tmp_path, {"core_tree": {"leaves": [1]}})
    for name in ("master_slice", "core_infra"):
        r = start(tmp_path, name)
        assert r.returncode == 0, r.stderr


def test_refresh_of_an_older_kit_brings_the_file(kit, tmp_path):
    (kit / "pin_width.py").unlink()
    rt = tmp_path / "rt" / "aaaaaaaaaaaa"
    (rt / "tools").mkdir(parents=True)
    shutil.copytree(HERE, rt / "tools" / "die_plan", ignore=shutil.ignore_patterns("test_*", "__pycache__", "*.odb"))
    blobs = {}
    for name in TOOLS:                                    # the kit holds the version of an older main, known to the index
        rel, new = f"tools/die_plan/{name}.py", (HERE / f"{name}.py").read_bytes()
        old = new.replace(b"import pin_width as PW\n", b"")
        (kit / f"{name}.py").write_bytes(old)
        blobs[rel] = sorted({K.blob_id(old), K.blob_id(new)})
    (rt / "tools" / ".flow_blobs.json").write_text(json.dumps({"blobs": blobs}))
    Path(str(rt) + ".manifest.json").write_text(json.dumps({"sha": "a" * 40}))
    assert K.main(["--kit", str(kit), "--stage", "route", "--rt", str(rt)]) == 0
    for name in TOOLS:
        r = start(kit, name)
        assert r.returncode == 0, r.stderr


def test_a_resumed_48_nm_kit_goes_on_with_its_own_pins(clocked_kit, kit, tmp_path):                  # noqa: F811
    """the kit was placed with 48 nm clock pins: a resume with today's tools must neither redraw them nor stop on them"""
    for f in kit.iterdir():                               # the tools of a generated kit beside the clock pins of the fixture
        if f.suffix == ".py" and not (clocked_kit / f.name).exists():
            shutil.copy(f, clocked_kit)
    kit, new = clocked_kit, "{0.0240 0.4800}"
    assert new in (kit / "io.tcl").read_text()
    (kit / "io.tcl").write_text((kit / "io.tcl").read_text().replace(new, "{0.0480 0.4800}"))
    test_refresh_of_an_older_kit_brings_the_file(kit, tmp_path)
    assert "{0.0480 0.4800}" in (kit / "io.tcl").read_text() and new not in (kit / "io.tcl").read_text()

    def judge():
        code = ("import sys, pathlib; sys.path.insert(0, %r); import kit_contract as c; e, i = c.clock_pin_geometry(pathlib.Path(%r)); print(len(e), len(i['pin_width_warnings']))"
                % (str(kit), str(kit)))
        r = subprocess.run([sys.executable, "-I", "-c", code], cwd=kit, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        return [int(v) for v in r.stdout.split()[-2:]]
    err, warn = judge()
    assert err == 0 and warn > 0
    (kit / "io.tcl").write_text((kit / "io.tcl").read_text().replace("{0.0480 0.4800}", "{0.0120 0.4800}"))
    assert judge()[0] > 0                                 # control: a pin narrower than the minimum still stops
