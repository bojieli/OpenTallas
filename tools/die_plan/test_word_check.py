"""word_check.py: torn words of a bound plan, reasons bound to lanes and cycles, lanes that are only passed on."""
import json

import pytest
import word_check as W

S0S = [("s_0S_LP", "u.u_lep", "ro", "u_s.k", "a", 11), ("s_0S_LP", "u.u_lep", "ro", "u_s.f", "b", 12)]
PORT, PAIR = "PORT:s_0S_LP:u.u_lep:ro", "PAIR:s_0S_LP:u:q:u_s"
AT = "a=11 b=12"


@pytest.fixture
def run(tmp_path, capsys):
    def go(rows, known="", arr=None, lanes=("a", "b"), lat=None, **plan):
        land = [dict(sink_part=sp, sink=s, src_part="q", members=[dict(sink_port=po, sink_bits=[[0, 1]], source=src, lane=l, landed_stages=c)])
                for sp, s, po, src, l, c in rows]
        docs = dict(g=dict(landing=land), p=dict(lanes=[dict(id=x) for x in lanes], **plan), a=arr, l=lat)
        for k, v in docs.items():
            (tmp_path / k).write_text(json.dumps(v))
        (tmp_path / "k").write_text(known)
        args = [str(tmp_path / x) for x in "gpk"] + ([str(tmp_path / "a")] if arr is not None else [])
        rc = W.main(args + (["--latency", str(tmp_path / "l")] if lat is not None else []))
        return rc, capsys.readouterr().out
    return go


def rows(reason="settled", at=AT):
    return "".join(f"{k}\t{reason}\t{at}\n" for k in (PORT, PAIR))


def test_equal_arrival_passes(run):
    assert run([r[:5] + (12,) for r in S0S])[0] == 0


def test_parts_of_one_port_in_different_cycles_stop(run):
    rc, o = run(S0S)
    assert rc == 1 and f"TORN {PORT}: no reason: a=11 b=12" in o and f"TORN {PAIR}: no reason" in o


def test_valid_and_data_in_different_cells_on_one_lane(run):
    rc, o = run([("svc_11_rs", "u_rsv_11.$32", "A", "u_rsv_13.$1", "a", 17), ("svc_11_rs", "u_rsv_11.$28", "A", "u_rsv_13.$2", "a", 18)])
    assert rc == 1 and "TORN PAIR:svc_11_rs:u_rsv_11:q:u_rsv_13" in o and "TORN PORT:" not in o


def test_reason_is_per_key(run):
    assert run(S0S, rows().splitlines(True)[0])[0] == 1
    rc, o = run(S0S, rows())
    assert rc == 0 and "0 without a valid reason, 0 CALENDAR (open, not passed), 2 with a reason" in o


@pytest.mark.parametrize("key,at", [(PORT, "a=11 b=13"), (PAIR, "a=11 b=13"), (PAIR, "a=11 c=12"), (PAIR, "a=11"), (PAIR, "a=11 b=12 c=12")])
def test_one_changed_cycle_or_lane_under_a_listed_key_is_red(run, key, at):
    text = "".join(f"{k}\tsettled\t{at if k == key else AT}\n" for k in (PORT, PAIR))
    rc, o = run(S0S, text)
    assert rc == 1 and f"TORN {key}: reason given for other cycles: a=11 b=12" in o and o.count("TORN ") == 1


@pytest.mark.parametrize("text", [f"{PORT}\tsettled\n", f"{PORT}\t\t{AT}\n", f"{PORT}\tsettled\t\n", f"{PORT}\tsettled\ta\n", f"{PORT}\tsettled\ta=x\n", rows() + rows()])
def test_unusable_reason_file(run, text):
    assert run(S0S, text)[0] == 2


KEYS = [("svc_2", "u_irg_01.$7", "A", "svc_x", "u_a"), ("svc_9", "u_rsv_09.$1", "A", "svc_7_rs", "u_rsv_07"), ("svc_11_rs", "u_rsv_11.$1", "A", "svc_13", "u_rsv_13")]


def test_the_open_svc_keys_stay_red_without_a_reason(run, tmp_path):
    """S81-DIE-A 12-25: these four have no reason, so the check must stay red on them whatever else is listed"""
    land = [dict(sink_part=p, sink=s, src_part=sp, members=[dict(sink_port=po, sink_bits=[[0, 0]], source=f"{si}.Q", lane=l, landed_stages=c) for l, c in (("a", 5), ("b", 6))])
            for p, s, po, sp, si in KEYS]
    r = W.check(dict(landing=land), dict(lanes=[dict(id="a"), dict(id="b")]), {PORT: ("settled", frozenset({("a", 11), ("b", 12)}))})
    red = {k for k, _, _ in r["torn"]}
    assert {"PORT:svc_2:u_irg_01.$7:A", "PAIR:svc_2:u_irg_01:svc_x:u_a", "PAIR:svc_9:u_rsv_09:svc_7_rs:u_rsv_07", "PAIR:svc_11_rs:u_rsv_11:svc_13:u_rsv_13"} <= red


