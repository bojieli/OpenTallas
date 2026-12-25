import json
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

TREE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(TREE / "tools/die_plan"))
import kv_base_check as K  # noqa: E402

MOD = dict(module="m", file="rtl/m.sv", sha256="a" * 64)
OLD = dict(MOD, sha256="b" * 64)


def ref(mod=MOD, payload="p"):
    return dict(payload_sha256=payload, rtl_sources=[dict(mod, kind="module")])


@pytest.fixture
def tree(tmp_path, monkeypatch):
    """a tree with the real boot image and constants tools and a declared base"""
    for f in ("tools/qwen_kv_die", "tools/die_plan"):
        (tmp_path / f).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / f).symlink_to(TREE / f)
    t = tmp_path / K.TABLE
    t.parent.mkdir(parents=True)
    t.write_text(json.dumps(dict(
        base=dict(receipt="n30base", vport_bounds=dict(DQ=104, RT=150)),
        references=dict(n30base=dict(payload_sha256="p", modules=[MOD]), main1225=dict(payload_sha256="p", modules=[OLD])))))
    monkeypatch.setenv("OT_KV_VPORT_DQ", "104")
    monkeypatch.setenv("OT_KV_VPORT_RT", "150")
    return tmp_path


def binder(tree, params=None, ab=None, types=None):
    c = NS(path="u/vp", module=K.VPORT, params=dict(DQ="104", RT="150") if params is None else params)
    return NS(base=str(tree), ab=ab or {}, plan=dict(partition_types=types or {}), F=NS(cells=[c]))


def test_matching_base_passes(tree):
    assert K.bind_errors(ref(), binder(tree)) == []
    assert K.main([str(tree)]) == 0


def test_a_tree_without_a_base_is_left_alone(tree):
    t = tree / K.TABLE
    d = json.loads(t.read_text())
    del d["base"]
    t.write_text(json.dumps(d))
    assert K.bind_errors(ref(OLD), binder(tree, params={})) == []
    assert K.record(tree) is None


def test_mains_receipt_is_refused(tree):
    errs = K.bind_errors(ref(OLD), binder(tree))
    assert len(errs) == 1 and "not receipt n30base" in errs[0]


@pytest.mark.parametrize("name", [K.ELASTIC, "-D" + K.ELASTIC, "-D" + K.ELASTIC + "=1"])
@pytest.mark.parametrize("where", ["defines", "lib_defines", "type"])
def test_elastic_is_refused(tree, where, name):
    kw = dict(types={"kv3_pv_v12": dict(verilog_defines=["A", name])}) if where == "type" else dict(ab={where: [name]})
    errs = K.bind_errors(ref(), binder(tree, **kw))
    assert len(errs) == 1 and K.ELASTIC in errs[0]


@pytest.mark.parametrize("params,word", [(dict(DQ="103", RT="150"), "DQ is 103"), (dict(RT="150"), "DQ is RTL default"),
                                         (dict(DQ="104", RT="149"), "RT is 149")])
def test_wrong_bound_in_the_netlist(tree, params, word):
    errs = K.bind_errors(ref(), binder(tree, params))
    assert len(errs) == 1 and word in errs[0] and "u/vp" in errs[0]


@pytest.mark.parametrize("var,val", [("OT_KV_VPORT_DQ", "103"), ("OT_KV_VPORT_DQ", None), ("OT_KV_VPORT_RT", "149")])
def test_wrong_bound_in_environment_and_tools(tree, monkeypatch, var, val):
    monkeypatch.setenv(var, val) if val else monkeypatch.delenv(var)
    errs = K.bind_errors(ref(), binder(tree))
    assert len(errs) == 3 and {"environment", "boot image", "constants"} == {w for e in errs for w in ("environment", "boot image", "constants") if w in e}
    assert K.main([str(tree)]) == 1


def test_no_vport_in_the_netlist(tree):
    b = binder(tree)
    b.F.cells = []
    assert any("no " + K.VPORT in e for e in K.bind_errors(ref(), b))


@pytest.mark.parametrize("dq,rt,bad", [(104, 150, 0), (105, 150, 1), (104, 151, 1), (-1, 150, 1)])
def test_constants_values(dq, rt, bad):
    for doc in ({"VPORT_DQ": {"value": {"a": dq, "b": 0}}, "VPORT_RT": {"value": {"a": rt}}},
                [{"name": "VPORT_DQ", "value": {"a": dq}}, {"name": "VPORT_RT", "value": [rt]}]):
        assert len(K.constants_errors(doc, dict(DQ=104, RT=150))) == bad
    assert len(K.constants_errors({}, dict(DQ=104, RT=150))) == 2


def test_the_source_guard_calls_it():
    """the check is only a stop if the bind's guard runs it"""
    src = (TREE / "tools/die_plan/split_source_guard.py").read_text()
    assert "KBC.bind_errors(reference, b)" in src
