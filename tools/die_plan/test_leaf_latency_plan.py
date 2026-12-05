import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_latency_plan as L


def test_chain_hits_target_within_one_buf():
    for add in (8.0, 25.0, 66.0, 120.0, 179.0):
        c = L.chain(add, 14)
        ff = sum(L.H_FF if x.startswith("HB4") else L.B_FF for x in c)
        assert abs(ff - add) <= L.B_FF, (add, c)


def test_rows_skip_small_and_cap_cells(tmp_path):
    plan = {"add_ps": {"leafA": 100.0, "leafB": 3.0}, "margin_after_predicted": 1, "margin_before": -9}
    p = tmp_path / "p.json"; p.write_text(json.dumps(plan))
    out = tmp_path / "o.tsv"
    L.main(["x", str(p), str(out), "--max-cells", "2"])
    rows = out.read_text().splitlines()
    assert len(rows) == 1 and rows[0].startswith("CK\tleafA\tA\t") and len(rows[0].split("\t")[3].split(",")) == 2
