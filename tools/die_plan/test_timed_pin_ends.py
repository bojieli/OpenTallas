"""pytest: TIMED-PIN-ROUTED (W5SIDE 12-24, COORD ruling): a routed block's end counts as timed at its pin when its record SDC leaves >= 100 ps after
stub and flop AND the placed station is <= 40 um from the pin.  Everything runs through the real check.py path (check.check_hops -> lane_pin_hops(timed=
_timed_pin_routed())); default OFF, on only through OT_TIMED_PIN_ROUTED."""
import hashlib
import json
import os
import sys
from types import SimpleNamespace

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check as C  # noqa: E402
import timed_pin_ends as T  # noqa: E402

GOOD_OUT = "set_output_delay 287.0000 -clock [get_clocks {vclk}] -max -add_delay [get_ports {ft3_o[0]}]\n"
GOOD_IN = "set_input_delay 480.0000 -clock [get_clocks {vclk}] -max -add_delay [get_ports {ft3_i[0]}]\n"
TIGHT_OUT = GOOD_OUT.replace("287.0000", "120.0000")          # leaves ~80 ps < 100
TIGHT_IN = GOOD_IN.replace("480.0000", "150.0000")            # leaves ~77 ps < 100


class FakeP:
    """a lane A -> B -> C: port a (A->B) pin at (100, 0), port b (B->C) pin at (1100, 0); one station inside B"""
    reach = 510.0
    budgets = {}
    types = {}
    lanes = {"L": {"reach_um": 510.0}}

    def __init__(self):
        self.parts = {"A": {"type": "TA"}, "B": {"type": "TB"}, "C": {"type": "TC"}}
        self.ports = {"a": {"src": {"part": "A", "bus": "ft3_o"}, "dst": {"part": "B", "bus": "ft3_i"}},
                      "b": {"src": {"part": "B", "bus": "ft3_o"}, "dst": {"part": "C", "bus": "ft3_i"}}}

    def lane_crossings(self, lid):
        return [("B", "s", "a", "b")]

    def port_point(self, pid):
        return {"a": (100.0, 0.0), "b": (1100.0, 0.0)}[pid]

    def slot(self, part, slot):
        return {"stations": 1}


def setup(tmp_path, monkeypatch, out_sdc=GOOD_OUT, in_sdc=GOOD_IN, on=True):
    for t, txt in (("TA", out_sdc), ("TC", in_sdc)):
        d = tmp_path / "sdc" / (t + "__ax_1"); d.mkdir(parents=True); (d / "6_final.sdc").write_text(txt)
    (tmp_path / "routed.txt").write_text("TA\nTC\n")
    (tmp_path / "cfg.json").write_text(json.dumps(dict(routed=str(tmp_path / "routed.txt"), sdc_dir=str(tmp_path / "sdc"))))
    C._TIMED_CACHE.clear(); C.TIMED_PIN_ROUTED.clear()
    if on:
        monkeypatch.setenv("OT_TIMED_PIN_ROUTED", str(tmp_path / "cfg.json"))
    else:
        monkeypatch.delenv("OT_TIMED_PIN_ROUTED", raising=False)


def run(first=30.0, last=20.0):
    """regs: r0 `first` um west of pin a (inside A), station 500 um east of pin a, endpoint `last` um east of pin b (inside C)"""
    P = FakeP(); R = C.Report()
    regs = [(100.0 - first, 0.0), (600.0, 0.0), (1100.0 + last, 0.0)]
    geo = {"L": ([], regs, [])}
    hops = C.lane_pin_hops(P, "L", regs, timed=C._timed_pin_routed())
    C.check_hops(P, R, geo)                      # clears TIMED_PIN_ROUTED and refills it once through the real call site
    return hops, R


def hops_errors(R):
    return [i for i in R.items if i["check"] == "hops" and i["level"] == "ERROR"]


def test_default_off_counts_every_piece(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch, on=False)
    hops, R = run()
    assert [round(h) for h in hops] == [530, 520] and C.TIMED_PIN_ROUTED == [] and len(hops_errors(R)) == 1
    assert C._timed_pin_routed() is None


def test_on_accepts_both_ends_and_lists_them_with_the_sdc_sha(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch)
    hops, R = run()
    assert [round(h) for h in hops] == [500, 500] and hops_errors(R) == []
    sha_out = hashlib.sha256(GOOD_OUT.encode()).hexdigest(); sha_in = hashlib.sha256(GOOD_IN.encode()).hexdigest()
    got = {(e["port"], e["side"]): e for e in C.TIMED_PIN_ROUTED}
    assert set(got) == {("a", "src"), ("b", "dst")}
    assert got[("a", "src")]["sdc_sha256"] == sha_out and got[("b", "dst")]["sdc_sha256"] == sha_in
    assert got[("a", "src")]["in_block_um"] == 30.0 and got[("b", "dst")]["in_block_um"] == 20.0
    warns = [i["msg"] for i in R.items if i["check"] == "timed_pin"]
    assert len(warns) == 2 and all("sha256" in w for w in warns) and sha_out in warns[0] + warns[1]


