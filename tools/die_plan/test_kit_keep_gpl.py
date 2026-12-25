"""KV-KITS-5 10-27: every generated kit carries the shared keep-register canonicalize hook (SYNTH_CANONICALIZE_TCL =
physical/common_flow/ot_keep_regs.tcl, COORD sys_c LEC ruling); --gpl-plain TYPES puts pure-FT corridor kits on
plain-wirelength GPL (GPL_ROUTABILITY_DRIVEN=0 / GPL_TIMING_DRIVEN=0) and refuses a type without ft slots.
    python3 -m pytest -q tools/die_plan/test_kit_keep_gpl.py"""
import json
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen  # noqa: E402
import gen_phys  # noqa: E402
import schema  # noqa: E402

TINY = HERE / "examples" / "tiny_plan.json"


def _P():
    return schema.Plan(json.loads(TINY.read_text()))


def test_kit_has_keep_regs_hook_and_its_helpers():
    with tempfile.TemporaryDirectory() as d:
        kd = gen_phys.write_type_kit(_P(), "mid", d, [])
        cfg = (kd / "config.mk").read_text()
        assert "export SYNTH_CANONICALIZE_TCL = /work/ot_keep_regs.tcl" in cfg
        src = HERE.parents[1] / "physical" / "common_flow"
        for f in gen_phys.KEEP_REGS_HOOK:
            assert (kd / f).read_bytes() == (src / f).read_bytes(), f
        assert "GPL_ROUTABILITY_DRIVEN" not in cfg and "GPL_TIMING_DRIVEN" not in cfg   # default unchanged


def test_gpl_plain_ft_corridor_kit():
    with tempfile.TemporaryDirectory() as d:
        cfg = (gen_phys.write_type_kit(_P(), "mid", d, [], gpl_plain=True) / "config.mk").read_text()
        assert "export GPL_ROUTABILITY_DRIVEN = 0" in cfg and "export GPL_TIMING_DRIVEN = 0" in cfg


def test_gpl_plain_refuses_type_without_ft_slots():
    with tempfile.TemporaryDirectory() as d:
        with pytest.raises(ValueError, match="pure-FT corridor"):
            gen_phys.write_type_kit(_P(), "src", d, [], gpl_plain=True)


def test_gen_phys_cli_gpl_plain_only_named_types():
    with tempfile.TemporaryDirectory() as d:
        assert gen.main(["phys", str(TINY), "--out", d, "--types", "mid,sink", "--gpl-plain", "mid", "--trial"]) == 0
        mid = (Path(d) / "mid" / "config.mk").read_text()
        sink = (Path(d) / "sink" / "config.mk").read_text()
        assert "GPL_ROUTABILITY_DRIVEN = 0" in mid and "GPL_ROUTABILITY_DRIVEN" not in sink
        assert "SYNTH_CANONICALIZE_TCL = /work/ot_keep_regs.tcl" in sink


def _kit_cfg(tn, **kw):
    with tempfile.TemporaryDirectory() as d:
        return (gen_phys.write_type_kit(_P(), tn, d, [], **kw) / "config.mk").read_text()


def test_gpl_plain_optin_off_is_byte_identical(monkeypatch):
    """OT_GPL_PLAIN_OPTIN unset or falsy: a type without ft_slots writes the same config.mk as the unmodified path (no GPL lines)"""
    monkeypatch.delenv("OT_GPL_PLAIN_OPTIN", raising=False)
    base = _kit_cfg("src")
    for off in ("", "0", "off", "no"):
        monkeypatch.setenv("OT_GPL_PLAIN_OPTIN", off)
        assert _kit_cfg("src") == base, off
    assert "GPL_ROUTABILITY_DRIVEN" not in base


def test_gpl_plain_optin_on_plain_gpl_for_non_ft_type(monkeypatch):
    monkeypatch.setenv("OT_GPL_PLAIN_OPTIN", "1")
    cfg = _kit_cfg("src")
    assert "export GPL_ROUTABILITY_DRIVEN = 0" in cfg and "export GPL_TIMING_DRIVEN = 0" in cfg
    assert "GPL_KEEP_OVERFLOW" not in cfg


def test_gpl_plain_optin_keeps_explicit_refusal(monkeypatch):
    monkeypatch.setenv("OT_GPL_PLAIN_OPTIN", "1")
    with tempfile.TemporaryDirectory() as d:
        with pytest.raises(ValueError, match="pure-FT corridor"):
            gen_phys.write_type_kit(_P(), "src", d, [], gpl_plain=True)


def test_gpl_plain_optin_effective_on_ft_type(monkeypatch):
    """a type WITH ft_slots: the key requests the same plain GPL (two lines + marker); key absent stays plain-free"""
    monkeypatch.delenv("OT_GPL_PLAIN_OPTIN", raising=False)
    base = _kit_cfg("mid")
    assert "GPL_ROUTABILITY_DRIVEN" not in base and MARK not in base
    monkeypatch.setenv("OT_GPL_PLAIN_OPTIN", "1")
    cfg = _kit_cfg("mid")
    assert "export GPL_ROUTABILITY_DRIVEN = 0" in cfg and "export GPL_TIMING_DRIVEN = 0" in cfg and cfg.count(MARK) == 1
    assert cfg != base


def test_gpl_plain_optin_off_is_byte_identical_ft_type(monkeypatch):
    monkeypatch.delenv("OT_GPL_PLAIN_OPTIN", raising=False)
    base = _kit_cfg("mid")
    for off in ("", "0", "off", "no"):
        monkeypatch.setenv("OT_GPL_PLAIN_OPTIN", off)
        assert _kit_cfg("mid") == base, off


MARK = "# OT_GPL_PLAIN_OPTIN=1 effective: plain GPL (opt-in, not the default)"


def test_gpl_plain_optin_marker_only_when_effective(monkeypatch):
    """the counted record: the marker is in config.mk exactly when the opt-in took effect (not off, not explicit --gpl-plain), for types with and without ft_slots"""
    monkeypatch.delenv("OT_GPL_PLAIN_OPTIN", raising=False)
    assert MARK not in _kit_cfg("src")
    monkeypatch.setenv("OT_GPL_PLAIN_OPTIN", "1")
    assert _kit_cfg("src").count(MARK) == 1
    assert _kit_cfg("mid").count(MARK) == 1 and MARK not in _kit_cfg("mid", gpl_plain=True)
