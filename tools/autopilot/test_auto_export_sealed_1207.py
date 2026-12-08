import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fleet"))
import auto_export as AX  # noqa: E402
import ot_input_holder as IH  # noqa: E402


def test_routed_not_signed_job_is_probed_for_its_record(tmp_path):
    now = time.time()
    jobs = {"a": dict(goal="route", status="DONE-STRUCTURAL", kind="routed-not-signed", ran_on="epyc9", path="/k/a", finished=now),
            "b": dict(goal="route", status="CANCELLED", ran_on="epyc9", path="/k/b", finished=now),
            "c": dict(goal="route", status="RUNNING", ran_on="localhost", path="/k/c", started=now)}
    p = tmp_path / "s.json"
    p.write_text(json.dumps({"jobs": jobs}))
    refs = AX.record_refs(str(p))
    assert refs == [("epyc9", "/k/a"), ("localhost", "/k/c")]
    launched = []
    probe = lambda h, mode, arg: [dict(kit=k, signoff=k + "/stage1/signoff.json") if k == "/k/a" else dict(kit=k, needs_stage1=True) for k in arg["paths"]]
    out = AX.collect_routed({}, ["epyc9", "intel2"], refs=[], probe_fn=probe, launch=lambda *a: launched.append(a), records=refs)
    assert [u["kit"] for u in out] == ["/k/a"] and out[0]["via"] == "stage1" and not launched


def test_spooled_kit_is_held_until_exported(tmp_path):
    kit = tmp_path / "kit"
    (kit / "stage1_x").mkdir(parents=True)
    sp = tmp_path / "spool"
    sp.mkdir()
    (sp / "a.json").write_text(json.dumps({"signoff": str(kit / "stage1_x" / "signoff.json")}))
    assert IH.unexported_kits(str(sp)) == {str(kit): "auto-export pending"}