def test_tight_allowance_is_refused_and_counted(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch, TIGHT_OUT, TIGHT_IN)
    hops, R = run()
    assert [round(h) for h in hops] == [530, 520] and C.TIMED_PIN_ROUTED == [] and len(hops_errors(R)) == 1


def test_one_tight_end_does_not_hide_the_other(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch, TIGHT_OUT, GOOD_IN)
    hops, _ = run()
    assert [round(h) for h in hops] == [530, 500] and [e["port"] for e in C.TIMED_PIN_ROUTED] == ["b"]


def test_station_beyond_40_um_from_the_pin_is_not_accepted(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch)
    hops, R = run(first=60.0, last=20.0)                      # register 60 um from its pin: the allowance would pass, the distance does not
    assert [round(h) for h in hops] == [560, 500] and [e["port"] for e in C.TIMED_PIN_ROUTED] == ["b"]
    hops, _ = run(first=40.0, last=40.0)                       # exactly 40 um: accepted
    assert [round(h) for h in hops] == [500, 500]


def test_a_piece_of_0_007_um_is_never_listed_as_an_acceptance(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch)
    hops, _ = run(first=0.007, last=20.0)
    assert [e["port"] for e in C.TIMED_PIN_ROUTED] == ["b"] and round(hops[0], 3) == 500.007


def test_stub_delay_uses_the_real_m8_rc_and_the_loaded_flop(tmp_path, monkeypatch):
    assert round(T.wire_ps(40.0), 2) == 0.70 and (T.CQ_PS, T.SETUP_PS) == (73.0, 40.0)
    r = T.check(GOOD_OUT, "ft3_o", "src", stub_um=40.0); assert round(r["need"], 2) == 40.70
    r = T.check(GOOD_IN, "ft3_i", "dst", stub_um=40.0); assert round(r["need"], 2) == 73.70
    # the margin follows the placed distance (not the 40 um worst case) and is judged against 100 ps
    edge = GOOD_OUT.replace("287.0000", "140.1000")
    assert T.check(edge, "ft3_o", "src", stub_um=10.0)["ok"] and not T.check(edge.replace("140.1", "140.0"), "ft3_o", "src", stub_um=10.0)["ok"]


def test_end_table_mutant_switches_show_what_they_hide():
    raw = {"ports": [{"id": "p", "src": {"part": "a", "bus": "ft3_o"}, "dst": {"part": "b", "bus": "ft3_i"}}],
           "partitions": [{"name": "a", "type": "TA"}, {"name": "b", "type": "TB"}]}
    sdc = lambda t: TIGHT_OUT + TIGHT_IN
    rows = T.end_table(raw, ["p"], sdc, {"TA", "TB"}, stub_um=30.0)
    assert [r["ok"] for r in rows] == [False, False] and "REFUSED p" in T.fmt(rows)
    assert all(r["ok"] for r in T.end_table(raw, ["p"], sdc, {"TA", "TB"}, mutant=True, stub_um=30.0))
    far = T.end_table(raw, ["p"], lambda t: GOOD_OUT + GOOD_IN, {"TA", "TB"}, stub_um=60.0)
    assert [r["ok"] for r in far] == [False, False] and "60.0 um from the pin" in far[0]["why"]
    assert all(r["ok"] for r in T.end_table(raw, ["p"], lambda t: GOOD_OUT + GOOD_IN, {"TA", "TB"}, mutant_dist=True, stub_um=60.0))
    assert not T.end_table(raw, ["p"], lambda t: "", {"TA", "TB"})[0]["ok"]            # no SDC line = refuse
    assert T.parse_delays(GOOD_IN + "set_input_delay -40.0000 -clock [get_clocks {vclk}] -min -add_delay [get_ports {ft3_i[0]}]\n", "ft3_i")["input"]["min"] == [-40.0]


def test_unrouted_type_end_is_never_accepted(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch)
    (tmp_path / "routed.txt").write_text("TC\n")             # TA is not a routed type: its register moves, the piece counts
    C._TIMED_CACHE.clear()
    hops, _ = run()
    assert [round(h) for h in hops] == [530, 500] and [e["port"] for e in C.TIMED_PIN_ROUTED] == ["b"]


