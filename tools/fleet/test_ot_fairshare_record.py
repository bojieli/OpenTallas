import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_fairshare as F  # noqa: E402


def test_record_steps_of_a_routed_job_are_never_paused():
    for cmd in ("openroad -exit scripts/generate_abstract.tcl", "openroad -python /work/abstract_exact.py", "openroad /scripts/final_report.tcl",
                "openroad -exit /out/pg_connectivity.tcl"):
        assert F.record_step({"now": " " + cmd}), cmd
    assert not F.record_step({"now": " openroad -exit /scripts/detail_route.tcl"})
    assert not F.record_step({"text": "generate_abstract"})              # a script that only names the step is not running it
