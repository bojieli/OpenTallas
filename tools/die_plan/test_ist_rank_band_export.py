"""TOOL-STAGEBAL 11-29: the RANK-BAND and stage-balancer driver knobs reach the flow container (gen env -> config.mk export).
OT_IST_RANK_BAND=1 on the sle_su_l1 A/B was recorded in kit_env_provenance but never exported: gen_knobs() scanned only
RELAY_TCL of kit_istations, not TCL_HEAD where the band procs live, so the B arm placed bit-identical to A."""
import re
from pathlib import Path

import gen_phys as G
import kit_istations as KI

BAND = ("OT_IST_RANK_BAND", "OT_IST_BAND_MIN_BITS", "OT_IST_BAND_TR_PER_UM", "OT_IST_BAND_UTIL", "OT_IST_BAND_STEPS")


def test_band_knobs_detected():
    assert set(BAND) <= set(G.gen_knobs())


def test_band_default_off_emits_nothing(monkeypatch):
    for k in BAND:
        monkeypatch.delenv(k, raising=False)
    assert not [ln for ln in G.gen_knob_cfg([]) if "OT_IST_" in ln and "BAND" in ln]


def test_band_set_is_exported(monkeypatch):
    monkeypatch.setenv("OT_IST_RANK_BAND", "1")
    monkeypatch.setenv("OT_IST_BAND_UTIL", "0.5")
    cfg = G.gen_knob_cfg([])
    assert "export OT_IST_RANK_BAND = 1" in cfg and "export OT_IST_BAND_UTIL = 0.5" in cfg


def test_stagebal_driver_knobs_copied():
    assert {"OT_STAGEBAL_DRIVER", "OT_STAGEBAL_DRIVER_PORT_RE"} <= set(G.STAGE_BALANCE_KNOBS)


def test_only_band_knobs_are_new():
    """the wider scan adds no knob beyond the band set (no other wave-env value starts reaching the flow)"""
    old = set(re.findall(r"::env\((OT_\w+)\)", KI.RELAY_TCL))
    for f in Path(G.__file__).parent.glob("*.tcl"):
        old |= set(re.findall(r"::env\((OT_\w+)\)", f.read_text(errors="ignore")))
    assert set(G.gen_knobs()) - old <= set(BAND)
