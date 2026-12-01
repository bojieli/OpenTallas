"""TOOL-SCHED 11-29: every WAIT-VISUAL row is judged in one pass, with the kit-host reads in parallel."""
import threading

import auto_visual_review as AVR


def test_all_waiting_rows_read_concurrently(tmp_path):
    st = {"items": {str(i): {"die": "s81", "item": f"t{i}", "attempt": 1, "status": "ROUTE-HELD", "route_hold": "WAIT-VISUAL: x",
                             "kit": f"h:/k{i}"} for i in range(20)}}
    gate = threading.Barrier(AVR.REVIEW_WORKERS, timeout=20)
    seen = []

    def info(kit):
        seen.append(kit)
        if len(seen) <= AVR.REVIEW_WORKERS:
            gate.wait()                      # passes only when REVIEW_WORKERS reads are in flight together
        return None

    cnt = AVR.auto_review_pass({}, st, lambda c, r: True, lambda r: r["kit"], info_fn=info, coord=tmp_path, commit=False)
    assert len(seen) == 20 and cnt["NODATA"] == 20


def test_max_rows_still_honoured(tmp_path):
    st = {"items": {str(i): {"die": "s81", "item": f"t{i}", "attempt": 1, "status": "ROUTE-HELD", "route_hold": "WAIT-VISUAL: x",
                             "kit": f"h:/k{i}"} for i in range(5)}}
    cnt = AVR.auto_review_pass({}, st, lambda c, r: True, lambda r: r["kit"], info_fn=lambda k: None, coord=tmp_path, commit=False, max_rows=2)
    assert cnt["NODATA"] == 2
