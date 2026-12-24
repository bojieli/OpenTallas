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


def test_unreadable_forms_are_refused_not_read_as_no_delay():
    ck = "create_clock -name fclk_in_a -period 833 [get_ports {fclk_in_a[0]}]\n"
    ok = ck + "set_input_delay 1.0 -clock [get_clocks {fclk_in_a}] -max -add_delay [get_ports {a[0]}]\n"
    assert RT.tag_lines(ok)
    for bad in (ck + "set_input_delay 1.0 -clock [get_clocks {fclk_in_a}] -max -add_delay [get_ports a[0]]\n",              # unbraced selector with a bit
                ck + "set_input_delay 1.0 -clock [get_clocks {fclk_in_a}] -max -add_delay [get_ports -quiet {a[0]}]\n",       # option
                ck + "set_input_delay 1.0 -clock [get_clocks {fclk_in_a}] -max \\\n    -add_delay [get_ports {a[0]}]\n"):     # backslash continuation
        with pytest.raises(RT.RingTagsError):
            RT.tag_lines(bad)
    assert RT.tag_lines(ck + "set_input_delay 1.0 -clock [get_clocks {other}] -max [get_ports a[0]]\n") == []                     # a non-ring clock line is not read


def test_only_fclk_in_clocks_and_uniform_min_and_missing_newline():
    other = "create_clock -name fclk_other -period 833 [get_ports {x}]\nset_input_delay 1 -clock [get_clocks {fclk_other}] -max [get_ports {a[0]}]\n"
    assert RT.tag_lines(other) == []
    two = ("create_clock -name fclk_in_a -period 833 [get_ports {k}]\n"
           "set_input_delay -85.0 -clock [get_clocks {fclk_in_a}] -min -add_delay [get_ports {a[0]}]\n"
           "set_input_delay -40.0 -clock [get_clocks {fclk_in_a}] -min -add_delay [get_ports {b[0]}]\n")
    assert RT.derive(two)[1] is None and RT.tag_lines(two, with_min=True)[1].startswith(RT.TAG)      # not uniform: no min is claimed
    assert RT.derive(two.replace("-40.0", "-85.0"))[1] == -85.0


def test_bare_bus_and_bus_star_are_the_same_selector_for_the_python_side():
    """MEASURED (OpenSTA in openroad/orfs:asap7lock-ot6, 2-bit bus x, one-bit vector v[0:0], scalar s): get_ports {x} and {x[*]} both select x[1] x[0];
    {v} and {v[*]} select v[0]; {s} selects s, {s[*]} selects NOTHING (warning 366).  So the golden's bare 'x_hc1_i' and the derived 'x_hc1_i[*]' time the same
    ports; a scalar must stay bare (derive gives bare for a port with one index or none)."""
    for a, b in ((["x_hc1_i"], ["x_hc1_i[*]"]),):
        ra = signoff.fwd_ring_inputs("# OT_FWD_RING_INPUTS fclk_in_x " + " ".join(a) + " cland_fstart_in_x\n")
        rb = signoff.fwd_ring_inputs("# OT_FWD_RING_INPUTS fclk_in_x " + " ".join(b) + " cland_fstart_in_x\n")
        assert [s.split("[")[0] for _c, sel in ra for s in sel] == [s.split("[")[0] for _c, sel in rb for s in sel]       # the hold_in_min_ports lookup key
        ta = signoff._fwd_ring_tcl(TEMPLATE, ra, -40.0, {}, None)
        tb = signoff._fwd_ring_tcl(TEMPLATE, rb, -40.0, {}, None)
        assert "get_ports {x_hc1_i cland_fstart_in_x}" in ta and "get_ports {x_hc1_i[*] cland_fstart_in_x}" in tb
    one = "create_clock -name fclk_in_s -period 833 [get_ports {k}]\nset_input_delay 1.0 -clock [get_clocks {fclk_in_s}] -max [get_ports {s}]\n"
    assert RT.tag_lines(one)[-1] == "# OT_FWD_RING_INPUTS fclk_in_s s"                                                    # a scalar is never '[*]'


TEMPLATE = ("foreach p [all_registers -clock_pins] { dict set so_ff_regs [regsub {/[^/]+$} [get_full_name $p] {}] $p }\n"
            "foreach p [all_registers -clock_pins] { dict set so_regs [regsub {/[^/]+$} [get_full_name $p] {}] $p }\n"
            "so INPUTS {*}[lsort -unique [lmap p $so_din {regsub {\\[[0-9]+\\]$} [get_full_name $p] {}}]]\n@IN_MIN_PORTS@\n")


def test_context_marks_derived_tags(tmp_path):
    import test_kitless as TK
    odb, sha, exp, don, mac = TK.world(tmp_path, sdc=False)
    ex = exp / "qwen_compute" / ("%s__ax_%s" % (TK.UNIT, sha[:10]))
    (ex / "6_final.sdc").write_text(POST.rstrip("\n"))                      # no trailing newline: the appended lines must start on their own line
    r = TK.KL.build_kit(TK.UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent], [mac], postroute_sdc=True)
    lint = __import__("json").loads((Path(r["kit"]) / "sdc_lint.json").read_text())
    assert lint["fwd_ring_source"].startswith("DERIVED")
    out = (Path(r["kit"]) / "constraint.sdc").read_text()
    assert len(signoff.fwd_ring_inputs(out)) == 7 and "\n# OT_FWD_RING_DERIVED" in out
    odb2, sha2, exp2, don2, mac2 = TK.world(_mk(tmp_path / "g"))
    r2 = TK.KL.build_kit(TK.UNIT, odb2, sha2, tmp_path / "kit2", [exp2], [don2], [mac2])
    assert "fwd_ring_source" not in __import__("json").loads((Path(r2["kit"]) / "sdc_lint.json").read_text())
