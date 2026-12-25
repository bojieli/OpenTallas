"""budgets.intra_extra_stages (KV-PC-HUB 12-05): +n register stages on matching intra-partition links, default off.
python3 -m pytest -q tools/die_plan/test_bind_intra_extra.py"""
import sys
from pathlib import Path
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind  # noqa: E402


def _b(budgets):
    cells = [NS(path="u_slg"), NS(path="u_kvpc3_f"), NS(path="u_other")]
    plan = {"partitions": [{"name": "P0", "type": "kv3_pc"}], "budgets": budgets}
    return NS(plan=plan, F=NS(cells=cells)), bind.Binder._intra_extra_stages


def test_off_by_default():
    b, f = _b({})
    assert f(b, "P0", 0, "o_pc0", 1, "i_grp_f") == 0


def test_matching_link_gets_extra_and_others_not():
    rule = {"kv3_pc": [{"src": "u_slg$", "port": "^o_pc[0-3]$", "sink": "u_kvpc\\d_f$", "extra": 2},
                       {"src": "u_slg$", "port": "^o_pc", "sink": ".*", "extra": 1}]}
    b, f = _b({"intra_extra_stages": rule})
    assert f(b, "P0", 0, "o_pc0", 1, "i_grp_f") == 2          # the strictest (largest) matching rule
    assert f(b, "P0", 0, "o_pc0", 2, "x") == 1
    assert f(b, "P0", 0, "o_ctl", 1, "x") == 0
    assert f(b, "P1", 0, "o_pc0", 1, "x") == 0          # unknown partition: no rule
