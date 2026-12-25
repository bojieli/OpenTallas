import auto_visual_review as AVR
import loopgaps as LG


def test_issues_wait_form_is_judged_bad_is_not(tmp_path):
    mk = lambda it, hold: {"die": "s81_head", "item": it, "attempt": 1, "status": "ROUTE-HELD", "kit": f"h:/k/{it}", "route_hold": hold}
    st = {"items": {k: mk(k, h) for k, h in (
        ("a", "WAIT-VISUAL: view the placement"),
        ("b", "WAIT-FORM: exact kit h:/k/b visual verdict ISSUES; rebuild on a changed form"),
        ("c", "WAIT-FORM: exact kit h:/k/c visual verdict BAD; rebuild on a changed form"),
        ("d", "WAIT-STRUCTURE: route hold x"))}}
    seen = []
    AVR.auto_review_pass({}, st, lambda c, r: True, lambda r: r["kit"], info_fn=lambda k: seen.append(k), coord=tmp_path, commit=False)
    assert sorted(seen) == ["h:/k/a", "h:/k/b"]


def test_head_has_a_live_owner():
    assert AVR.owner_for("s81_head", "hd_mesh", "SETUP") == "HEAD-INT-R4"


def test_sample_req_answered_by_later_verdict():
    req = "- 2026-11-30 01:00 PST GEOM REQ [KIT-WAVE-1 sample qwen_compute/x] 3_place h:/k (event e)"
    old = "- 2026-11-29 01:00 PST GEOM VERDICT [AUTO] qwen_compute/x attempt_1: ISSUES-ACCEPT kit=h:/k"
    new = "- 2026-11-30 02:00 PST GEOM VERDICT [AUTO] qwen_compute/x attempt_2: ISSUES-ACCEPT kit=h:/k2"
    other = new.replace("qwen_compute/x ", "qwen_compute/x_h ")
    now = LG.parse_ts("- 2026-11-30 05:00 PST x")
    gaps = lambda *l: [s for _, s in LG.gaps_geom("\n".join(l) + "\n", now, set()) if "UNANSWERED" in s]
    assert gaps(old, req) and gaps(req, other)
    assert not gaps(req, new)
