"""STALL-AGE-1129: a copied stage log older than the job does not age the stage."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stall_watch as SW


def test_copied_stage_log_older_than_the_job_is_clipped_to_the_job_start():
    assert SW.stage_age(1000000.0, 1000000.0 - 55 * 3600, 1000000.0 - 600) == 600


def test_stage_started_inside_the_job_keeps_its_own_start():
    assert SW.stage_age(1000000.0, 999000.0, 900000.0) == 1000


def test_unknown_job_start_falls_back_to_the_stage_log():
    assert SW.stage_age(1000000.0, 999000.0, None) == 1000
