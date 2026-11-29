import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import row_ft_core_detour as R  # noqa: E402
import test_ft_core_detour as T  # noqa: E402


def test_row_sets_flag_and_resites_without_changing_counts(tmp_path):
    raw = T._plan(flag=False)
    src = tmp_path / "in.json"
    src.write_text(json.dumps(raw))
    out, rep = tmp_path / "out.json", tmp_path / "rep.json"
    assert R.main([str(src), str(out), str(rep)]) == 0
    new = json.loads(out.read_text())
    assert new["ft_core_detour"] == {"enable": 1}
    a, b = raw["partition_types"]["t"], new["partition_types"]["t"]
    assert len(a["internal_stations"][0]["regs_um"]) == len(b["internal_stations"][0]["regs_um"])
    assert a["internal_stations"][0]["from_um"] == b["internal_stations"][0]["from_um"]
    assert a["internal_stations"][0]["to_um"] == b["internal_stations"][0]["to_um"]
    r = json.loads(rep.read_text())
    assert r["resited"] >= 1 and r["bad_hops_after"] < r["bad_hops_before"] and r["flag_was_present"] is False
    assert T._nonl(b) < T._nonl(a)


def test_row_types_filter_leaves_other_types(tmp_path):
    raw = T._plan(flag=False)
    src = tmp_path / "in.json"
    src.write_text(json.dumps(raw))
    out, rep = tmp_path / "out.json", tmp_path / "rep.json"
    R.main([str(src), str(out), str(rep), "--types", "nosuch"])
    assert json.loads(out.read_text())["partition_types"] == raw["partition_types"]
