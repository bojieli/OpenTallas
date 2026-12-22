"""QC-PIPE-RTL row C-CBF-S2-PIPE: ring slot-capture key on both s2 types, FIRM station + lane +N cycles on bc_o01, refusals."""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pytest  # noqa: E402
import rows_qc_cbf_s2_pipe as R  # noqa: E402

def _t(extra=None):
    t = {"buses": [{"name": "bc_o01", "dir": "out", "width": 516}, {"name": "bc_o11", "dir": "out", "width": 516}],
         "internal_stations": [{"conn": "bus:bc_i00", "from_um": [1, 0], "to_um": [2, 3], "regs_um": [[5, 6]]}]}
    t.update(extra or {})
    return t

BASE = {"partition_types": {"cbf_q00_s2": _t(), "cbf_q01_s2": {"buses": [], "internal_stations": []}, "cbf_q00": _t()},
        "lanes": [{"id": R.LANE, "ports": ["p0"]}, {"id": "other", "ports": ["p1"]}],
        "latency": {"lanes": {R.LANE: {"cycles": 6, "natural": 6, "fixed": 0, "stations": 0, "boundary": 2, "clock_landing": 4},
                              "other": {"cycles": 2, "natural": 2, "fixed": 0}}}}
REGS = [[48.9, 2330.0], [48.9, 2125.0]]

def test_row_adds_key_station_and_cycles():
    p = R.apply(copy.deepcopy(BASE), REGS, [48.9, 2531.5], [65.5, 1920.5])
    for tn in ("cbf_q00_s2", "cbf_q01_s2"):
        assert p["partition_types"][tn]["landing_ring_slot_capture"] == ["rx_flit_serdes_rx_i"]
    e = [e for e in p["partition_types"]["cbf_q00_s2"]["internal_stations"] if e["conn"] == "bus:bc_o01"]
    assert len(e) == 1 and e[0]["regs_um"] == REGS and e[0]["bits"] == 517 and e[0]["capture"] == "face flop"
    lane = [l for l in p["lanes"] if l["id"] == R.LANE][0]
    assert lane["fixed_cycles"] == 2
    row = p["latency"]["lanes"][R.LANE]
    assert (row["cycles"], row["natural"], row["fixed"]) == (8, 8, 2)

def test_row_touches_nothing_else():
    p = R.apply(copy.deepcopy(BASE), REGS, [0, 0], [1, 1])
    q = copy.deepcopy(BASE)
    for tn in ("cbf_q00_s2", "cbf_q01_s2"):
        p["partition_types"][tn].pop("landing_ring_slot_capture")
    p["partition_types"]["cbf_q00_s2"]["internal_stations"] = [e for e in p["partition_types"]["cbf_q00_s2"]["internal_stations"] if e["conn"] != "bus:bc_o01"]
    p["lanes"][0].pop("fixed_cycles")
    p["latency"]["lanes"][R.LANE].update(cycles=6, natural=6, fixed=0)
    assert p == q                           # cbf_q00 (the 23 counted instances), the other lane, every other key: unchanged

def test_row_refuses_twice_and_existing_fixed():
    p = R.apply(copy.deepcopy(BASE), REGS, [0, 0], [1, 1])
    with pytest.raises(ValueError):
        R.apply(p, REGS, [0, 0], [1, 1])
    b = copy.deepcopy(BASE); b["lanes"][0]["fixed_cycles"] = 1
    with pytest.raises(ValueError):
        R.apply(b, REGS, [0, 0], [1, 1])
    with pytest.raises(ValueError):
        R.apply(copy.deepcopy(BASE), [], [0, 0], [1, 1])
