"""Generated runner and same-database abstract export, with a mock OpenROAD front end."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

import pytest

import gen_phys as gp
from test_abstract_exact_cuts import BLANKET, CUTS, EXACT

HERE = Path(__file__).resolve().parent
DEF = """VERSION 5.8 ;
UNITS DISTANCE MICRONS 1000 ;
PINS 1 ;
    - a + NET a + DIRECTION INPUT + USE SIGNAL
      + LAYER M4 ( -250 -12 ) ( 250 12 ) + PLACED ( 40250 20012 ) N ;
END PINS
NETS 1 ;
    - a ( PIN a )
      + ROUTED M5 ( 40112 20012 ) ( * 20200 ) ;
END NETS
END DESIGN
"""


def test_default_runner_unchanged(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_EXACT_DEF_PIN_STACK", raising=False)
    gp.write_kit_runner(tmp_path, [tmp_path])
    assert list(tmp_path.iterdir()) == [tmp_path / "run_kit.sh"]
    assert (tmp_path / "run_kit.sh").read_bytes() == gp.RUN_KIT.encode()


def install(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_EXACT_DEF_PIN_STACK", "1")
    base = tmp_path / "run/results/asap7/core/base"
    base.mkdir(parents=True)
    (base / "6_final.odb").write_bytes(b"signed")
    (base / "core.lef").write_text(BLANKET)
    for name in ("abstract_exact.py", "abstract_detail.py", "kvpc_exact_m45.py"):
        shutil.copyfile(HERE / name, tmp_path / name)
    gp.write_kit_runner(tmp_path, [tmp_path])
    script = tmp_path / "run_kit.sh"
    subprocess.run(["bash", "-n", script], check=True)
    line, = [s for s in script.read_text().splitlines() if "/work/exact_def_stack.py" in s]
    (tmp_path / "cuts.json").write_text(json.dumps(CUTS))
    (tmp_path / "detail.lef").write_text(EXACT)
    (tmp_path / "core.def").write_text(DEF)
    fake = tmp_path / "openroad"
    fake.write_text("""#!/bin/bash
set -eu
dir=$(dirname "$0")
if [ -n "${AE_CUTS_ODB:-}" ];then
  [ "$AE_CUTS_ODB" -ef input.odb ]
  cp "$dir/cuts.json" "$AE_CUTS_OUT"
else
  grep -q "read_db input.odb" export.tcl
  grep -q "write_def signed.def" export.tcl
  grep -q "write_abstract_lef -bloat_factor 0 b0.lef" export.tcl
  cp "$dir/detail.lef" b0.lef
  cp "$dir/core.def" signed.def
fi
""")
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path) + ":/usr/bin:/bin")
    return base / "core.lef", line.rstrip("\\").replace("/work", str(tmp_path))


def run(line, goal="route"):
    return subprocess.run(["bash", "-c", 'GOAL=$1; rc=0; inner="' + line + '"; eval "$inner"', "_", goal])


def test_same_core_default_spacing(tmp_path, monkeypatch):
    view, line = install(tmp_path, monkeypatch)
    assert run(line, "place").returncode == 0
    assert not (tmp_path / "abstract_exact_receipt.json").exists()
    assert run(line).returncode == 0, (tmp_path / "abstract_exact.log").read_text()
    info = json.loads((tmp_path / "abstract_exact_receipt.json").read_text())
    assert info["odb_sha256"] == hashlib.sha256(b"signed").hexdigest()
    assert info["pin_stack_rects"] == 1
    assert info["cut_obs_added"]["V4"] and not info["cut_missing"]
    assert not info["real_metal_exposed_um2"]
    assert view.read_text() != BLANKET and Path(info["base"]).read_text() == BLANKET


@pytest.mark.parametrize("failure", ["missing_cuts", "empty_stack", "two_cores"])
def test_refusal_never_overwrites_view(tmp_path, monkeypatch, failure):
    view, line = install(tmp_path, monkeypatch)
    (tmp_path / "abstract_exact_receipt.json").write_text('{"verdict":"OK"}')
    if failure == "missing_cuts":
        (tmp_path / "cuts.json").unlink()
        (tmp_path / "abstract_exact_cuts.json").write_text(json.dumps(CUTS))
    elif failure == "empty_stack":
        (tmp_path / "core.def").write_text(DEF.replace("ROUTED M5", "ROUTED M1"))
    else:
        shutil.copytree(view.parent, view.parents[2] / "other/base")
    assert run(line, "finish").returncode == 2
    assert view.read_text() == BLANKET
    assert not (tmp_path / "abstract_exact_receipt.json").exists()
