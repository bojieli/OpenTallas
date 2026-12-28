"""PROBE-TIES 12-26: a probe-scope bind's die-wide proof.tied may refuse only the types that own a tied bit."""
import json
from pathlib import Path
import sys

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind  # noqa: E402
import kit_dead_inputs as KDI  # noqa: E402

PARTS = [dict(name="pa", type="a"), dict(name="pb0", type="b"), dict(name="pb1", type="b")]
# partition.cell -> as-built path, as bind.py writes bind_names.json (the path's own first word is NOT the partition)
NAMES = {"pa.u_mem": "u_rsv_00.u.u_mem", "pb0.u_mem": "u_rsv_01.u.u_mem", "pb1.u_mem": "u_rsv_02.u.u_mem", "stray.u_mem": "u_rsv_03.u.u_mem"}


def case(tmp_path, paths, tied=None, **proof):
    rows = [dict(path=p, port="wd", module="m", bits=[0, 1, 2], values="000", sources=["literal"]) for p in paths]
    rep = dict(n_errors=0, errors=[], unmapped=0, probe_only=dict(emitted=["b"]),
               proof=dict(dict(unbound=0, tied=3 * len(rows) if tied is None else tied, undriven=0, multiply_bound=0), **proof))
    (tmp_path / "bind_tied.json").write_text(json.dumps(rows))
    (tmp_path / "bind_report.json").write_text(json.dumps(rep))
    (tmp_path / "bind_names.json").write_text(json.dumps(NAMES))
    kit = tmp_path / "kit"
    kit.mkdir(exist_ok=True)
    return bind._type_strict_report(tmp_path, kit, "b", "b", rep, None, ["pb0"], PARTS)


def test_ties_on_other_types_give_a_clean_per_type_report(tmp_path):
    p = case(tmp_path, ["u_rsv_00.u.u_mem"])
    assert p.name == "bind_report_type.json" and KDI._strict_mapping(p)["tied"] == 0
    assert json.loads(p.read_text())["basis"]["tied_bits_elsewhere"] == 3


@pytest.mark.parametrize("paths,kw", [
    (["u_rsv_00.u.u_mem", "u_rsv_01.u.u_mem"], {}),           # the emitted instance itself
    (["u_rsv_02.u.u_mem"], {}),                           # another instance of the same plan type
    (["u_top_glue.u_mem"], {}),                       # no partition owns it
    (["u_rsv_03.u.u_mem"], {}),                       # owner is not a plan partition
    (["u_rsv_00.u.u_mem"], dict(tied=4)),                 # list shorter than the count
    (["u_rsv_00.u.u_mem"], dict(unbound=1)),
    (["u_rsv_00.u.u_mem"], dict(undriven=1)),
])
def test_own_or_unproven_ties_still_refuse(tmp_path, paths, kw):
    with pytest.raises(ValueError, match="no per-type strict basis"):
        case(tmp_path, paths, **kw)


def test_a_full_bind_with_ties_is_still_refused_by_the_strict_check(tmp_path):
    rep = dict(n_errors=0, errors=[], unmapped=0, proof=dict(unbound=0, tied=3, undriven=0, multiply_bound=0))
    (tmp_path / "bind_report.json").write_text(json.dumps(rep))
    p = bind._type_strict_report(tmp_path, tmp_path, "b", "b", rep, None, ["pb0"], PARTS)
    assert p.name == "bind_report.json"
    with pytest.raises(ValueError, match="strict native source mapping"):
        KDI._strict_mapping(p)
