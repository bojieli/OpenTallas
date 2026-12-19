"""TOOLING-F 12-19 (CLOSURE-DRC): route_bind check (check_only) applies the EXISTING exempt() like iter0() and the bind re-check, with measured gaps.

COUNT-INTEGRITY-ADJACENT: no exempt marker may hide a real violation.  The receipt's drc is the markers left; markers_total /
markers_exempt keep the denominator; violations stays the raw report count.  exempt() itself is not touched: its three conditions
(sigType CLOCK or NDR by the database's own attributes; an instance source on the net; measured geometry keeps the default spacing)
are pinned here from the check_only side (a clock-looking name proves nothing, M3 never, an unmeasured marker never)."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import post_edit_drc as PED  # noqa: E402
import route_bind as RB  # noqa: E402
import signoff as SO  # noqa: E402
from test_route_bind import odb, sha  # noqa: E402
from test_route_receipt_guard import CLEAN_DIGEST, CLEAN_LOG  # noqa: E402

OLD_KEYS = {"kind", "odb", "odb_sha256", "drc", "antenna", "tool", "how", "written_by", "report", "report_sha256", "violations",
            "obstructions", "open_nets", "nets_checked", "evidence", "at"}
NEW_KEYS = {"markers_total", "markers_exempt", "exempt_nets", "exempt_first", "measured", "exempt_rule"}
OLD_HOW = ("router check-only (detailed_route -droute_end_iter 0 on a copy that the geometry digest shows equal to this database); "
           "count = its DRC report")
OK = dict(spacing=18, inst_on_net=True, gap=18.0)           # the measured reference of the sta_region database (M1 two-source marker)


def entry(srcs, layer="M1", rule="Metal Spacing", box=(0.1, 0.1, 0.137, 0.127)):
    return "violation type: %s\n\tsrcs: %s\n\tbbox = (%.4f, %.4f) - (%.4f, %.4f) on Layer %s\n" % ((rule, srcs) + tuple(box) + (layer,))


def key(text):
    return next(iter(PED.drc_markers(text)))


class Check:
    """one check_only run on a fake image: the report, the nets the image's ndr.txt names, the gaps the digest measures"""

    def __init__(self, tmp, monkeypatch):
        self.tmp, self.calls = tmp, []
        self.p = odb(tmp / "base" / "6_final.odb")
        self.digest_result, self.raises = dict(CLEAN_DIGEST), None
        self.gaps = {}
        me = self

        def digest(self_, seed, final, seed_sha, **kw):
            me.calls.append((Path(seed), Path(final), kw))
            if kw.get("tag") == "check_gaps":
                if me.raises:
                    raise me.raises
                return dict(CLEAN_DIGEST, gaps={m: me.gaps[m] for m in kw["markers"] if m in me.gaps})
            return dict(me.digest_result)
        monkeypatch.setattr(RB.Session, "digest", digest)

    def run(self, report, special=("clk",), gaps=None, ndr=True):
        self.gaps = gaps or {}

        def runner(cmd, log):
            work = Path(next(a.split("source=")[1].split(",")[0] for a in cmd if "target=/w" in a))
            (work / "check.drc.rpt").write_text(report)
            if ndr:
                (work / "ndr.txt").write_text("\n".join(special))
            (work / "after.odb").write_text("copy of the database")
            Path(log).write_text("OT_OBSTRUCTIONS 0\n%sOT_CHECK_DONE\n" % CLEAN_LOG)
            return 0
        RB.check_only(self.p, "img", runner=runner, mem=8)
        return RB.receipts(self.tmp / "base")[0]


@pytest.fixture
def chk(tmp_path, monkeypatch):
    return Check(tmp_path, monkeypatch)


def numbers(e):
    return (e["drc"], e.get("markers_total"), e.get("markers_exempt"), e["violations"])


