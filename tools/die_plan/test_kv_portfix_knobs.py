"""The as-built die netlist reads the frozen portfix178 copy of the slice, not rtl/ (the manifest's copies win).

A KV_* word added to the RTL slice and not to that copy makes a kv_leaf die plan fail to elaborate (t30kv10, #1994).
Every KV_* parameter and override of each RTL slice module must also be in the frozen copy.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RTL = ROOT / "rtl/dsrom_sys/s81_dv/slice/ot_s81sl_slice.sv"
COPY = ROOT / "physical/die_plan/s81/bind/source_modules/portfix178/ot_s81sl_slice.sv"


def _modules(p):
    t = re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", "", p.read_text(), flags=re.S))
    return {m.group(1): m.group(2) for m in re.finditer(r"\bmodule\s+(\w+)(.*?)\bendmodule\b", t, re.S)}


def _words(body):
    decl = set(re.findall(r"\bparameter\b[^=;()]*?\b(KV_\w+)\s*=", body))
    over = set(re.findall(r"\.(KV_\w+)\s*\(\s*(KV_\w+)", body))
    return decl, over


def test_frozen_slice_copy_declares_and_forwards_every_kv_word():
    rtl, copy = _modules(RTL), _modules(COPY)
    seen = set()
    for name, body in rtl.items():
        decl, over = _words(body)
        if not decl and not over:
            continue
        assert name in copy, "%s is not in the frozen copy" % name
        cdecl, cover = _words(copy[name])
        assert not decl - cdecl, "%s: parameters missing in the frozen copy: %s" % (name, sorted(decl - cdecl))
        assert not over - cover, "%s: overrides missing in the frozen copy: %s" % (name, sorted(over - cover))
        seen |= decl
    assert "KV_XD2" in seen
