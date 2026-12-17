"""TEST-FIX 10-25: tools/die_plan pytest preconditions.

1. tools/die_plan is on sys.path for every test module, so a module that imports a sibling test helper
   (test_tapbal_grt -> test_flow_hold_basis) also passes when run on its own, not only after a module that
   happened to insert the path first.
2. The kit generators read Tcl from physical/common_flow (clock_family.tcl, die_constant_cells.tcl, ...).  A sparse
   checkout without it (e.g. `sparse-checkout set --cone tools physical/die_plan ...`) turned 20 kit tests into
   FileNotFoundError on 2026-10-25 and looked like a main regression.  Stop the session at once with one clear
   error instead (fail closed, nothing is skipped).  The remedy is to ADD the missing directory to whatever cone
   you already have, not to replace that cone with a wider one: this file used to advise `tools physical rtl`,
   which pulls in physical/die_plan (206 MB of plan artefacts) and hands back most of the space a sparse checkout
   saves, while still reading to the lane as "you have complied".

   SCOPE, measured 2026-12-16: REQUIRED_DIRS is what this guard can CHECK (an import-time requirement), and
   satisfying it is enough for the plan-transform and kit-generator tests.  It is NOT enough to collect the whole
   tools/die_plan suite: on a tools/die_plan + tools/die_trial + tools/autopilot + physical/common_flow cone, 45
   modules still fail collection with raw FileNotFoundError, needing FULL_SUITE_DIRS as well.  150 of the 2418
   top-level test_*.py reference physical/die_plan and 15 reference rtl/common, so a full-suite lane genuinely
   needs a wide cone -- the old `tools physical rtl` advice was over-broad only as THIS guard's remedy, and was
   defensible as whole-suite guidance.  Both answers are therefore in the raised text, distinguished, because a
   lane running one test and a lane running the suite need different cones and only the error reaches either.
   FULL_SUITE_DIRS is still not GATED (those paths are read at run time, so their absence is not detectable here);
   it is reported.  Gating them is a separate change.
"""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

# DIEPLAN-DEPS-1124 (COORD, KV-RSTREACH: 4 test_bind_stream tests "fail on main"): gen_phys imports tools/autopilot/goal_table.py at
# import time (149a58c42d0), so a cone with tools/die_plan but not tools/autopilot failed the yosys bind tests with ModuleNotFoundError.
REQUIRED_DIRS = ("physical/common_flow", "tools/autopilot")

# What the guard CANNOT check but the raised text must still say.  REQUIRED_DIRS is an import-time requirement, so
# its absence is detectable here; these are read at RUN time by individual modules (data files, hardcoded runner
# paths, sibling source text), so a session that satisfies REQUIRED_DIRS still dies on them with a raw
# FileNotFoundError.  Measured 2026-12-16 from the 45 modules that fail collection on a tools/die_plan +
# tools/die_trial + tools/autopilot + physical/common_flow cone; 150 of the 2418 top-level test_*.py reference
# physical/die_plan and 15 reference rtl/common, so the full suite genuinely needs a wide cone.
#
# This list is in the ERROR TEXT, not only the docstring above, because a lane that hits the error does not read
# the docstring -- the raised text is the only thing that reaches it.  Naming only REQUIRED_DIRS left a full-suite
# lane still red, and steered it OFF the broad cone that works: under-broad advice fails later and less legibly
# than over-broad advice.
FULL_SUITE_DIRS = ("physical/die_plan", "rtl/common", "tools/fleet", "tools/dft", "tools/qwen_static_kv")


def pytest_sessionstart(session):
    missing = [d for d in REQUIRED_DIRS if not (ROOT / d).is_dir()]
    if missing:
        absent_suite = [d for d in FULL_SUITE_DIRS if not (ROOT / d).is_dir()]
        msg = [f"tools/die_plan tests need {missing} in the checkout at {ROOT} (sparse checkout too narrow?).",
               f"For THIS test run: `git -C {ROOT} sparse-checkout add {' '.join(missing)}`"
               " -- `add`, not `set`, which would replace the cone you already have."]
        if absent_suite:
            msg.append("For the FULL tools/die_plan suite that is NOT enough: it additionally needs "
                       f"{absent_suite}, read at run time (data files, hardcoded runner paths, sibling source "
                       "text), so a narrower cone dies later with a raw FileNotFoundError instead of this "
                       f"message -- `git -C {ROOT} sparse-checkout add {' '.join(missing + absent_suite)}`"
                       " (physical/die_plan alone is ~206 MB; that cost is real and is why this is stated as a"
                       " choice rather than silently required).")
        raise pytest.UsageError(" ".join(msg))


@pytest.fixture(autouse=True)
def _lec_rawprefix_wall_off(monkeypatch):
    """LEC-RAWPREFIX-BOUND (DIE-HBM-61/LEC 11-03): the raw prefix sweep's wall-clock backstop is off in tests
    (OT_LEC_RAWPREFIX_S=0), so no test result depends on host load; the deterministic AND-node cap stays at its
    default.  A test that checks the wall bound sets or deletes the variable itself."""
    monkeypatch.setenv("OT_LEC_RAWPREFIX_S", "0")


@pytest.fixture(autouse=True)
def _pre_crash_warn_for_toy_plans(monkeypatch):
    """P-FALSE-GREEN-1126 (HEAD-INT-R2): plan_gate_pre.check() now turns a crashed check (WARN ...-UNCHECKED <Exception>) into a FAIL.
    The fixture plans of the PRE tests are deliberately minimal ({"die": "x"}), so estimators crash on them by construction; those tests
    judge the finding classes they build, so they run with the old WARN (OT_PRE_CRASH_WARN=1).  test_false_green_r2.py tests the
    promotion itself and passes env explicitly / removes the variable."""
    monkeypatch.setenv("OT_PRE_CRASH_WARN", "1")


@pytest.fixture(autouse=True)
def _row_gate_preflight_off(monkeypatch):
    """FLOW-RESUME 12-06: row_gate.main() runs the gate pre-flight (gate_preflight.py) first; the row-gate unit tests drive main() with stub
    rt / source trees, so it is off here.  test_gate_preflight.py turns it on (monkeypatch.delenv) and tests it against a full stub rt."""
    monkeypatch.setenv("OT_ROW_GATE_PREFLIGHT", "0")


@pytest.fixture
def low_stack_optin(monkeypatch):
    """LAYER-DEFAULT 12-17: NOT autouse.  A test that drives the generator or the exported run script on a fake M7 kit and is not about the
    stack ceiling asks for this by name: it records the documented low-stack override (OT_ALLOW_LOW_STACK=1 + reason) and skips the stack13 patch.
    A test about the ceiling must not use it; test_kit_preflight.py::test_runner_refuses_low_stack_kit_without_optin runs without it."""
    monkeypatch.setenv("OT_GEN_STACK13", "0")
    monkeypatch.setenv("OT_ALLOW_LOW_STACK", "1")
    monkeypatch.setenv("OT_ALLOW_LOW_STACK_REASON", "test opt-in: fake M7 kit, test not about the ceiling")
