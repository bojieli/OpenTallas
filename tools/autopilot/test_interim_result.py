"""FLOW-FLEET-R2: run-item interim result.json records say RUNNING, never FAIL (waiters took 'stage src_manifest, verdict FAIL' for a failure)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW      # noqa: E402


def test_interim_record_is_running_with_stage_kept():
    res = {"stage": "src_manifest", "verdict": "FAIL", "src_manifest": {"hash": "h"}}
    r = KW.interim_record(res)
    assert r["verdict"] == "RUNNING" and r["stage"] == "src_manifest" and r["src_manifest"] == {"hash": "h"}
    assert res["verdict"] == "FAIL"                      # the live res keeps the fail-by-default, so an exit that sets nothing still reads FAIL


def test_final_verdicts_are_untouched():
    assert KW.interim_record({"stage": "geom", "verdict": "PASS"})["verdict"] == "PASS"


def test_ended_unit_with_running_record_is_a_fail_at_that_stage():
    r = KW.ended_unit_result({"stage": "gen", "verdict": "RUNNING"})
    assert r["verdict"] == "FAIL" and r["stage"] == "gen" and "ended while RUNNING" in r["tail"]
    assert KW.ended_unit_result({"stage": "geom", "verdict": "PASS"})["verdict"] == "PASS"


def test_ended_driver_recovers_later_place_failure_from_live_log(tmp_path):
    res = {"stage": "src_manifest", "verdict": "RUNNING", "src_manifest": {"hash": "h"}}
    (tmp_path / "unit.log").write_text(
        "KW_STAGE src_manifest 2026-12-08 10:19 PST :: verify\n"
        "KW_STAGE_RC src_manifest 0\n"
        "KW_STAGE place 2026-12-08 11:17 PST :: service kwp-1\n"
    )
    (tmp_path / "place.live.log").write_text("ot-run: RAN on epyc14 (unit u): exit 143\nKW_PLACE_RC=143\n")
    ended = KW.ended_unit_result(res, tmp_path)
    assert ended["stage"] == "place" and ended["verdict"] == "FAIL"
    assert ended["src_manifest"] == {"hash": "h"} and "KW_PLACE_RC=143" in ended["tail"]
    cls, why = KW.classify(ended["stage"], ended["tail"])
    assert cls == "INFRA" and not KW.is_src_manifest_fail(ended["stage"], why)
    assert res["stage"] == "src_manifest" and res["verdict"] == "RUNNING"