# ---- six guards the review found unpinned (PR-REVIEW-4 on #1099): minallow, exit-port src end, multi-station k==0, `first` reset, side filter, exact 100 ps margin ----
class FakeP2(FakeP):
    """configurable lane: crossings [(part, slot, a, b)], port points, port table, stations per slot"""

    def __init__(self, crossings, points, ports, parts, stations=1):
        self.parts, self.ports, self._x, self._pts, self._st = parts, ports, crossings, points, stations

    def lane_crossings(self, lid):
        return self._x

    def port_point(self, pid):
        return self._pts[pid]

    def slot(self, part, slot):
        return {"stations": self._st}


def hops_of(P, regs, tmp_path, monkeypatch, sdc_by_type):
    for t, txt in sdc_by_type.items():
        d = tmp_path / "sdc" / (t + "__ax_1"); d.mkdir(parents=True, exist_ok=True); (d / "6_final.sdc").write_text(txt)
    (tmp_path / "routed.txt").write_text("\n".join(sdc_by_type) + "\n")
    (tmp_path / "cfg.json").write_text(json.dumps(dict(routed=str(tmp_path / "routed.txt"), sdc_dir=str(tmp_path / "sdc"))))
    C._TIMED_CACHE.clear(); C.TIMED_PIN_ROUTED.clear()
    monkeypatch.setenv("OT_TIMED_PIN_ROUTED", str(tmp_path / "cfg.json"))
    return C.lane_pin_hops(P, "L", regs, timed=C._timed_pin_routed())


def abc_ports():
    return {"a": {"src": {"part": "A", "bus": "ft3_o"}, "dst": {"part": "B", "bus": "ft3_i"}},
            "b": {"src": {"part": "B", "bus": "ft3_o"}, "dst": {"part": "C", "bus": "ft3_i"}}}


def test_minallow_takes_the_smallest_of_several_delay_lines(tmp_path, monkeypatch):
    two = GOOD_OUT + GOOD_OUT.replace("ft3_o[0]", "ft3_o[1]").replace("287.0000", "120.0000")      # bit 1 leaves only ~80 ps
    assert T.parse_delays(two, "ft3_o")["output"]["max"] == [287.0, 120.0]
    assert T.check(two, "ft3_o", "src", stub_um=30.0)["allow"] == 120.0 and not T.check(two, "ft3_o", "src", stub_um=30.0)["ok"]
    two_in = GOOD_IN + GOOD_IN.replace("ft3_i[0]", "ft3_i[1]").replace("480.0000", "150.0000")
    assert T.check(two_in, "ft3_i", "dst", stub_um=30.0)["allow"] == 150.0
    setup(tmp_path, monkeypatch, two, GOOD_IN)                                                    # through the real path: the tight bit refuses the whole end
    hops, _ = run()
    assert [round(h) for h in hops] == [530, 500] and [e["port"] for e in C.TIMED_PIN_ROUTED] == ["b"]


def test_exit_port_src_end_inside_the_crossed_partition_is_dropped(tmp_path, monkeypatch):
    P = FakeP2([("B", "s", "a", "b")], {"a": (100.0, 0.0), "b": (1100.0, 0.0)}, abc_ports(), {"A": {"type": "TA"}, "B": {"type": "TB"}, "C": {"type": "TC"}})
    regs = [(70.0, 0.0), (1070.0, 0.0), (1120.0, 0.0)]      # station 30 um before the exit pin b (inside B), endpoint 20 um after it (inside C)
    hops = hops_of(P, regs, tmp_path, monkeypatch, {"TA": GOOD_OUT, "TB": GOOD_OUT + GOOD_IN, "TC": GOOD_IN})
    got = {(e["port"], e["side"]): e["in_block_um"] for e in C.TIMED_PIN_ROUTED}
    assert got == {("a", "src"): 30.0, ("b", "src"): 30.0, ("b", "dst"): 20.0}
    assert [round(h) for h in hops] == [970, 0]             # 30 + 970 -> 970 (a src dropped), 30 + 20 -> 0 (both b ends dropped)


