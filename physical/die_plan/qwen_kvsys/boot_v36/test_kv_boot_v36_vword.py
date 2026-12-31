"""KV V words: a changed internal vport -> pv2 edge is priced only by the bound die's per-bank V-D-H rule (V = header +
command).  Without that price, or with a rule that fails, kv_boot_v36 refuses the image."""
import importlib.util
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("kv_boot_v36", HERE / "kv_boot_v36.py")
KB = importlib.util.module_from_spec(spec)
spec.loader.exec_module(KB)

PASS = dict(verdict="PASS", banks=512, bad=0, coverage=dict(complete=True))
FAIL = dict(verdict="FAIL", banks=512, bad=1, coverage=dict(complete=True))


def inner(sink, port, source, asb, bnd):
    part = "pv_N_1"
    return dict(id=f"INNER:{part}:{sink}.{port}<-{source}@{asb}", kind="intra", sink=sink, sink_part=part, src_part=part,
                sink_port=port, source=source, asbuilt_stages=asb, landed_stages=bnd, lane=f"INNER:{part}")


def groups(tmp_path, rows):
    f = tmp_path / "bus_groups.json"
    f.write_text(json.dumps(dict(landing=[], internal=rows)))
    return f


V = inner("native_composite_pv_N_1_pvg0_p1", "s0__pv2", "vport_EN_2.out_v_lo", 73, 202)
OTHER = inner("native_composite_pv_N_1_pvg0_p1", "s0__pe2", "vport_EN_2.out_v_lo", 3, 9)


def test_v_word_edge_is_unpriced_without_the_rule(tmp_path):
    G = KB.Groups(groups(tmp_path, [V]))
    with pytest.raises(ValueError, match="Unpriced changed INNER edges"):
        G.require_inner_priced()


def test_v_word_edge_priced_when_the_bound_die_passes(tmp_path):
    G = KB.Groups(groups(tmp_path, [V]))
    rec = KB.price_v_words(G, tmp_path, check=lambda d: (PASS, {}))
    assert rec["edges"] == 1
    G.require_inner_priced()


def test_v_word_edge_refused_when_the_bound_die_fails(tmp_path):
    G = KB.Groups(groups(tmp_path, [V]))
    with pytest.raises(ValueError, match="V-D-H check FAIL"):
        KB.price_v_words(G, tmp_path, check=lambda d: (FAIL, {"V:1": 1}))
    with pytest.raises(ValueError, match="Unpriced"):
        G.require_inner_priced()


def test_other_changed_edges_stay_unpriced(tmp_path):
    G = KB.Groups(groups(tmp_path, [V, OTHER]))
    KB.price_v_words(G, tmp_path, check=lambda d: (PASS, {}))
    with pytest.raises(ValueError, match="s0__pe2"):
        G.require_inner_priced()


def landing_v(sink="native_composite_pv_N_1_pvg0_p1", port="s0__pv2"):
    """a bind whose only V member is a CROSSING one: no internal edge at all"""
    return [dict(sink=sink, sink_part="pv_N_1", src_part="pv_N_0",
                 members=[dict(sink_port=port, source="vport_EN_2.out_v_lo", asbuilt_stages=73, bound_stages=202,
                               landed_stages=202, lane="L1", sink_bits=[[0, 127]])])]


def test_crossing_only_v_bind_is_checked_and_refused_on_fail(tmp_path):
    f = tmp_path / "bus_groups.json"
    f.write_text(json.dumps(dict(landing=landing_v(), internal=[])))
    G = KB.Groups(f)
    with pytest.raises(ValueError, match="V-D-H check FAIL"):
        KB.price_v_words(G, tmp_path, check=lambda d: (FAIL, {"V:1": 1}))
    assert KB.price_v_words(G, tmp_path, check=lambda d: (PASS, {}))["edges"] == 0


def test_crossing_only_v_bind_through_the_real_check(tmp_path):
    """the real r8 rule on the synthetic pair side of its own test: V words off their commands, so no image"""
    sys.path.insert(0, str(KB.ROOT / "physical/die_plan/qwen_kvsys/r8"))
    import test_kv_pv_v_pads as F
    import hashlib
    F.write(tmp_path, F.landing())
    net = tmp_path / "die.v"
    net.write_text(F.netlist())
    (tmp_path / "asbuilt_sources.json").write_text(json.dumps(dict(sha256={str(net): hashlib.sha256(net.read_bytes()).hexdigest()})))
    G = KB.Groups(tmp_path / "bus_groups.json")
    assert not G.inner
    with pytest.raises(ValueError, match="V-D-H check FAIL"):
        KB.price_v_words(G, tmp_path, groups=tmp_path / "bus_groups.json")


def test_bind_dir_must_hold_the_given_bus_groups(tmp_path):
    f = groups(tmp_path, [V])
    other = tmp_path / "other"
    other.mkdir()
    groups(other, [inner("native_composite_pv_N_1_pvg0_p1", "s0__pv2", "vport_EN_2.out_v_lo", 73, 203)])
    with pytest.raises(ValueError, match="does not hold the bus groups"):
        KB.price_v_words(KB.Groups(f), other, check=lambda d: (PASS, {}), groups=f)


def test_no_v_word_edge_runs_no_check(tmp_path):
    G = KB.Groups(groups(tmp_path, [inner("kvpc_EN_5", "i_grp", "slg_EN_5.o_pc1", 1, 3)]))
    assert KB.price_v_words(G, tmp_path, check=lambda d: pytest.fail("checked")) is None


class Past(Exception):
    pass


@pytest.mark.parametrize("result,expect", [(PASS, Past), (FAIL, ValueError)])
def test_prep_applies_the_rule(tmp_path, monkeypatch, result, expect):
    """red control for the call in prep(): without it the PASS case stops at 'Unpriced changed INNER edges'"""
    (tmp_path / "rs.json").write_text(json.dumps(dict(buses=[])))
    (tmp_path / "model.json").write_text(json.dumps(dict(static_schedule=dict(paths={}))))
    groups(tmp_path, [V])
    monkeypatch.setattr(KB, "v_word_check", lambda d: (result, {}))
    sys.path.insert(0, str(KB.ROOT / "tools/qwen_kv_die"))
    import kv_static_params as KP

    def past(*a, **k):
        raise Past
    monkeypatch.setattr(KP, "schedule", past)
    a = SimpleNamespace(out=str(tmp_path / "out"), groups=str(tmp_path / "bus_groups.json"), core_splits=None,
                        rs=str(tmp_path / "rs.json"), model=str(tmp_path / "model.json"), pv_result_calendar=None)
    with pytest.raises(expect):
        KB.prep(a)
