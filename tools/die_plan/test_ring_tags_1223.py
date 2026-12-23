"""RING-TAGS 12-23 (TOOLFIX, COORD): the forwarded-ring tags of a post-route SDC are derived from its own clock definitions.
Fixtures are real excerpts: testdata/ring_postroute_excerpt.sdc = every create_clock fclk_in_* and two bits of every ring set_input_delay of
pv38472fb8 6_final.sdc (export ax_1bdf50fc52, STA-written); testdata/ring_golden_excerpt.sdc = the same lines of the golden constraint.sdc of
the sibling export ax_9e9e65b077 (landing_contract.ring_input_sdc), with its 8 '# OT_FWD_RING' lines (testdata/ring_golden_tags.txt).
The two exports are different databases of one unit; their ring clock / port structure is what the test compares."""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ring_tags as RT  # noqa: E402
import signoff  # noqa: E402

D = HERE / "testdata"
POST = (D / "ring_postroute_excerpt.sdc").read_text()
GOLD = (D / "ring_golden_excerpt.sdc").read_text()
GOLD_TAGS = (D / "ring_golden_tags.txt").read_text().splitlines()
GOLD_INPUTS = [ln for ln in GOLD_TAGS if ln.startswith(RT.TAG)]


def _mk(p):
    p.mkdir(parents=True)
    return p


def strip(txt):
    return "\n".join(ln for ln in txt.splitlines() if not ln.startswith("# OT_FWD_RING")) + "\n"


def test_post_route_sdc_gives_the_golden_tag_set():
    got = [ln for ln in RT.tag_lines(POST) if ln.startswith(RT.TAG)]
    assert got == GOLD_INPUTS and len(got) == 7           # 8 fclk_in_* clocks, the 8th has no input delay and is no ring input
    assert RT.tag_lines(POST, with_min=True)[1] == GOLD_TAGS[0]


def test_same_set_from_the_golden_sdc_and_the_post_route_sdc():
    from_gold = [ln for ln in RT.tag_lines(strip(GOLD)) if ln.startswith(RT.TAG)]      # golden with its tag lines removed: derived again
    assert from_gold == [ln for ln in RT.tag_lines(POST) if ln.startswith(RT.TAG)] == GOLD_INPUTS


def test_signoff_reads_what_is_derived():
    txt = POST + "\n".join(RT.tag_lines(POST)) + "\n"
    ring = signoff.fwd_ring_inputs(txt)
    assert len(ring) == 7 and ring[1] == ("fclk_in_x_ctl_i", ["x_ctl_i[*]", "cland_fstart_in_x_ctl_i"])
    assert signoff.fwd_ring_min(txt) is None                 # the -min is not claimed by default
    assert signoff.fwd_ring_min(POST + "\n".join(RT.tag_lines(POST, with_min=True)) + "\n") == -85.0


def test_a_clock_without_input_delay_and_a_removed_delay_are_not_ring_inputs():
    lines = POST.splitlines()
    drop = [ln for ln in lines if not ("fclk_in_x_hc1_i}" in ln and ln.startswith("set_input_delay"))]
    got = [ln.split()[2] for ln in RT.tag_lines("\n".join(drop) + "\n") if ln.startswith(RT.TAG)]
    assert "fclk_in_x_hc1_i" not in got and len(got) == 6
    assert RT.tag_lines("create_clock -name fclk_in_a -period 833 [get_ports {fclk_in_a[0]}]\n") == []


def test_existing_tags_are_never_doubled_or_overridden():
    assert RT.tag_lines(POST + "# OT_FWD_RING_INPUTS fclk_in_x_ctl_i x_ctl_i[*]\n") == []
    assert RT.tag_lines(GOLD) == []


def test_non_ring_delays_and_other_clocks_stay_out():
    txt = POST + "set_input_delay 10.0 -clock [get_clocks {clk}] -max -add_delay [get_ports {other[0]}]\n"
    assert RT.tag_lines(txt) == RT.tag_lines(POST)


def test_kitless_appends_comment_lines_only_for_a_post_route_sdc(tmp_path):
    import test_kitless as TK
    KL = TK.KL
    odb, sha, exp, don, mac = TK.world(tmp_path, sdc=False)
    ex = exp / "qwen_compute" / ("%s__ax_%s" % (TK.UNIT, sha[:10]))
    (ex / "6_final.sdc").write_text(POST)
    r = KL.build_kit(TK.UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent], [mac], postroute_sdc=True)
    k = Path(r["kit"])
    out = (k / "constraint.sdc").read_text()
    assert out.startswith(POST) and [ln for ln in out[len(POST):].splitlines() if not ln.startswith("# OT_FWD_RING")] == []   # comments only
    assert len(signoff.fwd_ring_inputs(out)) == 7
    import json
    assert len(json.loads((k / "POSTROUTE_SDC.json").read_text())["ring_tags_appended"]) == 8
    # golden SDC donor: copied byte for byte, nothing appended
    odb2, sha2, exp2, don2, mac2 = TK.world(_mk(tmp_path / "g"), sdc=True)
    r2 = KL.build_kit(TK.UNIT, odb2, sha2, tmp_path / "kit2", [exp2], [don2], [mac2])
    assert "OT_FWD_RING_DERIVED" not in (Path(r2["kit"]) / "constraint.sdc").read_text()


def test_same_build_pair_coll_ft_cla4a25d77_ax_093324d681():
    """COORD's fixture: the golden constraint.sdc and the STA-written 6_final.sdc of ONE build (excerpts, as above): both derive the golden's own tags."""
    gold = (D / "ring2_golden_excerpt.sdc").read_text()
    post = (D / "ring2_postroute_excerpt.sdc").read_text()
    tags = [ln for ln in gold.splitlines() if ln.startswith("# OT_FWD_RING")]
    assert len(tags) == 7 and tags[0] == "# OT_FWD_RING_MIN -85.0000"            # 6 rings + the min
    assert RT.tag_lines(post, with_min=True)[1:] == tags                          # from the post-route SDC
    assert RT.tag_lines(strip(gold), with_min=True)[1:] == tags                   # from the golden SDC with its tag lines removed
    assert [ln for ln in RT.tag_lines(post) if ln.startswith(RT.TAG)] == tags[1:]
