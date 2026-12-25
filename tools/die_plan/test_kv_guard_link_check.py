import re
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

TREE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(TREE / "tools/die_plan"))
import kv_guard_link_check as K  # noqa: E402

ONE = "0" * 31 + "1"
STEP = "module p;\n  assign kvgf_raw = {24'b0, transport_fault};\nendmodule\n"
_KEEP = tempfile.TemporaryDirectory()                                          # a tree whose parent carries the step
WITH = Path(_KEEP.name)
(WITH / K.PARENT).parent.mkdir(parents=True)
(WITH / K.PARENT).write_text(STEP)


def binder(params, module="qkd_d2d_static_sfm", base=WITH, types=("kv3_hub_Wi", "kv3_sys_c")):
    cells = [NS(path="u_other", module="qkd_ahub", params={})]
    if params is not None:
        cells.append(NS(path="d2d_kv", module=module, params=params))
    return NS(base=str(base), plan=dict(partition_types={t: {} for t in types}), F=NS(cells=cells))


@pytest.mark.parametrize("v", ["1", 1, ONE, '"1"'])
def test_epoch_fix_set(v):
    assert K.errors(binder({"NL": "2", "EPOCH_LRST": v})) == []


@pytest.mark.parametrize("params", [{"EPOCH_LRST": "0"}, {"EPOCH_LRST": "0" * 32}, {"NL": "2"}, {"EPOCH_LRST": "x"}])
def test_epoch_fix_zero_missing_or_unreadable(params):
    e = K.errors(binder(params))
    assert len(e) == 1 and "d2d_kv" in e[0] and "must be 1" in e[0]


def test_link_not_found():
    e = K.errors(binder(None))
    assert len(e) == 1 and "can't be read" in e[0]


def test_one_bad_link_among_two():
    b = binder({"EPOCH_LRST": "1"})
    b.F.cells.append(NS(path="d2d_2", module="qkd_d2d_static_sfm", params={}))
    assert [("d2d_2" in x) for x in K.errors(b)] == [True]


def test_only_where_the_parent_keeps_link_faults(tmp_path):
    p = tmp_path / K.PARENT
    p.parent.mkdir(parents=True)
    p.write_text(STEP)
    assert K.errors(binder({}, base=tmp_path))
    assert K.errors(binder({}, base=tmp_path, types=("s81_head",))) == []       # another die
    p.write_text(STEP.replace("assign kvgf_raw", "// assign kvgf_raw"))
    assert K.errors(binder({}, base=tmp_path)) == []


def test_the_parent_of_this_repo_is_recognised():
    """the check must see the step whenever this repo's generator writes it"""
    gen, parent = TREE / "tools/die_plan/kv_hubwi_parent_stations.py", TREE / K.PARENT
    if not (gen.is_file() and "guard_faults" in gen.read_text()):
        assert not K.STEP.search(parent.read_text())
        return
    assert K.STEP.search(parent.read_text())
    assert K.errors(binder({}, base=TREE)) and not K.errors(binder({"EPOCH_LRST": 1}, base=TREE))


def test_the_link_module_and_parameter_exist():
    src = (TREE / "rtl/qwen_sys/d2d_static_20261015/ot_qwen_d2d_sfm.sv").read_text()
    mods = re.split(r"(?m)^module ", src)[1:]
    link = [m for m in mods if K.LINK.fullmatch(re.match(r"\w+", m)[0])]
    assert link and all(re.search(r"parameter integer EPOCH_LRST\b", m) for m in link if m.startswith("qkd_d2d_static_sfm"))


def test_the_bind_calls_it_on_the_final_parameters():
    src = (TREE / "tools/die_plan/bind.py").read_text()
    assert src.count("B.errors.extend(KGL.errors(B))") == 1
    assert src.index("    B.regen_params()\n") < src.index("B.errors.extend(KGL.errors(B))") < src.index('_fresh_write_text(out / "param_regen.json"')


def test_the_error_blocks_the_bind():
    import bind
    e = bind.AdvisoryErrors()
    e.extend(K.errors(binder({})))
    assert len(e) == 1 and not getattr(e, "advisories", [])