# 1
def test_a_clock_net_against_vdd_on_m1_at_the_default_spacing_is_exempt_and_the_receipt_says_so(chk):
    r = entry("net:VDD net:clk")
    e = chk.run(r, gaps={key(r): OK})
    assert numbers(e) == (0, 1, 1, 1)
    assert e["exempt_nets"] == ["VDD", "clk"] or e["exempt_nets"] == ["clk", "VDD"]
    assert e["exempt_first"] == [key(r)] and e["measured"] == [dict(marker=key(r), **OK)] and e["exempt_rule"] == RB.EXEMPT_RULE
    assert "1 of 1 markers clock/NDR M1/M2 exempt (measured)" in e["how"]
    assert e["report_sha256"] == e["evidence"]["rpt_sha256"] and RB.fault(chk.tmp / "base", e) is None      # the unfiltered report
    assert RB.find_receipt(chk.tmp / "base", None, sha(chk.p))["drc"] == 0
    assert "markers_total 1 markers_exempt 1" in RB.ok_line(RB.receipt_for(chk.tmp / "base", sha(chk.p)))


# 2
@pytest.mark.parametrize("special", [(), ("other",)])
def test_a_source_net_that_is_not_clock_or_ndr_by_the_database_is_counted(chk, special):
    r = entry("net:VDD net:clknet_x")                      # a clock-looking NAME proves nothing
    e = chk.run(r, special=special, gaps={key(r): OK})
    assert numbers(e) == (1, None, None, 1) and not NEW_KEYS & set(e)


def test_without_the_ndr_list_of_the_image_nothing_is_exempt(chk):
    r = entry("net:VDD net:clk")
    assert numbers(chk.run(r, gaps={key(r): OK}, ndr=False))[0] == 1


# 3
@pytest.mark.parametrize("layer", ["M3", "M4", "M9"])
def test_the_same_class_on_a_higher_layer_is_counted(chk, layer):
    r = entry("net:VDD net:clk", layer=layer)
    e = chk.run(r, gaps={key(r): OK})
    assert e["drc"] == 1 and "markers_exempt" not in e


# 4
@pytest.mark.parametrize("rule", ["Lef58EolKeepOut", "Short", "Lef58CutSpacing"])
def test_another_rule_at_a_clock_net_is_counted(chk, rule):
    r = entry("net:VDD net:clk", layer="M2", rule=rule)
    e = chk.run(r, gaps={key(r): OK})
    assert e["drc"] == 1 and "markers_exempt" not in e


# 5
def test_a_marker_without_a_measurement_is_counted(chk):
    r = entry("net:VDD net:clk")
    e = chk.run(r, gaps={})                                # the digest returns no gap for it
    assert numbers(e) == (1, None, None, 1)


def test_a_failed_gap_measurement_leaves_every_marker_counted(chk):
    chk.raises = RuntimeError("digest container died")
    r = entry("net:VDD net:clk") + entry("net:VSS net:clk", layer="M2", box=(0.3, 0.1, 0.337, 0.127))
    e = chk.run(r, gaps={key(r.split("violation type: ")[1].join(["violation type: ", ""])): OK})
    assert numbers(e) == (2, None, None, 2)


# 6
@pytest.mark.parametrize("gap,exempt", [(17.0, False), (0, False), (None, False), (18.0, True), (27.0, True)])
def test_the_measured_gap_must_reach_the_default_spacing(chk, gap, exempt):
    r = entry("net:VDD net:clk")
    e = chk.run(r, gaps={key(r): dict(spacing=18, inst_on_net=True, gap=gap)})
    assert (e["drc"], e.get("markers_exempt", 0)) == ((0, 1) if exempt else (1, 0))


def test_touching_metal_is_counted_even_when_no_spacing_is_measured(chk):
    r = entry("net:VDD net:clk")
    assert chk.run(r, gaps={key(r): dict(spacing=0, inst_on_net=True, gap=0)})["drc"] == 1


def test_a_marker_of_three_sources_is_counted(chk):
    r = entry("net:VDD net:clk net:VSS")
    assert chk.run(r, gaps={key(r): OK})["drc"] == 1


# 7
@pytest.mark.parametrize("on_net,exempt", [(False, False), (None, False), (True, True)])
def test_an_instance_source_must_be_on_the_net(chk, on_net, exempt):
    r = entry("net:clk inst:delaybuf_1")
    e = chk.run(r, gaps={key(r): dict(spacing=18, inst_on_net=on_net, gap=18.0)})
    assert e["drc"] == (0 if exempt else 1)


# 8
@pytest.mark.parametrize("info,exempt", [(dict(spacing=18, inst_on_net=True, notch_clear=False), False),
                                         (dict(spacing=18, inst_on_net=True), False),
                                         (dict(spacing=18, inst_on_net=True, notch_clear=True), True)])
