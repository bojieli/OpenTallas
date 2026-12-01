import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import row_gate as RG  # noqa: E402


def test_plan_relative_inputs_travel_with_the_copy(tmp_path):
    d = tmp_path / "tree" / "plan_of_record"
    d.mkdir(parents=True)
    (d / "feed.json").write_text("{}")
    (d / "regions.json").write_text("[]")
    plan = d / "plan.json"
    plan.write_text(json.dumps(dict(clock=dict(spine=dict(feed=dict(path="plan_of_record/feed.json"),
                                                          region_map=dict(path="regions.json"))),
                                    note="missing/other.json")))
    out = tmp_path / "gate"
    out.mkdir()
    got = RG.carry_plan_inputs(plan, [out / "plan.json"])
    assert got == ["plan_of_record/feed.json", "regions.json"]
    assert (out / "plan_of_record" / "feed.json").read_text() == "{}"
    assert (out / "regions.json").read_text() == "[]"
