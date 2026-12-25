"""SIGN-S81 1224 PR4 class A: a one-bit vector clock port is the database port 'X[0]'; the kit SDC must say so (and only so).
    python3 -m pytest -q tools/die_plan/test_sdc_bit0.py"""
import json
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402
import schema  # noqa: E402
import sdc_bit0  # noqa: E402
import sdc_lint  # noqa: E402

TINY = json.loads((HERE / "examples" / "tiny_plan.json").read_text())


def test_one_bit_vectors_from_pin_names():
    assert sdc_bit0.one_bit_vectors(["ck[0]", "rs[0]", "d[0]", "d[1]", "scalar", "x[1]"]) == {"ck", "rs"}
    assert sdc_bit0.one_bit_vectors(["ck", "ck[0]"]) == frozenset()            # a scalar of that name exists: not a vector
    assert sdc_bit0.one_bit_vectors([]) == frozenset()


def test_bit0_get_ports_rewrites_only_bare_one_bit_tokens():
    t = ("create_clock -name clk -period 833 [get_ports {clk clk_t1}]\n"
         "create_clock -name f -period 833 [get_ports f_in]\n"
         "set_input_delay -min 1 -clock vclk [get_ports {d[*] f_in[0]}]\n"
         "# OT_FWD_RING_INPUTS f_in d[*] f_in\n"
         "set_load 2 [get_ports {scalar}]\n")
    o = sdc_bit0.bit0_get_ports(t, {"clk", "f_in"})
    assert "[get_ports {clk[0] clk_t1}]" in o
    assert "[get_ports {f_in[0]}]\n" in o                                      # bare token braced (a bare X[0] is a Tcl command substitution)
    assert "{d[*] f_in[0]}" in o                                               # an existing bit select is not doubled
    assert "# OT_FWD_RING_INPUTS f_in d[*] f_in\n" in o                       # comment tags other tools parse stay as written
    assert "{scalar}" in o
    assert sdc_bit0.bit0_get_ports(t, frozenset()) is t                        # nothing applies: the very same text


def _plan_with_edge_clock():
    raw = json.loads(json.dumps(TINY))
    w, h = raw["partition_types"]["src"]["outline_um"]
    raw["partition_types"]["src"].setdefault("clock", {})["edge_clocks"] = [{"port": "fclk_in_x_i", "tap_um": [w / 2, h / 2], "period_mult": 1}]
    return schema.Plan(raw)


def test_gen_phys_sdc_writes_one_bit_clock_ports_as_bit0():
    P = _plan_with_edge_clock()
    pins = gen_phys.type_pins(P, "src")
    plain = gen_phys.sdc(P, "src", pins)
    assert plain == gen_phys.sdc(P, "src", pins, frozenset())                  # default = unchanged bytes
    assert "[get_ports fclk_in_x_i]" in plain and "{clk clk_t1" in plain
    s = gen_phys.sdc(P, "src", pins, frozenset({"clk", "fclk_in_x_i"}))
    assert "[get_ports {fclk_in_x_i[0]}]" in s
    assert "[get_ports {clk[0] clk_t1" in s
    # exactly those lines differ
    d = [(a, b) for a, b in zip(plain.splitlines(), s.splitlines()) if a != b]
    assert len(d) == 2 and len(plain.splitlines()) == len(s.splitlines())


def test_data_ports_are_never_rewritten(monkeypatch):
    # sdc_lint judges data buses by bus name (a per-bit X[0] delay trips its per-bit rules): only CLOCK ports take [0]
    P = _plan_with_edge_clock()
    pins = gen_phys.type_pins(P, "src")
    assert "arst_n" not in gen_phys.clock_port_names(P, "src") and "clk" in gen_phys.clock_port_names(P, "src")
    monkeypatch.setattr(gen_phys, "edge_cdc_sdc", lambda P_, tn_: "set_load 2 [get_ports {arst_n}]\nset_load 2 [get_ports clk]\n")
    s = gen_phys.sdc(P, "src", pins, frozenset({"arst_n", "clk"}))
    assert "set_load 2 [get_ports {arst_n}]\n" in s and "set_load 2 [get_ports {clk[0]}]\n" in s


def test_kit_lint_accepts_the_bit0_spelling():
    P = _plan_with_edge_clock()
    s = gen_phys.sdc(P, "src", gen_phys.type_pins(P, "src"), frozenset({"clk", "fclk_in_x_i"}))
    ctx = sdc_lint.kit_context(P, "src")
    assert sdc_lint.lint(s, **ctx) == []
    assert sdc_lint.lint(gen_phys.sdc(P, "src", gen_phys.type_pins(P, "src")), **ctx) == []


def test_kit_bit0_ports_reads_the_staged_top(tmp_path):
    (tmp_path / "rtl").mkdir()
    t = {"module": "top_x"}
    assert gen_phys.kit_bit0_ports(tmp_path, t) == frozenset()                 # no staged top: nothing
    (tmp_path / "rtl" / "top_x.sv").write_text("module top_x (\n  input  wire [0:0] fclk_in_x_i,\n  input clk,\n  output [3:0] q\n);\nendmodule\n")
    assert gen_phys.kit_bit0_ports(tmp_path, t) == {"fclk_in_x_i"}             # scalar clk and the 4-bit q stay whole


def test_kit_writer_passes_the_staged_one_bit_ports(monkeypatch):
    # write_type_kit must hand kit_bit0_ports(...) to sdc(): the kit's constraint.sdc and its lint context agree
    P = schema.Plan(json.loads(json.dumps(TINY)))
    seen = []
    monkeypatch.setattr(gen_phys, "kit_bit0_ports", lambda kd, t: seen.append((Path(kd).name, t["module"])) or frozenset({"clk"}))
    with tempfile.TemporaryDirectory() as d:
        kd = gen_phys.write_type_kit(P, "src", d, [])
        sdc = (kd / "constraint.sdc").read_text()
        assert seen and "[get_ports {clk[0] clk_t1" in sdc
        assert sdc_lint.lint_kit_files(kd) == []
