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

    def run(self, report, special=("clk",), gaps=None, ndr=True, antenna=""):
        self.gaps = gaps or {}

        def runner(cmd, log):
            work = Path(next(a.split("source=")[1].split(",")[0] for a in cmd if "target=/w" in a))
            (work / "check.drc.rpt").write_text(report)
            if ndr:
                (work / "ndr.txt").write_text("\n".join(special))
            (work / "after.odb").write_text("copy of the database")
            Path(log).write_text("OT_OBSTRUCTIONS 0\nOT_HOOK_BLOCKAGES 0\nOT_WIRE_TYPES ROUTED 9 9\n%s%sOT_CHECK_DONE\n" % (CLEAN_LOG, antenna))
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
    rewrite(d, drc=0, markers_total=1, markers_exempt=1, exempt_nets=["clk"], special_nets=["clk"], measured=[dict(marker=key(r), **OK)])
    assert RB.find_receipt_entry(d, None, sha(chk.p)) is None and "re-derived" in RB.refusals(d, sha(chk.p))[0]["reason"]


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


@pytest.mark.parametrize("name,total", [("sta_region_1d8230501dac", 26), ("w457_dbc8f86a87b7", 13), ("w517_fc082a9674e9", 12)])
def test_the_model_replay_of_the_real_databases(chk, name, total):
    """the real per-marker fixtures of CLOSURE-DRC (k3_exempt.json, EXTRACTED 12-19): sta_region_nb0_h17_n7_s8_bt3 1d8230501dac 26,
    sle_cland_w457_e_s9 dbc8f86a87b7 13, sle_cland_w517_n_s10_2 fc082a9674e9 12; unmodified exempt() with measured gaps -> all exempt,
    0 left, and the receipt passes the re-derivation of fault() / find_receipt with the same numbers"""
    d = json.loads((HERE / ("test_route_bind_check_exempt.%s.json" % name)).read_text())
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
    assert d["total"] == total and numbers(e) == (0, total, total, total)
    assert len(e["measured"]) == total and len(e["exempt_first"]) == min(20, total) and RB.fault(chk.tmp / "base", e) is None
    got = RB.find_receipt(chk.tmp / "base", None, sha(chk.p))
    assert got["drc"] == 0 and set(got) == {"path", "kind", "drc", "added", "antenna", "how", "rechecked", "evidence", "dir"}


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


# ---- review 401: the exemption is RE-DERIVED from the report, never trusted --------------------------------------------------
def three_real(chk):
    """a database whose report holds three real Metal Spacing markers between DATA nets: the tool counts 3"""
    rs = [entry("net:d%d net:d%d" % (i, i + 1), layer="M2", box=(0.1 * i, 0.1, 0.1 * i + 0.037, 0.127)) for i in range(1, 4)]
    return "".join(rs), rs


def test_five_edited_fields_cannot_turn_three_real_markers_into_an_exemption(chk):
    rpt, rs = three_real(chk)
    e = chk.run(rpt, special=("clk",), gaps={key(r): OK for r in rs})
    d = chk.tmp / "base"
    assert e["drc"] == 3 and RB.find_receipt(d, None, sha(chk.p))["drc"] == 3
    rewrite(d, drc=0, markers_total=3, markers_exempt=3, exempt_nets=["d1", "d2", "d3", "d4"], measured=[dict(marker=key(r), **OK) for r in rs])
    assert RB.find_receipt(d, None, sha(chk.p)) is None            # no special_nets: nothing re-derives as exempt
    # (a receipt forged consistently in EVERY field, with legal-looking gaps, is the stated limit of a re-derivation: see exempt_fault)


@pytest.fixture
def genuine(chk):
    SAVED.clear()
    ok = [entry("net:VDD net:clk", box=(0.1 * i, 0.1, 0.1 * i + 0.037, 0.127)) for i in range(1, 3)]
    bad = entry("net:VDD net:other", box=(0.9, 0.1, 0.937, 0.127))
    chk.run("".join(ok) + bad, gaps={key(r): OK for r in ok + [bad]})
    d = chk.tmp / "base"
    assert RB.find_receipt_entry(d, None, sha(chk.p)) is not None and numbers(RB.receipts(d)[0]) == (1, 3, 2, 3)
    return d, ok, bad


SAVED = {}


def refused(chk, d, **change):
    """apply ONE edit to the genuine receipt (every call starts again from the genuine file) -> is the receipt gone"""
    f = d / RB.RECEIPT
    SAVED.setdefault(str(f), f.read_text())
    f.write_text(SAVED[str(f)])
    rewrite(d, **change)
    return RB.find_receipt_entry(d, None, sha(chk.p)) is None and RB.find_receipt(d, None, sha(chk.p)) is None