def test_only_the_first_station_dst_end_of_a_multi_station_slot_is_dropped(tmp_path, monkeypatch):
    P = FakeP2([("B", "s", "a", "b")], {"a": (100.0, 0.0), "b": (1100.0, 0.0)}, abc_ports(), {"A": {"type": "TA"}, "B": {"type": "TB"}, "C": {"type": "TC"}}, stations=2)
    regs = [(70.0, 0.0), (130.0, 0.0), (150.0, 0.0), (1120.0, 0.0)]     # s1 30 um after pin a (dropped), s2 20 um after s1 (inside B, between stations: counted)
    hops = hops_of(P, regs, tmp_path, monkeypatch, {"TA": GOOD_OUT, "TB": GOOD_OUT + GOOD_IN, "TC": GOOD_IN})
    assert [e["in_block_um"] for e in C.TIMED_PIN_ROUTED if (e["port"], e["side"]) == ("a", "dst")] == [30.0]
    assert [round(h) for h in hops][:2] == [0, 20]           # hop 0: 30 (a src) + 30 (a dst) both dropped; hop 1: s1 -> s2 = 20 counted


def test_first_flag_drops_the_register_piece_of_the_first_crossing_only(tmp_path, monkeypatch):
    ports = {"a": {"src": {"part": "A", "bus": "ft3_o"}, "dst": {"part": "B", "bus": "ft3_i"}},
             "b": {"src": {"part": "B", "bus": "ft3_o"}, "dst": {"part": "C", "bus": "ft3_i"}},
             "b2": {"src": {"part": "B", "bus": "ft3_o"}, "dst": {"part": "C", "bus": "ft3_i"}}}      # second crossing enters C over a pin 10 um from b
    P = FakeP2([("B", "s", "a", "b"), ("C", "s", "b2", "b")], {"a": (100.0, 0.0), "b": (1100.0, 0.0), "b2": (1110.0, 0.0)}, ports,
               {"A": {"type": "TA"}, "B": {"type": "TB"}, "C": {"type": "TC"}})
    regs = [(70.0, 0.0), (600.0, 0.0), (1500.0, 0.0), (1600.0, 0.0)]
    hops_of(P, regs, tmp_path, monkeypatch, {"TA": GOOD_OUT, "TB": GOOD_OUT + GOOD_IN, "TC": GOOD_IN})
    # the 10 um seam piece between pin b and pin b2 belongs to the second crossing: the register-piece drop (src side of the entry port) is the first crossing's only
    assert not any(e["port"] == "b2" and e["side"] == "src" for e in C.TIMED_PIN_ROUTED)
    assert [e["in_block_um"] for e in C.TIMED_PIN_ROUTED if (e["port"], e["side"]) == ("a", "src")] == [30.0]


def test_side_filter_picks_the_end_that_was_asked_for(tmp_path, monkeypatch):
    ports = {"a": {"src": {"part": "A", "bus": "ft3_o"}, "dst": {"part": "B", "bus": "ft3_i"}},
             "b": {"src": {"part": "B", "bus": "ft3_o"}, "dst": {"part": "B", "bus": "ft3_i"}}}       # exit port loops inside B: both ends are B's
    P = FakeP2([("B", "s", "a", "b")], {"a": (100.0, 0.0), "b": (1100.0, 0.0)}, ports, {"A": {"type": "TA"}, "B": {"type": "TB"}})
    regs = [(70.0, 0.0), (600.0, 0.0), (1120.0, 0.0)]       # endpoint 20 um after pin b, inside B
    hops = hops_of(P, regs, tmp_path, monkeypatch, {"TA": GOOD_OUT, "TB": GOOD_OUT + TIGHT_IN})        # B: output allowance fine, input allowance too tight
    assert ("b", "dst") not in {(e["port"], e["side"]) for e in C.TIMED_PIN_ROUTED}
    assert round(hops[-1]) == 500 + 20                       # the dst end stays counted although the src row of the same port passes


def test_margin_of_exactly_100_ps_is_accepted():
    # stub 0 um: need = 40 ps (output end) / 73 ps (input end), so the allowance 140 / 173 leaves exactly 100.000 ps
    out = GOOD_OUT.replace("287.0000", "140.0000"); inn = GOOD_IN.replace("480.0000", "173.0000")
    r = T.check(out, "ft3_o", "src", stub_um=0.0); assert r["margin"] == 100.0 and r["ok"]
    r = T.check(inn, "ft3_i", "dst", stub_um=0.0); assert r["margin"] == 100.0 and r["ok"]
    assert not T.check(out.replace("140.0000", "139.9000"), "ft3_o", "src", stub_um=0.0)["ok"]


def test_a_piece_of_exactly_the_minimum_is_still_an_acceptance(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch)
    hops, _ = run(first=T.MIN_PIECE_UM, last=20.0)             # MIN_PIECE_UM is the first length that counts (strictly shorter = nothing to accept)
    assert sorted((e["port"], e["in_block_um"]) for e in C.TIMED_PIN_ROUTED) == [("a", T.MIN_PIECE_UM), ("b", 20.0)]
