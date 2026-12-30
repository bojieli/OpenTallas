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
    assert K.bind_errors(ref(), binder(tree)) == [] == K.port_errors(binder(tree))
    assert K.main([str(tree)]) == 0


def test_a_tree_without_a_base_is_left_alone(tree):
    t = tree / K.TABLE
    d = json.loads(t.read_text())
    del d["base"]
    t.write_text(json.dumps(d))
    assert K.bind_errors(ref(OLD), binder(tree, params={})) == [] == K.port_errors(binder(tree, params={}))
    assert K.record(tree) is None


def test_mains_receipt_is_refused(tree):
    errs = K.bind_errors(ref(OLD), binder(tree))
    assert len(errs) == 1 and "not receipt n30base" in errs[0]


HB, KST2 = "bind/hb.v.gz", "bind/kst2.v.gz"


@pytest.fixture
def two(tree):
    """a base with a second netlist that has its own receipt"""
    t = tree / K.TABLE
    d = json.loads(t.read_text())
    d["base"]["receipts_by_netlist"] = {HB: "hub"}
    d["references"]["hub"] = dict(payload_sha256="q", modules=[MOD])
    t.write_text(json.dumps(d))
    return tree


def test_each_netlist_takes_only_its_own_receipt(two):
    hub, base = ref(payload="q"), ref()
    assert K.bind_errors(hub, binder(two, ab=dict(netlist=[HB]))) == [] == K.bind_errors(base, binder(two, ab=dict(netlist=[KST2])))
    assert K.bind_errors(hub, binder(two, ab=dict(netlist=HB))) == [] == K.bind_errors(base, binder(two))
    for reference, net, word in ((base, [HB], "not receipt hub"), (hub, [KST2], "not receipt n30base"), (hub, None, "not receipt n30base"),
                                 (hub, [HB, KST2], "different receipts"), (ref(OLD, "q"), [HB], "not receipt hub")):
        errs = K.bind_errors(reference, binder(two, ab=dict(netlist=net)))
        assert len(errs) == 1 and word in errs[0]


WIDE = dict(module="m", file="rtl/m_w.sv", sha256="c" * 64)


@pytest.fixture
def keyed(two):
    """the netlist's own receipt (hub) plus a keyed one for the same netlist, differing in one module"""
    t = two / K.TABLE
    d = json.loads(t.read_text())
    d["base"]["receipts_by_key"] = {"wide": {"receipt": "hub_w", "netlists": [HB]}}
    d["references"]["hub_w"] = dict(payload_sha256="q", modules=[WIDE])
    t.write_text(json.dumps(d))
    return two


def wide_ref():
    r = ref(payload="q")
    r["rtl_sources"] = [dict(r["rtl_sources"][0], **WIDE)]
    return r


def test_the_key_selects_its_receipt_and_only_for_its_build(keyed):
    narrow, wide = ref(payload="q"), wide_ref()
    plain, asked = dict(netlist=[HB]), {"netlist": [HB], K.KEY: "wide"}
    assert K.bind_errors(wide, binder(keyed, ab=asked)) == []
    # without the key everything resolves as before: the narrow reference passes, the wide one is refused
    assert K.bind_errors(narrow, binder(keyed, ab=plain)) == []
    errs = K.bind_errors(wide, binder(keyed, ab=plain))
    assert len(errs) == 1 and "not receipt hub " in errs[0]
    errs = K.bind_errors(narrow, binder(keyed, ab=asked))
    assert len(errs) == 1 and "not receipt hub_w" in errs[0]


@pytest.mark.parametrize("key", ["Wide", "", None, 1, "hub_w", "wide "])
def test_a_wrong_key_fails_closed(keyed, key):
    for reference in (ref(payload="q"), wide_ref()):
        errs = K.bind_errors(reference, binder(keyed, ab={"netlist": [HB], K.KEY: key}))
        assert len(errs) == 1 and "not a key of this base" in errs[0]


@pytest.mark.parametrize("nets", [None, [], [KST2], [HB, KST2]])
def test_a_key_on_another_netlist_fails_closed(keyed, nets):
    errs = K.bind_errors(wide_ref(), binder(keyed, ab={"netlist": nets, K.KEY: "wide"}))
    assert len(errs) == 1 and "is not for the netlists" in errs[0]


def test_every_key_of_this_tree_names_a_held_receipt_and_netlist():
    table, base = K.base_of(TREE)
    for key, e in ((base or {}).get("receipts_by_key") or {}).items():
        assert e["receipt"] in table["references"] and e["netlists"] and all((TREE / n).is_file() for n in e["netlists"])


def test_the_table_of_this_tree_names_receipts_it_holds():
    table, base = K.base_of(TREE)
    if base is None:
        pytest.skip("this tree declares no base")
    for net, name in (base.get("receipts_by_netlist") or {}).items():
        assert name in table["references"] and (TREE / net).is_file()