def test_raising_the_exempt_count_on_a_genuine_receipt_is_refused(chk, genuine):
    d, ok, bad = genuine
    assert refused(chk, d, markers_exempt=3, drc=0, measured=[dict(marker=key(r), **OK) for r in ok] + [dict(marker=key(bad), **OK)],
                   exempt_nets=["VDD", "clk", "other"])


def test_swapping_which_markers_are_exempt_is_refused(chk, genuine):
    d, ok, bad = genuine
    assert refused(chk, d, measured=[dict(marker=key(ok[0]), **OK), dict(marker=key(bad), **OK)])


def test_a_forged_or_empty_measurement_is_refused(chk, genuine):
    d, ok, bad = genuine
    assert refused(chk, d, measured=[dict(marker=key(r), spacing=18, inst_on_net=True, gap=3.0) for r in ok])      # sub-spacing: not exempt
    assert refused(chk, d, measured=[{}])
    assert refused(chk, d, measured=[])
    assert refused(chk, d, measured=[dict(marker=key(ok[0]), **OK), dict(marker=key(ok[0]), **OK)])
    assert refused(chk, d, measured=[dict(marker=key(ok[0]), **OK)])                                              # one of two listed


def test_dropping_the_special_nets_or_editing_the_drc_is_refused(chk, genuine):
    d, ok, bad = genuine
    assert refused(chk, d, special_nets=[])
    assert refused(chk, d, special_nets=["other"])
    assert refused(chk, d, special_nets=KeyError)


def test_editing_drc_or_the_derived_text_fields_is_refused(chk, genuine):
    d, ok, bad = genuine
    assert refused(chk, d, drc=0, markers_total=2)
    assert refused(chk, d, exempt_nets=["clk"])
    assert refused(chk, d, exempt_first=[key(bad)])
    assert refused(chk, d, exempt_rule="whatever")


def test_a_positive_gap_with_no_spacing_measured_is_counted(chk):
    r = entry("net:VDD net:clk")
    e = chk.run(r, gaps={key(r): dict(inst_on_net=True, gap=40.0)})
    assert e["drc"] == 1 and "markers_exempt" not in e


@pytest.mark.parametrize("field", ["markers_exempt", "markers_total", "measured", "exempt_nets", "special_nets", "exempt_rule", "exempt_first"])
def test_only_a_router_receipt_may_carry_exemption_fields(tmp_path, field):
    """a signoff-kind entry whose report holds three M3 Short markers, with drc 0 + markers_exempt 3, is not a receipt"""
    d = tmp_path / "base"
    p = odb(d / "6_final.odb")
    rpt = "".join(entry("net:a net:b", layer="M3", rule="Short", box=(0.1 * i, 0.1, 0.1 * i + 0.037, 0.127)) for i in range(3))
    (tmp_path / "r.rpt").write_text(rpt)
    (tmp_path / "r.log").write_text(CLEAN_LOG)
    ev = RB.write_evidence(d, sha(p), rpt, tmp_path / "r.log")
    base = dict(kind="signoff", state="BOUND-GEOMETRY", odb=p.name, odb_sha256=sha(p), drc=0, written_by=RB.WRITER, evidence=ev,
                markers_total=3, markers_exempt=3, measured=[{"marker": "x"}], exempt_nets=["a"], special_nets=["a"], exempt_rule="r",
                exempt_first=["x"])
    RB.add_receipt(d, {k: v for k, v in base.items() if k in ("kind", "state", "odb", "odb_sha256", "drc", "written_by", "evidence", field)})
    e = RB.receipts(d)[0]
    f = RB.fault(d, e)
    assert f is not None and f[0] == "markers_exempt" and "only route_bind check may" in f[2]
    assert RB.find_receipt_entry(d, None, sha(p)) is None


def test_a_signoff_entry_without_exemption_fields_still_counts_by_its_report(tmp_path):
    d = tmp_path / "base"
    p = odb(d / "6_final.odb")
    rpt = entry("net:a net:b", layer="M3", rule="Short")
    (tmp_path / "r.log").write_text(CLEAN_LOG)
    ev = RB.write_evidence(d, sha(p), rpt, tmp_path / "r.log")
    RB.add_receipt(d, dict(kind="signoff", state="BOUND-GEOMETRY", odb=p.name, odb_sha256=sha(p), drc=0, written_by=RB.WRITER, evidence=ev))
    assert RB.fault(d, RB.receipts(d)[0])[0] == "drc"


def test_raising_the_count_with_the_genuine_measurement_is_refused(chk, genuine):
    d, ok, bad = genuine
    assert refused(chk, d, markers_exempt=3, drc=0)                                      # only the two measured markers re-derive exempt


