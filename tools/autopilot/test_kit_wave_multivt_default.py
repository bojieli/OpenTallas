"""TOOL-MULTIVT 11-29 (COORD ruling 506f8ff): OT_MULTIVT=lvt+slvt is the wave / private gen-env default for unclosed types of
s81, s81_head, qwen_compute and qwen_kvsys; signed (counted_items), hbm, an explicit value and the die opt-out are untouched."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW


def cfg(die="s81", **d):
    return {"dies": {die: dict({"event": "e"}, **d)}}


def test_default_on_for_unclosed_types_of_the_four_dies():
    for die in ("s81", "s81_head", "qwen_compute", "qwen_kvsys"):
        assert KW.wave_gen_env(cfg(die), die, "t1").get("OT_MULTIVT") == "lvt+slvt"


def test_signed_hbm_explicit_and_opt_out_untouched():
    assert "OT_MULTIVT" not in KW.wave_gen_env(cfg("hbm"), "hbm", "t1")
    assert "OT_MULTIVT" not in KW.wave_gen_env(cfg(counted_items=["t1"]), "s81", "t1")
    assert "OT_MULTIVT" not in KW.wave_gen_env(cfg(counted_items=["t1"]), "s81", "t1__strip_N")   # a signed type's strip piece
    assert "OT_MULTIVT" not in KW.wave_gen_env(cfg(multivt_default=False), "s81", "t1")
    assert KW.wave_gen_env(cfg(item_env={"t1": {"OT_MULTIVT": "lvt"}}), "s81", "t1")["OT_MULTIVT"] == "lvt"
    assert KW.wave_gen_env(cfg(item_env={"t1": {"OT_MULTIVT": "off"}}), "s81", "t1")["OT_MULTIVT"] == "off"
    assert "OT_MULTIVT" not in KW.wave_gen_env(cfg(item_env={"t1": {"OT_MULTIVT": None}}), "s81", "t1")
    assert "OT_MULTIVT" not in KW.wave_gen_env(cfg(die_gen_env={"OT_MULTIVT": None}), "s81", "t1")


def test_private_spec_captured_before_the_default_is_not_stale():
    c = cfg()
    base = {k: v for k, v in KW.wave_gen_env(c, "s81", "t1").items() if k not in ("OT_MULTIVT", "OT_TAP_ASSIGN")}  # other die defaults (stops-off cell waiver)
    old = {"private": {"wave_env": dict(base)}, "die": "s81", "item": "t1"}
    assert KW.private_spec_stale(old, cfg=c) == ""
    new = {"private": {"wave_env": dict(base, OT_MULTIVT="lvt+slvt")}, "die": "s81", "item": "t1"}
    assert KW.private_spec_stale(new, cfg=c) == ""
    gone = {"private": {"wave_env": {"OT_MULTIVT": "lvt+slvt"}}, "die": "s81", "item": "t1"}
    assert "stale" in KW.private_spec_stale(gone, cfg=cfg(multivt_default=False))