@pytest.mark.parametrize("name", [K.ELASTIC, "-D" + K.ELASTIC, "-D" + K.ELASTIC + "=1"])
@pytest.mark.parametrize("where", ["defines", "lib_defines", "type"])
def test_elastic_is_refused(tree, where, name):
    kw = dict(types={"kv3_pv_v12": dict(verilog_defines=["A", name])}) if where == "type" else dict(ab={where: [name]})
    errs = K.bind_errors(ref(), binder(tree, **kw))
    assert len(errs) == 1 and K.ELASTIC in errs[0]


@pytest.mark.parametrize("params,word", [(dict(DQ="103", RT="150"), "DQ is 103"), (dict(RT="150"), "DQ is RTL default"),
                                         (dict(DQ="104", RT="149"), "RT is 149")])
def test_wrong_bound_in_the_netlist(tree, params, word):
    errs = K.port_errors(binder(tree, params))
    assert len(errs) == 1 and word in errs[0] and "u/vp" in errs[0]
    assert K.bind_errors(ref(), binder(tree, params)) == []          # while the lanes are packed nothing has raised them yet


@pytest.mark.parametrize("var,val", [("OT_KV_VPORT_DQ", "103"), ("OT_KV_VPORT_DQ", None), ("OT_KV_VPORT_RT", "149")])
def test_wrong_bound_in_environment_and_tools(tree, monkeypatch, var, val):
    monkeypatch.setenv(var, val) if val else monkeypatch.delenv(var)
    errs = K.bind_errors(ref(), binder(tree))
    assert len(errs) == 3 and {"environment", "boot image", "constants"} == {w for e in errs for w in ("environment", "boot image", "constants") if w in e}
    assert K.main([str(tree)]) == 1


def test_no_vport_in_the_netlist(tree):
    b = binder(tree)
    b.F.cells = []
    assert any("no " + K.VPORT in e for e in K.port_errors(b))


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


HOOK = "physical/die_plan/qwen_kvsys/bind/kvbind1025/regen_agebounds_2144.py"


def after_the_hook(monkeypatch, tree, keep=()):
    """Binder.regen_params itself with the real hook on 16 ports as the as-built netlist writes them (DQ 15, RT 31), then the check"""
    import bind
    ctl = NS(path="u/ctl", module="ot_qwen_tp8_pv_wide_ctl_tbf", ytype="c", params=dict(FIRST_INPUT_AGE="1"))
    cells = [NS(path=f"u/vp{i}", module=K.VPORT, ytype="v", params=dict(DQ="15", RT="31")) for i in range(16)]
    wrap = tree / "hook.py"
    wrap.write_text(f"""import importlib.util as u
s = u.spec_from_file_location("agebounds", {str(TREE / HOOK)!r}); m = u.module_from_spec(s); s.loader.exec_module(m)
def regen(ctx):
    r = m.regen(ctx)
    for p in {list(keep)!r}:
        r["params"].pop(p)
    return r
""")
    monkeypatch.setattr(bind.Binder, "_hook_tree_receipt", lambda self, f: None)
    b = object.__new__(bind.Binder)
    b.ab, b.plan, b.base, b.errors, b.param_defaults = dict(param_regen=dict(file=str(wrap))), {}, str(tree), [], {}
    b.F = NS(cells=[ctl, *cells])
    b.plan_leaf_params = lambda: ({}, {})
    b.cell_index = lambda: {c.path: i for i, c in enumerate(b.F.cells)}
    before = K.port_errors(b)
    assert len(before) == 32 and K.bind_errors(ref(), b) == []       # both bounds of all 16 ports, and no stop at the early place
    b.regen_params()
    assert b.errors == []
    return K.port_errors(b)


def test_the_real_hook_raises_the_ports_and_the_check_passes(tree, monkeypatch):
    assert after_the_hook(monkeypatch, tree) == []


def test_ports_the_hook_leaves_behind_stop(tree, monkeypatch):
    errs = after_the_hook(monkeypatch, tree, keep=[f"u/vp{i}" for i in range(16)])
    assert len(errs) == 32 and "DQ is 15 in u/vp0, the base says 104" in errs[0]


def test_one_port_left_behind_stops(tree, monkeypatch):
    errs = after_the_hook(monkeypatch, tree, keep=["u/vp7"])
    assert len(errs) == 2 and all("in u/vp7," in e for e in errs)


def test_the_bind_asks_after_the_hook_and_the_error_blocks():
    import inspect

    import bind
    src = inspect.getsource(bind.cmd_bind)
    a, b, c = (src.index(x) for x in ("B.regen_params()", "B.errors.extend(kv_base_check.port_errors(B))", "B.check_types()"))
    assert a < b < c and src.count("kv_base_check.port_errors") == 1
    errs = bind.AdvisoryErrors(K.bounds_errors(dict(DQ=104, RT=150), {"u/vp": dict(DQ=15, RT=31)}))
    assert len(errs) == 2 and errs.advisories == []
    assert "vport_limits.bind_check(B" in src and src.index("vport_limits.bind_check(B") > b      # the landed lanes against the same values
