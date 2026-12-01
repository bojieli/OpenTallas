"""tests of rows_kv_pco3.py (KVT-PC-HSL 12-01)"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pco3 as R  # noqa: E402


def _plan(extra=()):
    cores = [dict(inst=f"kvpc{q}{s}") for q in range(4) for s in ("", "_f")]
    return {"partition_types": {"kv3_pc_x": dict(hard_cores=cores, relay_depth=list(extra)), "kv3_hg": {}}}


def _tab(hc):
    return {"i_grp_c": {i: (0, 0) for i in range(94)}, "i_grp_f": {i: (0, 0) for i in range(34)}}


def test_four_buses_get_one_stage_on_both_ports():
    plan = _plan()
    done = R.apply(plan, Path("."), tab_of=_tab)
    rows = plan["partition_types"]["kv3_pc_x"]["relay_depth"]
    assert done == {"kv3_pc_x": 16} and len(rows) == 16 and all(r["D"] == 1 and r["side"] == "sink" for r in rows)
    assert {(r["inst"], r["port"]): r["bits"] for r in rows}[("kvpc3_f", "i_grp_f")] == [0, 33]
    assert {r["inst"] for r in rows} == {f"kvpc{q}{s}" for q in range(4) for s in ("", "_f")}


def test_refuses_an_existing_row():
    plan = _plan([dict(inst="kvpc3_f", port="i_grp_f", side="sink", bits=[0, 33], D=1)])
    with pytest.raises(SystemExit):
        R.apply(plan, Path("."), tab_of=_tab)


def test_head_core_without_the_field_port_is_skipped():
    plan = _plan()

    def tab(hc):
        return {"i_grp_c": {i: (0, 0) for i in range(94)}} if hc["inst"] == "kvpc0" else _tab(hc)
    done = R.apply(plan, Path("."), tab_of=tab)
    assert done == {"kv3_pc_x": 15}