def test_a_single_source_needs_a_measured_notch_clear(chk, info, exempt):
    r = entry("net:clk")
    assert chk.run(r, gaps={key(r): info})["drc"] == (0 if exempt else 1)


# 9
def test_the_totals_are_all_four_numbers(chk):
    ok, bad1, bad2 = entry("net:VDD net:clk"), entry("net:VDD net:clk", layer="M3"), entry("net:VDD net:other", box=(0.5, 0.5, 0.537, 0.527))
    e = chk.run(ok + bad1 + bad2, gaps={key(ok): OK, key(bad1): OK, key(bad2): OK})
    assert numbers(e) == (2, 3, 1, 3)
    assert e["drc"] == e["markers_total"] - e["markers_exempt"] and e["exempt_first"] == [key(ok)]
    assert RB.fault(chk.tmp / "base", e) is None and RB.find_receipt(chk.tmp / "base", None, sha(chk.p))["drc"] == 2
    assert "1 of 3 markers" in e["how"]


# 10
def test_an_unreadable_marker_is_counted_never_exempt(chk):
    ok, junk = entry("net:VDD net:clk"), "violation type: something the parser cannot read\n\tno bbox here\n"
    e = chk.run(ok + junk, gaps={key(ok): OK})
    assert numbers(e) == (1, 2, 1, 2)


# 11
def good(chk):
    r = entry("net:VDD net:clk")
    chk.run(r, gaps={key(r): OK})
    return chk.tmp / "base"


def rewrite(d, **change):
    f = d / RB.RECEIPT
    doc = json.loads(f.read_text())
    for k, v in change.items():
        if v is KeyError:
            doc["entries"][0].pop(k, None)
        else:
            doc["entries"][0][k] = v
    f.write_text(json.dumps(doc))


@pytest.mark.parametrize("change", [
    dict(measured=KeyError), dict(measured=[]), dict(exempt_nets=KeyError), dict(markers_exempt=5), dict(markers_exempt=2, markers_total=2, drc=0),
    dict(markers_total=7), dict(markers_total=KeyError), dict(markers_exempt="1"), dict(markers_exempt=True), dict(violations=0)])
def test_a_hand_written_exemption_is_not_a_receipt(chk, change):
    d = good(chk)
    assert RB.find_receipt_entry(d, None, sha(chk.p)) is not None
    rewrite(d, **change)
    assert RB.find_receipt_entry(d, None, sha(chk.p)) is None and RB.find_receipt(d, None, sha(chk.p)) is None
    assert [x["field"] for x in RB.refusals(d, sha(chk.p))]


def test_an_exemption_claimed_for_a_report_without_such_markers_is_not_a_receipt(chk):
    r = entry("net:VDD net:clk", layer="M3")                # nothing in the report could be exempt
    e = chk.run(r, gaps={key(r): OK})
    d = chk.tmp / "base"
    rewrite(d, drc=0, markers_total=1, markers_exempt=1, exempt_nets=["clk"], measured=[dict(marker=key(r), **OK)])
    assert RB.find_receipt_entry(d, None, sha(chk.p)) is None and "M1/M2" in RB.refusals(d, sha(chk.p))[0]["reason"]


# 12
@pytest.mark.parametrize("what", ["opens", "geometry", "hidden"])
def test_a_database_that_is_not_the_original_raises_before_any_exemption(chk, what):
    chk.digest_result = dict(CLEAN_DIGEST, **dict(opens=dict(opens=dict(open=3, unresolved=0)), geometry=dict(equal=False, difference="moved"),
                                                  hidden=dict(unserialised=dict(n=2, first=["w"])))[what])
    r = entry("net:VDD net:clk")
    with pytest.raises(ValueError):
        chk.run(r, gaps={key(r): OK})
    assert not [c for c in chk.calls if c[2].get("tag") == "check_gaps"] and RB.receipts(chk.tmp / "base") == []


# no exempt marker: the receipt is what main wrote
def test_a_database_without_exempt_markers_gets_the_receipt_main_writes(chk):
    e = chk.run("", special=("clk",))
    assert set(e) == OLD_KEYS and e["how"] == OLD_HOW and numbers(e) == (0, None, None, 0)
    assert [c[2].get("tag") for c in chk.calls] == ["check_digest"]               # no gap measurement for nothing to exempt


