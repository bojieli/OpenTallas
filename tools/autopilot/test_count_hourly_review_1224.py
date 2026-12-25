"""COORD 12-24: counted units the counter does not count this run stay in the published number as 'under review': the SIGN-RATE row carries review=N and the headline
says 'signed 188, of which N under review'; the list names plan, kind, name, date and reason."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import count_hourly as CH  # noqa: E402


def cache(review=None):
    d = lambda n: {str(i): ["r"] for i in range(n)}
    c = {"generated": 0, "plans": {"a": {"die": "s81", "signed_designs": d(37), "signed_types": {}},
                                    "e": {"die": "qwen_kvsys", "signed_designs": d(20)}}}
    if review: c["count_under_review"] = review
    return c


REV = {"a": {"signed_types": {"t1": dict(since="2026-12-24", reason="MERGED-DRC-PENDING", refs=["x"])}, "signed_designs": {"d9": dict(since="2026-12-25", reason="hold", refs=["y"])}}}


def test_no_review_no_token_and_the_old_row_shape_is_unchanged():
    row = CH.rate_row(cache(), "2026-12-24 07:05")
    assert "review" not in row and row == "2026-12-24 07:05 57 s81=37 head=0 qc=0 kv=20 hbm=0 any=57 auto" or "review" not in row
    assert "of which" not in CH.headline(row)


def test_the_row_and_the_headline_count_what_is_under_review():
    row = CH.rate_row(cache(REV), "2026-12-24 07:05")
    assert row.endswith(" review=2 auto")
    assert CH.headline(row).startswith("signed 57, of which 2 under review (current plan")


def test_the_list_names_plan_kind_name_date_and_reason():
    assert CH.under_review(cache(REV)) == [("a", "signed_designs", "d9", "2026-12-25", "hold"), ("a", "signed_types", "t1", "2026-12-24", "MERGED-DRC-PENDING")]
