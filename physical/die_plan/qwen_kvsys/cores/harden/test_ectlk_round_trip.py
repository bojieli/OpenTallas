"""the four head-controller cores, their column wrapper and the guard in front of them carry one (QK_ISSUE_AGE, RESPONSE_LAT, HXK)"""
import re
from pathlib import Path

D = Path(__file__).resolve().parent / "ectlk_q"
COLS, WRAP = (D / "qkd_ectlk_columns.sv").read_text(), (D / "qkd_ectl3_kiss_st_cols.sv").read_text()


def test_one_value_everywhere():
    heads = re.findall(r"^module (qkd_ectlk\w+) #\(parameter integer QK_ISSUE_AGE = (\d+), parameter integer RESPONSE_LAT = (\d+)", COLS, re.M)
    assert len(heads) == 7
    core = tuple(int(re.search(rf"CORE_{n} = (\d+);", WRAP).group(1)) for n in ("QK", "RL", "HXK"))
    assert {(int(a), int(b)) for _, a, b in heads} == {core[:2]}
    assert re.findall(r"QK_ISSUE_AGE != (\d+) \|\| RESPONSE_LAT != (\d+)", COLS) == [tuple(map(str, core[:2]))]
    assert core[0] == core[1] + 11            # static_qk_calendar: write before read
    d = {k: int(v) for k, v in re.findall(r"parameter integer (HXK|QK_ISSUE_AGE|RESPONSE_LAT) = (\d+)", WRAP)}
    assert (d["QK_ISSUE_AGE"], d["RESPONSE_LAT"], d["HXK"]) == core