def test_only_counted_markers_leave_the_old_receipt_shape(chk):
    r = entry("net:VDD net:other")
    e = chk.run(r, special=("clk",), gaps={key(r): OK})
    assert set(e) == OLD_KEYS and e["how"] == OLD_HOW and e["drc"] == 1 and e["violations"] == 1


def test_the_model_replay_of_the_sta_region_database(chk):
    """the real per-marker fixture of sta_region_nb0_h17_n7_s8_bt3 (1d8230501dac): 26 markers, unmodified exempt() with measured gaps ->
    26 exempt, 0 left (CLOSURE-DRC k3_exempt.json, EXTRACTED 12-19)"""
    d = json.loads((HERE / "test_route_bind_check_exempt.sta_region_1d8230501dac.json").read_text())
    rpt, gaps, special = "", {}, set()
    for row in d["rows"]:
        srcs = row["srcs"]
        t = entry(srcs, layer=row["layer"], box=[v / 1000 for v in row["box"]])
        rpt += t
        gaps[key(t)] = {k: v for k, v in row["measured"].items() if k != "shapes"}
        for part in row["sig"].split(";"):
            n, _, rest = part.partition("=")
            if rest.startswith("CLOCK") or not rest.endswith("/-"):
                special.add(n)
    e = chk.run(rpt, special=sorted(special), gaps=gaps)
    assert d["total"] == 26 and numbers(e) == (0, 26, 26, 26)
    assert len(e["measured"]) == 20 and len(e["exempt_first"]) == 20 and RB.fault(chk.tmp / "base", e) is None


# 13: the sign-off side
def route(drc, total=None, exempt=None):
    b = dict(state="BOUND-RECEIPT", odb_sha256="a" * 64, drc=drc, source="receipt", added=0, digest=None, seed=None)
    if exempt:
        b["receipt_markers"] = dict(total=total, exempt=exempt)
    return dict(drc=drc, drc_source="receipt", binding=b)


def test_signoff_shows_total_and_exempt_and_still_counts_the_receipts_drc():
    v, kw = SO.drc_check(route(0, 26, 26))
    assert (v, kw["count"], kw["check_total"], kw["check_exempt"]) == ("PASS", 0, 26, 26)
    rec = dict(name="u", verdict="SIGNED", checks=dict(drc=dict(verdict=v, **kw)))
    assert "DRC 0 (26 clock/NDR exempt of 26) ant" in SO.summary_line(rec)
    v, kw = SO.drc_check(route(2, 26, 24))
    assert (v, kw["count"], kw["check_total"], kw["check_exempt"]) == ("FAIL", 2, 26, 24)
    assert SO._detail("drc", dict(kw, verdict=v)).startswith(" 2 (24 clock/NDR exempt of 26)")
    v, kw = SO.drc_check(route(3, 26, 24))                  # inconsistent on purpose: the verdict is the receipt's drc, not a recomputation
    assert (v, kw["count"]) == ("FAIL", 3)


def test_a_binding_without_a_check_split_prints_the_old_line():
    v, kw = SO.drc_check(route(0))
    assert "check_total" not in kw and "check_exempt" not in kw
    rec = dict(name="u", verdict="SIGNED", checks=dict(drc=dict(verdict=v, **kw)))
    assert "| DRC 0 ant" in SO.summary_line(rec)


def test_the_sign_off_binding_carries_the_split_and_the_nine_keys_stay(chk, tmp_path):
    r = entry("net:VDD net:clk")
    chk.run(r, gaps={key(r): OK})
    d = chk.tmp / "base"
    b = RB.bind(chk.p, d, None, None, None, tmp_path / "out", "img")
    assert b["state"] == "BOUND-RECEIPT" and b["drc"] == 0 and b["receipt_markers"] == dict(total=1, exempt=1)
    assert set(b["receipt"]) == {"path", "kind", "drc", "added", "antenna", "how", "rechecked", "evidence", "dir"}
    v, kw = SO.drc_check(dict(drc=b["drc"], drc_source=b["source"], binding=b))
    assert (v, kw["check_total"], kw["check_exempt"]) == ("PASS", 1, 1)