def test_a_measurement_listed_for_a_marker_that_is_not_exempt_is_refused(chk, genuine):
    d, ok, bad = genuine
    assert refused(chk, d, measured=[dict(marker=key(r), **OK) for r in ok] + [dict(marker=key(bad), **OK)])   # counts and nets unchanged


# ---- reviewer 401: absent keys = no exemption (never nulls); present-but-empty / null / inconsistent keys are refused ------------
def test_a_database_with_no_exempt_marker_writes_no_exemption_keys_at_all(chk):
    e = chk.run("", special=("clk",))
    assert not NEW_KEYS & set(e) and not any(v is None for k, v in e.items() if k in ("markers_total", "markers_exempt"))
    d = chk.tmp / "base"
    assert RB.find_receipt(d, None, sha(chk.p))["drc"] == 0 and RB.exempt_fault(e, "") is None


@pytest.mark.parametrize("change", [
    dict(markers_total=None, markers_exempt=None), dict(markers_exempt=None), dict(markers_exempt=0), dict(markers_exempt=0, markers_total=1),
    dict(measured=None), dict(measured=[]), dict(exempt_nets=None), dict(exempt_nets=[]), dict(special_nets=None), dict(special_nets=[]),
    dict(exempt_first=None), dict(exempt_first=[]), dict(exempt_rule=None), dict(exempt_rule="")])
def test_present_but_null_empty_or_inconsistent_exemption_keys_are_refused(chk, genuine, change):
    d, ok, bad = genuine
    assert refused(chk, d, **change)


def test_exemption_keys_on_a_receipt_with_nothing_to_exempt_are_refused(chk):
    e = chk.run("", special=("clk",))
    d = chk.tmp / "base"
    assert refused(chk, d, markers_total=None, markers_exempt=None)
    assert refused(chk, d, markers_total=0, markers_exempt=0)


@pytest.mark.parametrize("delta", [
    dict(gap="18"), dict(spacing="18"), dict(gap=float("inf")), dict(spacing=-1),
    dict(spacing=False), dict(inst_on_net="false"), dict(inst_on_net=1),
])
def test_invalid_measurement_is_refused_without_raising(chk, delta):
    r = entry("net:clk inst:delaybuf_1")
    e = chk.run(r, gaps={key(r): OK})
    assert RB.fault(chk.tmp / "base", e) is None
    assert refused(chk, chk.tmp / "base", measured=[dict(e["measured"][0], **delta)])


@pytest.mark.parametrize("delta", [dict(markers_total=True), dict(drc=False), dict(violations=True)])
def test_boolean_exemption_counts_are_refused(chk, delta):
    assert refused(chk, good(chk), **delta)


def test_exempt_fault_checks_drc_independently_of_router_count(chk):
    r = entry("net:VDD net:clk")
    e = chk.run(r, gaps={key(r): OK})
    assert RB.exempt_fault(e, r) is None
    assert RB.exempt_fault(dict(e, drc=1), r)


def antenna_result(nets=0, pins=0, result=0):
    return ("[INFO ANT-0002] Found %s net violations.\n[INFO ANT-0001] Found %s pin violations.\n"
            "OT_ANT_NETS %s\n" % (nets, pins, result))


@pytest.mark.parametrize("n,p", [(0, 0), (3, 5)])
def test_check_antenna_retained_and_verified(chk, n, p):
    e = chk.run("", antenna=antenna_result(n, p, n))
    assert e["antenna"] == n and e["drc"] == 0
    assert RB.fault(chk.p.parent, e) is None
    assert RB.find_receipt(chk.p.parent, None, sha(chk.p))["antenna"] == n
    assert RB.fault(chk.p.parent, dict(e, antenna=n + 1, tool="custom", how="edited"))[0] == "antenna"
    for wrong in (n + 1, False, str(n)):
        assert RB.fault(chk.p.parent, dict(e, antenna=wrong))[0] == "antenna"


@pytest.mark.parametrize("output", [
    "", "OT_ANT_ERROR failed\n", "OT_ANT_NETS 0\n", "OT_ANT_ERROR failed\n" + antenna_result(),
    antenna_result() * 2, antenna_result(1, 1, 0), antenna_result(0, 2, 0), antenna_result(3, 1, 3),
    antenna_result(result=-1), antenna_result(result="0 extra"), antenna_result(result="9" * 5000),
    antenna_result() + "x" * RB.LOG_TAIL + "\n",
])
def test_check_antenna_unknown_preserves_drc(chk, output):
    e = chk.run("", antenna=output)
    assert e["antenna"] is None and e["drc"] == 0 and RB.fault(chk.p.parent, e) is None
    assert RB.fault(chk.p.parent, dict(e, antenna=0))[0] == "antenna"


def test_check_antenna_incomplete():
    assert RB.check_antenna_count(antenna_result()) is None
    assert RB.check_antenna_count("OT_CHECK_DONE\n" + antenna_result()) is None
