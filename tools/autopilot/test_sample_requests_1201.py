import auto_visual_review as AVR
from test_auto_visual_review import info

REQ = "- 2026-12-01 10:00 PST GEOM REQ [KIT-WAVE-1 sample s81/%s] 3_place h:/k/%s (event e); AUTO-GEOM PASS x"


def run(tmp, names, infos):
    (tmp / "lanes").mkdir()
    (tmp / "lanes" / "GEOM-REVIEW.md").write_text("\n".join(REQ % (n, n) for n in names) + "\n")
    st = {}
    cnt = AVR.sample_request_pass({}, st, info_fn=lambda k: infos[k], coord=tmp, now=AVR.time.mktime(AVR.time.strptime("2026-12-01 11:00", "%Y-%m-%d %H:%M")), commit=False)
    return cnt


def test_counts_and_lines(tmp_path):
    cnt = run(tmp_path, ["a", "b", "c"], {"h:/k/a": info(-80), "h:/k/b": info(-900, 100), "h:/k/c": None})
    assert (cnt["ACCEPT"], cnt["HELD"], cnt["NODATA"]) == (1, 1, 1)


def test_reply_closes_the_gap(tmp_path):
    import loopgaps as LG
    (tmp_path / "lanes").mkdir()
    line = REQ % ("a", "a")
    reply = "- 2026-12-01 11:00 PST GEOM REPLY [KIT-WAVE-1 sample s81/a] ACK HELD-SETUP [AUTO-VISUAL-REVIEW]: x kit=h:/k/a"
    now = LG.parse_ts("- 2026-12-01 12:00 PST x")
    gaps = lambda t: [s for _, s in LG.gaps_geom(t + "\n", now, set()) if "UNANSWERED" in s]
    assert gaps(line) and not gaps(line + "\n" + reply)
