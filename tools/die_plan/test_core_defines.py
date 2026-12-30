import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core_defines as C  # noqa: E402

ALL = list(C.CORES["ot_s81sl_capc5r"][1])
O, R, *REST = ALL
N = "DSFD_BF_N32"


def plan(**types):
    return {"partition_types": {k: {"hard_cores": [{"module": m} for m in c], "verilog_defines": d} for k, (c, d) in types.items()}}


CAP = ["ot_s81sl_xr1", "ot_s81sl_capc5r"]


@pytest.mark.parametrize("defines,want", [
    (ALL, []), (["-D" + O, R + "=1"] + REST, []), (["X", O] + REST, [R]), ([R] + REST, [O]), (None, ALL),
    ([O + "=0", R] + REST, [O]), ([O + "_LEVEL", R + "_NOLAT"] + REST, [O, R])])
def test_missing(defines, want):
    assert [d for _, d in C.missing(plan(a=(CAP, defines)))["a"]] == want


@pytest.mark.parametrize("defines,want", [([N], []), ([N + "=1"], []), ([N + "=0"], [N + "=1"]), ([], [N + "=1"])])
def test_front_roots(defines, want):
    assert [d for _, d in C.missing(plan(col=(["dsfd_bf_front_roots"], defines)))["col"]] == want


def test_types_without_the_core_are_left_alone(tmp_path):
    p = plan(a=(CAP, ["X"]), leaf=(["ot_s81sl_vs"], ["Y"]))
    (tmp_path / "p.json").write_text(json.dumps(p))
    assert C.main([str(tmp_path / "p.json")]) == 1
    assert C.main([str(tmp_path / "p.json"), "--write", str(tmp_path / "n.json")]) == 0
    n = json.loads((tmp_path / "n.json").read_text())
    assert n["partition_types"]["a"].pop("verilog_defines") == ["X", *ALL]
    assert p["partition_types"]["a"].pop("verilog_defines") == ["X"] and n == p      # nothing else changed


def test_written_plan_is_complete_and_never_overwritten(tmp_path):
    q = tmp_path / "p.json"
    q.write_text(json.dumps(plan(a=(CAP, None))))
    before = q.read_text()
    C.main([str(q), "--write", str(tmp_path / "n.json")])
    assert C.main([str(tmp_path / "n.json")]) == 0 and q.read_text() == before
    with pytest.raises(FileExistsError):
        C.main([str(q), "--write", str(tmp_path / "n.json")])


def test_die_wide_defines_count_for_every_type(tmp_path):
    q, m = tmp_path / "p.json", tmp_path / "m.json"
    q.write_text(json.dumps(plan(a=(["dsfd_bf_front_roots"], []), b=(CAP, ALL))))
    for d, rc in ([N], 0), (["Y"], 1):
        m.write_text(json.dumps({"defines": d}))
        assert C.main([str(q), "--asbuilt", str(m)]) == rc
    assert C.main([str(q)]) == 1


def test_plan_without_the_core_is_not_a_pass(tmp_path):
    (tmp_path / "p.json").write_text(json.dumps(plan(leaf=(["ot_s81sl_vs"], []))))
    assert C.main([str(tmp_path / "p.json")]) == 2


def test_the_source_reads_the_defines():
    rtl = HERE.parents[1] / "rtl/dsrom_sys"
    s = rtl / "s81_dv/slice"
    for d, f in zip(ALL, ("lp/ot_s81sl_capc5r.sv", "ot_s81sl_cap_rt.sv", "ot_s81sl_cap_rt.sv", "ot_s81sl_cap_tr.sv", "ot_s81sl_cap_ld.sv",
                          "ot_s81sl_cap_ed.sv"), strict=True):
        assert re.search(rf"`ifdef {d}\b", (s / f).read_text()), d
    assert "`ifndef DSFD_BF_N32\n`define DSFD_BF_N32 0\n" in (rtl / "s81_die_bind/dsfd_bf_front_roots.sv").read_text()
