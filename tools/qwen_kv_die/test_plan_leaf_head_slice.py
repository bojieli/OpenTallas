"""The chain-head form of the host PC slice follows its source: same release parameters, text = generator output.

DIE-KV 12-25: the head file was generated before the release copies (OT_KV_PC_HOST_RELEASE20 / OT_KV_PC_HBM_RELEASE20) and
the generator stopped at their `ifdef lines, so a head slice left reset one edge before the other slices of its chain.
Cycle check of head against normal slice, with both defines and one mutant a reset: rtl/test/kv_plan_leaves_1023/run.sh.
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_leaf_variants as P  # noqa: E402

HEAD = "qkd_host_pc_slice_die_head"
V = next(v for v in P.VARIANTS if v["name"] == HEAD)
MACROS = {"HOST_RST_RELEASE_COPIES": "OT_KV_PC_HOST_RELEASE20", "HBM_RST_RELEASE_COPIES": "OT_KV_PC_HBM_RELEASE20"}


def test_head_file_and_bench_are_the_generator_output():
    text, ports, params = P.variant(V)
    assert (P.ROOT / P.OUT / f"{HEAD}.sv").read_text() == text
    assert (P.ROOT / P.TBD / f"tb_{HEAD}.sv").read_text() == P.bench(V, ports, params)
    assert (P.ROOT / P.TBD / "run.sh").read_text() == P.run_script()


@pytest.mark.parametrize("defined", [set(), {"OT_KV_PC_HOST_RELEASE20"}, {"OT_KV_PC_HBM_RELEASE20"}, set(MACROS.values())])
def test_head_has_the_defaults_of_the_normal_slice(defined, monkeypatch):
    def values(root, src, module):
        monkeypatch.setattr(P, "ROOT", root)
        return dict(P.default_params(P.extract_one(src, module, defined)[1], {}))
    normal = values(P.ROOT, V["src"], V["module"])
    head = values(P.ROOT, f"{P.OUT}/{HEAD}.sv", HEAD)
    assert head == normal
    for name, macro in MACROS.items():
        assert head[name] == ("20" if macro in defined else "0")


def test_run_script_covers_both_defines_and_a_mutant_per_reset():
    jobs = [ln for ln in P.run_script().split("\n") if ln.startswith(f"job {HEAD}_")]
    both = [ln for ln in jobs if all(f"-D{m}" in ln for m in MACROS.values())]
    assert len(both) == 3
    assert {n for n in MACROS if any(f"-DTB_MUT_{n}" in ln for ln in both)} == set(MACROS)


def write(tmp_path, monkeypatch, params):
    (tmp_path / "m.sv").write_text(f"module m #({params})(\n input wire a, output wire b);\n assign b=a;\nendmodule\n")
    monkeypatch.setattr(P, "ROOT", tmp_path)
    return P.extract("m.sv", "m")[1]


def test_parameter_present_only_with_a_define(tmp_path, monkeypatch):
    ps = write(tmp_path, monkeypatch, "parameter integer A=1\n`ifdef M\n ,parameter integer B=2\n`endif\n")
    assert P.param_lines(ps) == ["    parameter integer A=1", "`ifdef M", "    , parameter integer B=2", "`endif"]


def test_port_that_depends_on_a_define_is_refused(tmp_path, monkeypatch):
    (tmp_path / "m.sv").write_text("module m #(parameter integer A=1)(\n input wire a,\n`ifdef M\n input wire c,\n`endif\n"
                                   " output wire b);\n assign b=a;\nendmodule\n")
    monkeypatch.setattr(P, "ROOT", tmp_path)
    with pytest.raises(AssertionError, match="only parameters"):
        P.extract("m.sv", "m")