NEED = "SOX: sender define OT_SVC_SOX_10=18 delays the early part"


@pytest.mark.parametrize("plan,ok", [
    (dict(partition_types=dict(t=dict(verilog_defines=["OT_SVC_SOX_10=18"]))), True),
    (dict(asbuilt=dict(defines=["-DOT_SVC_SOX_10=18"])), True),
    (dict(), False),
    (dict(partition_types=dict(t=dict(verilog_defines=["OT_SVC_SOX_10=17"]))), False),
    (dict(partition_types=dict(t=dict(verilog_defines=["OT_SVC_SOX_10"]))), False),
    (dict(partition_types=dict(t=dict(verilog_defines=["OT_SVC_SOX_10=18"]), u=dict(verilog_defines=["OT_SVC_SOX_10=19"]))), False),
    (dict(partition_types=dict(t=dict(verilog_defines=["OT_SVC_SOX_12=18"]))), False)])
def test_reason_that_needs_a_define(run, plan, ok):
    rc, o = run(S0S, rows(NEED), **plan)
    assert rc == (0 if ok else 1) and ("the reason needs OT_SVC_SOX_10=18" in o) == (not ok)


def test_calendar_is_its_own_class(run):
    rc, o = run(S0S, rows("two frames; CALENDAR: slot rule must use this plan's cycles"))
    assert rc == 0 and o.count("CALENDAR P") == 2 and "2 CALENDAR (open, not passed), 0 with a reason" in o
    assert run(S0S, rows("CALENDAR", "a=11 b=13"))[0] == 1            # other cycles stay a stop


def test_listed_key_that_is_no_finding_is_named(run):
    assert f"UNUSED {PORT}" in run([r[:5] + (12,) for r in S0S], rows())[1]


def test_arrival_word_stops_and_can_have_a_reason(run):
    a = dict(torn=[dict(word="ss_13_11", stages={"17": 1076, "18": 1})])
    assert run([S0S[0]], arr=a)[0] == 1
    assert run([S0S[0]], "WORD:ss_13_11\tsettled\t17=1076 18=1\n", arr=a, lanes=("a",))[0] == 0
    assert run([S0S[0]], "WORD:ss_13_11\tsettled\t17=1075 18=2\n", arr=a, lanes=("a",))[0] == 1


def test_unusable_inputs(run):
    assert run([])[0] == 2 and run(S0S, arr={})[0] == 2 and run(S0S, lanes=())[0] == 2 and run(S0S, lat={})[0] == 2


def bus(lane, src, dst, bits):
    return dict(lane=lane, src=src, dst=dst, width=len(bits), source_bits=bits)


LEAF = [["leaf", "u", "Q", i] for i in range(3)]


def test_passed_on_lane_is_judged_where_its_bits_arrive(run):
    lat = dict(buses=[bus("a", "x", "y", LEAF[:1]), bus("h1", "p", "x", LEAF), bus("h2", "x", "y", [["forward", "h1", i] for i in range(3)]),
                      bus("b", "y", "z", [["forward", "h2", i] for i in (2, 0, 1)])])
    rc, o = run([r[:5] + (12,) for r in S0S], lanes=("a", "b", "h1", "h2", "idle"), lat=lat)
    assert rc == 0 and "PASSED ON h1: judged at b" in o and "PASSED ON h2: judged at b" in o
    assert "IDLE lane idle: carries nothing in this bind" in o and "2 judged and 2 passed on, 1 idle, 0 NOT judged, of 5" in o


def test_one_bit_that_ends_nowhere_is_not_judged(run):
    lat = dict(buses=[bus("h1", "p", "x", LEAF), bus("b", "x", "z", [["forward", "h1", i] for i in range(2)])])
    o = run(S0S, lanes=("a", "b", "h1"), lat=lat)[1]
    assert "NOT JUDGED lane h1: 1 bit(s) end at no judged lane" in o and "PASSED ON h1" not in o
    loop = dict(buses=[bus("h1", "p", "x", [["forward", "h2", 0]]), bus("h2", "x", "p", [["forward", "h1", 0]])])
    assert "NOT JUDGED lane h1: 1 bit(s)" in run(S0S, lanes=("a", "b", "h1", "h2"), lat=loop)[1]


