"""A hard child's recipe must build the source its signed view was built from (S81-LEAF-LIBS 2026-12-25).

ot_s81sl_cap_tr was signed with OT_S81_CAP_TR_FACE_REGS, but the recipe did not carry the define: the regenerated kit
gave another netlist and failed FACE_GUARD on 17 of 347 port bits.  The first test compares every signed view that
records its defines with the recipe.  The second one compares a synthesised kit with the signed netlist; it needs a kit
(OT_CAP_TR_KIT=<kit folder after `run_kit.sh KIT synth`>), because synthesis does not run under pytest.  Generate that
kit from the signing commit 2b99abb3bd5: main's synthesis hooks changed since (main 2d5618fe37a8 gives 5bc07de7dbb7)."""
import hashlib
import json
import os
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
CONTRACTS = sorted((HERE.parent / "views").glob("*/ot_*/source_contract.json"))
CAP_TR_NETLIST = "3d295ddde046f5eb3028e67695ff2a55e5384895649c39b0e24b547a4a7870f0"


def built_defines(recipe):
    """the defines the generator puts into VERILOG_DEFINES: spec.json first, then the recipe"""
    spec = json.loads((ROOT / recipe["ref_tile"] / "spec.json").read_text())
    return set(spec.get("defines", []) or []) | set(recipe.get("defines", []) or [])


def test_the_three_signed_contracts_are_found():
    assert {"ot_s81sl_cap_ed", "ot_s81sl_cap_ld", "ot_s81sl_cap_tr"} <= {p.parent.name for p in CONTRACTS}


@pytest.mark.parametrize("path", CONTRACTS, ids=lambda p: p.parent.name)
def test_recipe_has_the_defines_of_the_signed_view(path):
    contract = json.loads(path.read_text())
    recipe = json.loads((HERE / "recipes.json").read_text())[contract["module"]]
    assert built_defines(recipe) == set(contract["defines"]) - {"SYNTHESIS"}


def test_cap_tr_netlist_is_the_signed_one():
    kit = os.environ.get("OT_CAP_TR_KIT")
    if not kit:
        pytest.skip("OT_CAP_TR_KIT not set: no synthesised kit to compare")
    nets = list(Path(kit).glob("run/results/asap7/*/base/1_synth.v"))
    assert len(nets) == 1, nets
    assert hashlib.sha256(nets[0].read_bytes()).hexdigest() == CAP_TR_NETLIST
