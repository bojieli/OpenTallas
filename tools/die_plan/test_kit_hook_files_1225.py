"""HOOK-FILES 12-25 (KV-PV): a kit whose config.mk names a /work hook file it does not have stops in kit_preflight, which run_kit.sh runs before the synthesis container."""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402
import kit_hooks_check as H  # noqa: E402
import kit_preflight as KP  # noqa: E402
import signoff  # noqa: E402

ROWLESS = [(v, f) for f, v in gen_phys.ROWLESS_FILES]
CFG = "export DESIGN_NAME = x\n" + "".join(f"export {v} = /work/{f}\n" for v, f in ROWLESS)


def kit(tmp, cfg=CFG, files=()):
    (tmp / "config.mk").write_text(cfg)
    for f in files:
        (tmp / f).write_text("# hook\n")
    return tmp


def test_the_kv_pv_kit_is_refused_with_every_missing_hook(tmp_path):
    k = kit(tmp_path)
    assert sorted(H.unstaged(k)) == sorted(ROWLESS) and len(ROWLESS) == 3
    err = KP.hook_files(k)
    assert len(err) == 3 and all(any(v in e and f in e for e in err) for v, f in ROWLESS)
    row = KP.check(k)["checks"]["hook_files"]
    assert row["verdict"] == "FAIL" and row["errors"] == err
    kit(tmp_path, files=[f for _, f in ROWLESS])
    assert KP.hook_files(k) == [] and KP.check(k)["checks"]["hook_files"]["verdict"] == "PASS"


@pytest.mark.parametrize("cfg,want", [
    ("export PRE_CTS_TCL = /work/old.tcl\nexport PRE_CTS_TCL = /work/new.tcl\n", []),                      # only the value make uses
    ("override export PRE_CTS_TCL = /work/new.tcl\nexport PRE_CTS_TCL = /work/old.tcl\n", []),
    ("export PRE_CTS_TCL = /work/new.tcl\nexport PRE_CTS_TCL ?= /work/old.tcl\n", []),
    ("export PRE_CTS_TCL = /work/new.tcl\nexport PRE_CTS_TCL = /work/old.tcl\n", [("PRE_CTS_TCL", "old.tcl")]),
    ("export PRE_CTS_TCL := /work/old.tcl   # was /work/gone.tcl\n", [("PRE_CTS_TCL", "old.tcl")]),
    ("export PRE_CTS_TCL ?= /work/old.tcl\n", [("PRE_CTS_TCL", "old.tcl")]),
    ("# export PRE_CTS_TCL = /work/old.tcl\nexport PRE_CTS_TCL =\n", []),
    ("export SET_RC_TCL = $(PLATFORM_DIR)/setRC.tcl\nexport REPORT = /work/later.rpt\n", []),              # platform file; not a hook variable
])
def test_only_the_value_make_ends_up_with_counts(tmp_path, cfg, want):
    assert H.unstaged(kit(tmp_path, cfg, ["new.tcl"])) == want


def test_a_file_the_run_creates_later_is_no_stop(tmp_path):
    # pdn.tcl sources pdn_native.tcl, which the RTL lint step of the same run writes: only the variable's own file must be there at the start
    k = kit(tmp_path, "export PDN_TCL = /work/pdn.tcl\n", ["pdn.tcl"])
    (k / "pdn.tcl").write_text("source /work/pdn_native.tcl\n")
    assert H.missing(k) and H.unstaged(k) == []


def test_the_module_travels_with_kit_preflight(tmp_path):
    assert "kit_hooks_check.py" in signoff.KIT_TOOL_DEPENDENCIES["kit_preflight.py"]
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import kit_flow_refresh
    assert "kit_hooks_check.py" in kit_flow_refresh.IMPORTED["kit_preflight.py"] and b"import kit_hooks_check" in (HERE / "kit_preflight.py").read_bytes()


def test_without_its_sibling_the_check_refuses(tmp_path, monkeypatch):
    monkeypatch.setitem(sys.modules, "kit_hooks_check", None)
    assert "NOT checked" in KP.hook_files(kit(tmp_path))[0]


def test_run_kit_stops_before_any_container(tmp_path):
    k = tmp_path / "kit"
    k.mkdir()
    kit(k)
    signoff.copy_signoff_bundle(k, extra=("kit_preflight.py",))
    fake = tmp_path / "bin"
    fake.mkdir()
    (fake / "docker").write_text('#!/bin/bash\ncase "$*" in *" bash "*) echo "$*" >> "$TEST_KIT/started";; esac\nexit 0\n')
    (fake / "docker").chmod(0o755)
    run = tmp_path / "run.sh"
    run.write_text(gen_phys.RUN_KIT)
    env = {**os.environ, "PATH": f"{fake}:{os.environ['PATH']}", "TEST_KIT": str(k), "OT_LOW_STACK_OK": "1"}
    env.pop("BASH_ENV", None)
    p = subprocess.run(["bash", str(run), str(k), "synth", "16", "2"], env=env, capture_output=True, text=True)
    recs = list(k.glob("kit_preflight_2*.json"))
    assert p.returncode == 10 and "FAIL_PREFLOOR kit_preflight" in (k / "FAIL_PREFLOOR").read_text(), p.stdout + p.stderr
    assert not (k / "started").exists() and len(json.loads(recs[0].read_text())["checks"]["hook_files"]["errors"]) == 3