# ---------------------------------------------------------------- not judged is never a pass
def test_what_could_not_be_judged_is_not_a_pass(run):
    even = [r[:5] + (12,) for r in S0S]
    rc, o = run(even, lanes=("a", "b", "c"))
    assert rc == 2 and "NOT JUDGED lane c: chain not checked, bind_latency.json not read" in o
    lost = dict(buses=[bus("h1", "p", "x", LEAF)])
    assert run(even, lanes=("a", "b", "h1"), lat=lost)[0] == 2
    r = W.check(dict(landing=[dict(sink_part="p", sink="s", src_part="q", members=[dict(sink_port="i", source="u.Q", lane="a", landed_stages=1)])]),
                dict(lanes=[dict(id="a")]), {}, joins={"u.fault": ["a"]})
    assert W.verdict(r) == 2 and "NOT CHECKED u.fault: OR / AND join of lanes a" in W.lines(r)


# ---------------------------------------------------------------- the real binder on the tiny example
import test_bind as TB  # noqa: E402

needs_yosys = pytest.mark.skipif(not TB.HAVE_YOSYS, reason="no Yosys (OT_BIND_YOSYS) and no docker")


@pytest.fixture
def bound(tmp_path, monkeypatch):
    def go(name, extra=0, known="", stop=None, on=True, join=None):
        def edit(p):
            TB._split_d0(p)                                 # snk.d0: 5 bits on lane a0s (2 cycles), 3 bits passed on by A1 (3 + 2 cycles)
            if extra:
                n = p["latency"]["lanes"]["a0y"]["cycles"] + extra
                p["latency"]["lanes"]["a0y"].update(cycles=n, pad=extra)
            for r in p["asbuilt"]["reducers"] if join else ():
                r.update(op=join, inst="for0")
        d = tmp_path / name
        d.mkdir()
        (d / "known.tsv").write_text(known)
        monkeypatch.delenv("OT_BIND_WORD_CHECK_STOP", raising=False)
        monkeypatch.delenv("OT_BIND_WORD_CHECK", raising=False)
        if on:
            monkeypatch.setenv("OT_BIND_WORD_CHECK", str(d / "known.tsv"))
        if stop:
            monkeypatch.setenv("OT_BIND_WORD_CHECK_STOP", stop)
        out = d / "o"
        rc = TB.run(TB.plan_copy(d, "die_plan_lanes.json", edit), out, "elab", "bind")
        rec = out / "bind_word_check.json"
        return rc, json.loads(rec.read_text()) if rec.is_file() else None, TB.report(out)
    return go


KEY = "PORT:S:snk:d0"


@needs_yosys
def test_one_cycle_more_on_a_lane_passed_on_moves_the_arrival_and_turns_red(bound):
    """S81-DIE-A 12-25: a projection that priced only the last lane missed exactly this"""
    rc, rec, rep = bound("a")
    base = {k: at for k, _, at in rec["torn"]}
    assert base[KEY] == "a0s=2 a1s=5" and rep["word_check"]["verdict"] == "TORN" and rc == 0        # reported, no stop
    known = "".join(f"{k}\tsettled\t{v}\n" for k, v in base.items())
    rc, rec, rep = bound("b", known=known, stop="1")
    assert rec["torn"] == [] and not [e for e in rep["errors"] if e.startswith("WORD_CHECK TORN")]
    rc, rec, rep = bound("c", extra=1, known=known, stop="1")
    assert [KEY, "reason given for other cycles", "a0s=2 a1s=6"] in rec["torn"]
    assert rc == 1 and any(e.startswith(f"WORD_CHECK TORN {KEY}") for e in rep["errors"])


@needs_yosys
def test_off_by_default_and_unusable_list_stops_only_with_the_stop_on(bound):
    rc, rec, rep = bound("a", on=False, stop="1")
    assert rc == 0 and rec is None and "word_check" not in rep
    rc, rec, rep = bound("b", known="x\ty\n")
    assert rc == 0 and rec is None and rep["word_check"]["verdict"] == "NOT USABLE"
    assert bound("c", known="x\ty\n", stop="1")[0] == 1


@needs_yosys
@pytest.mark.parametrize("op", ["or", "and"])
def test_a_lane_into_a_join_is_not_checked(bound, op):
    rec = bound("a", join=op)[1]
    assert rec["joins"] and all(v for v in rec["joins"].values())
