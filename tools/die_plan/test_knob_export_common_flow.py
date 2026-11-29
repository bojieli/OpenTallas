"""SHARED-GATES 11-29, P-KNOB-NOT-EXPORTED: gen_knobs() also scans the kit flow hooks of physical/common_flow (clk_leaf_repeat, cg_pushdown, ot_rst_copies, ...):
a knob they read as ::env(OT_X) and a gen env sets reaches config.mk; unset = byte-equal kit."""
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_phys  # noqa: E402

CF = Path(gen_phys.__file__).resolve().parents[2] / "physical" / "common_flow"


def test_common_flow_tcl_knobs_are_gen_knobs():
    names = set(gen_phys.gen_knobs())
    for k in ("OT_CLK_LEAF_MAX_UM", "OT_RST_COPIES_MAX", "OT_CG_K", "OT_DTSH_CL_ITERS"):
        assert k in names, k


def test_set_knob_is_exported_and_unset_is_byte_equal(monkeypatch):
    for k in gen_phys.gen_knobs():
        monkeypatch.delenv(k, raising=False)
    assert gen_phys.gen_knob_values() == {}
    monkeypatch.setenv("OT_CLK_LEAF_MAX_UM", "300")
    assert gen_phys.gen_knob_values() == {"OT_CLK_LEAF_MAX_UM": "300"}


def test_every_common_flow_env_read_is_a_gen_knob_or_set_by_the_flow_or_skipped():
    import re
    names = set(gen_phys.gen_knobs())
    own = set(re.findall(r"""(?:export\s+|["'])(OT_\w+)""", Path(gen_phys.__file__).read_text()))
    rd, st = {}, set()
    for f in sorted(CF.glob("*.tcl")):
        t = f.read_text(errors="ignore")
        for k in re.findall(r"::env\((OT_\w+)\)", t):
            rd.setdefault(k, f.name)
        st |= set(re.findall(r"set\s+::env\((OT_\w+)\)", t))        # a knob some hook assigns itself is not a gen-env knob (gen_knobs: rd - st)
    bad = [f"{f}:{k}" for k, f in sorted(rd.items())
           if k not in st and k not in names and k not in own and k not in gen_phys.GEN_KNOB_SKIP and not k.startswith(gen_phys.GEN_KNOB_SKIP_PREFIX)]
    assert not bad, bad
