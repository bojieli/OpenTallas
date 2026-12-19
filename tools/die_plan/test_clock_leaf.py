"""CLOCK-LEAF 12-19: --allow-clock-leaf decides leaf-ness by LOADS not names; signoff_compare credit rule; GATE-5.
Local, no OpenROAD.   python3 -m pytest -q tools/die_plan/test_clock_leaf.py"""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import eol_ripset as E  # noqa: E402
import signoff_compare as S  # noqa: E402

FIX = json.load(open(HERE / "fixtures/eol_ripset_marks.json"))
MARKS = FIX["hd_turn_b"][1:]                       # the M6 pair: nets net5236 (EOL) and net8366 (blocker)
A, B = "u_ft_t_s1/net5236", "u_ft_t_s1/net8366"
LEAF = dict(loads=12, n_buffer_loads=0, is_leaf=True)
TRUNK = dict(loads=3, n_buffer_loads=1, is_leaf=False)


def info(a=None, b=None):
    out = {}
    for n, c in ((A, a), (B, b)):
        out[n] = dict(clock=c is not None, top_wire="M6", top_guide="M6")
        if c:
            out[n].update(c)
    return dict(nets=out, max_guide="M8")


def test_leaf_clock_net_is_ripped_and_held_by_fz_skip():
    p = E.plan(MARKS, info(a=LEAF), allow_clock_leaf=True)
    assert set(p["ripped_nets"]) == {A, B} and p["fz_skip"] == [A]
    assert p["markers"][0]["clock"] == [A] and p["allow_clock_leaf"] is True


def test_net_with_a_buffer_load_is_skipped_not_a_leaf_even_if_named_leaf():
    m = json.loads(json.dumps(MARKS))
    m[0]["srcs"][0] = "net:clknet_leaf_x"             # the trunk is named like a leaf on purpose
    ni = info(a=TRUNK)
    ni["nets"]["clknet_leaf_x"] = ni["nets"].pop(A)
    p = E.plan(m, ni, allow_clock_leaf=True)
    assert p["ripped_nets"] == [] and "not a leaf (1 buffer load)" in p["skipped"][0]["why"]


def test_leaf_named_like_a_trunk_is_a_leaf_by_loads():
    m = json.loads(json.dumps(MARKS))
    m[0]["srcs"][0] = "net:clknet_3_2_0_clk_t110"     # QC-DRC-REPAIR2's mid-tree name; here the census says leaf
    ni = info(a=LEAF)
    ni["nets"]["clknet_3_2_0_clk_t110"] = ni["nets"].pop(A)
    assert "clknet_3_2_0_clk_t110" in E.plan(m, ni, allow_clock_leaf=True)["ripped_nets"]


def test_missing_or_inconsistent_load_census_is_not_a_leaf():
    for bad in (dict(), dict(loads=0, n_buffer_loads=0, is_leaf=False), dict(loads=5, n_buffer_loads=0, is_leaf=False),
                dict(loads=5, n_buffer_loads=2, is_leaf=True)):
        p = E.plan(MARKS, info(a=bad), allow_clock_leaf=True)
        assert p["ripped_nets"] == [], bad


def test_blocker_clock_net_is_also_judged():
    p = E.plan(MARKS, info(a=LEAF, b=TRUNK), allow_clock_leaf=True)
    assert p["ripped_nets"] == [] and B in p["skipped"][0]["why"]


def test_without_the_flag_both_are_skipped_as_before():
    for c in (LEAF, TRUNK):
        p = E.plan(MARKS, info(a=c))
        assert p["ripped_nets"] == [] and "frozen" in p["skipped"][0]["why"]


def test_old_allow_clock_still_rips_any_clock_net():
    assert set(E.plan(MARKS, info(a=TRUNK), allow_clock=True)["ripped_nets"]) == {A, B}


def test_cli_flag_ignores_env_and_exit_codes(tmp_path, monkeypatch):
    (tmp_path / "m.json").write_text(json.dumps(MARKS))
    args = ["plan", str(tmp_path / "m.json"), str(tmp_path / "n.json"), str(tmp_path / "o")]
    (tmp_path / "n.json").write_text(json.dumps(info(a=LEAF)))
    monkeypatch.setenv("ECO_ALLOW_CLOCK", "0")
    assert E.main(args) == 3 and E.main(args + ["--allow-clock-leaf"]) == 0
    assert (tmp_path / "o/fz_skip.txt").read_text().split() == ["{%s}" % A]
    (tmp_path / "n.json").write_text(json.dumps(info(a=TRUNK)))
    assert E.main(args + ["--allow-clock-leaf"]) == 3


# --- load census from the odb (duck-typed fakes: the real odb module only exists inside openroad) ---
class Net:
    def __init__(self, name, sig="SIGNAL"):
        self.name, self.sig, self.its = name, sig, []

    def getName(self):
        return self.name

    def getSigType(self):
        return self.sig

    def getITerms(self):
        return self.its

    def getBTerms(self):
        return getattr(self, "bts", [])


class Master:
    def __init__(self, seq):
        self.seq = seq

    def isSequential(self):
        return self.seq

    def isBlock(self):
        return False


class Inst:
    def __init__(self, name, seq=True):
        self.name, self.its, self.master = name, [], Master(seq)

    def getMaster(self):
        return self.master

    def getName(self):
        return self.name

    def getITerms(self):
        return self.its


class MT:
    def getName(self):
        return "A"


class IT:
    def __init__(self, inst, net, out):
        self.inst, self.net, self.out = inst, net, out
        inst.its.append(self)
        if net is not None and not out:
            net.its.append(self)

    def getInst(self):
        return self.inst

    def getNet(self):
        return self.net

    def getMTerm(self):
        return MT()

    def isInputSignal(self):
        return not self.out

    def isOutputSignal(self):
        return self.out


def test_clock_load_info_classifies_leaf_and_trunk_by_what_the_loads_drive():
    leaf, trunk = Net("n_leaf", "CLOCK"), Net("n_trunk", "CLOCK")
    for i in range(3):                                   # flops: output drives a data net
        f = Inst("ff%d" % i)
        IT(f, leaf, False)
        IT(f, Net("q%d" % i), True)
    buf = Inst("cbuf")
    IT(buf, trunk, False)
    IT(buf, Net("clknet_child"), True)                   # the load drives a clock-pattern net
    ff = Inst("ffx")
    IT(ff, trunk, False)
    IT(ff, Net("qx"), True)
    assert E.clock_load_info(leaf) == dict(loads=3, n_buffer_loads=0, is_leaf=True)
    assert E.clock_load_info(trunk) == dict(loads=2, n_buffer_loads=1, is_leaf=False)
    inv = Inst("inv")                                    # drives a CLOCK-sigtype net with a plain name
    IT(inv, leaf, False)
    IT(inv, Net("plain_name", "CLOCK"), True)
    assert E.clock_load_info(leaf)["n_buffer_loads"] == 1
    assert E.clock_load_info(Net("empty"))["is_leaf"] is False


def test_combinational_load_with_plain_signal_output_is_not_a_sink():
    n = Net("n_c", "CLOCK")
    ff = Inst("ff")
    IT(ff, n, False)
    IT(ff, Net("q"), True)
    gate = Inst("and2", seq=False)                       # drives a SIGNAL net named plainly: not a clock by name or type
    IT(gate, n, False)
    IT(gate, Net("plain_signal"), True)
    assert E.clock_load_info(n) == dict(loads=2, n_buffer_loads=1, is_leaf=False)


def test_bterm_load_is_non_leaf():
    class BT:
        def getName(self):
            return "clk_o"
    n = Net("n_p", "CLOCK")
    ff = Inst("ff")
    IT(ff, n, False)
    IT(ff, Net("q"), True)
    assert E.clock_load_info(n)["is_leaf"] is True
    n.bts = [BT()]
    assert E.clock_load_info(n) == dict(loads=2, n_buffer_loads=1, is_leaf=False)


# --- signoff_compare ---
def rec(tt=-10.0, hold=5.0, drc=0, internal=0.0):
    return dict(checks=dict(setup_tt=dict(wns_ps=tt), hold_ff=dict(wns_ps=hold), drc=dict(count=drc)), internal_hold=dict(wns_ps=internal, complete=True))


def test_tt_tolerance_is_one_ps():
    assert S.compare(rec(), rec(tt=-11.0))["verdict"] == "PASS"
    assert S.compare(rec(), rec(tt=-11.1))["verdict"] == "FAIL"
    assert S.compare(rec(), rec(tt=-5.0))["verdict"] == "PASS"


def test_hold_worse_fails_equal_and_better_pass():
    assert S.compare(rec(), rec(hold=4.99))["verdict"] == "FAIL"
    assert S.compare(rec(), rec(hold=5.0))["verdict"] == "PASS"
    assert S.compare(rec(), rec(hold=6.0))["verdict"] == "PASS"


def test_drc_must_be_zero():
    assert S.compare(rec(), rec(drc=1))["verdict"] == "FAIL"
    assert S.compare(rec(drc=3), rec(drc=0))["verdict"] == "PASS"


def test_internal_ff_must_not_be_negative():
    assert S.compare(rec(), rec(internal=-0.01))["verdict"] == "FAIL"
    assert S.compare(rec(), rec(internal=0.0))["verdict"] == "PASS"


def test_incomplete_internal_census_is_incomplete_even_with_a_positive_number():
    for mark in (False, None):
        new = rec(internal=5.0)
        new["internal_hold"]["complete"] = mark
        assert S.compare(rec(), new)["verdict"] == "INCOMPLETE"
    new = rec()
    del new["internal_hold"]["complete"]
    assert S.compare(rec(), new)["verdict"] == "INCOMPLETE"


def test_missing_number_is_incomplete_never_pass():
    new = rec()
    del new["internal_hold"]
    r = S.compare(rec(), new)
    assert r["verdict"] == "INCOMPLETE" and "new.internal_ff_ps" in r["missing"]
    assert S.compare(dict(), rec())["verdict"] == "INCOMPLETE"


def test_four_numbers_reported_and_cli_exit_codes(tmp_path, capsys):
    (tmp_path / "c.json").write_text(json.dumps(rec()))
    (tmp_path / "n.json").write_text(json.dumps(rec(tt=-12.0)))
    assert S.main([str(tmp_path / "c.json"), str(tmp_path / "n.json")]) == 1
    out = json.loads(capsys.readouterr().out)
    assert set(out["new"]) == {"tt_ps", "hold_ps", "drc", "internal_ff_ps"} and out["tt_delta_ps"] == -2.0
    assert S.main([str(tmp_path / "c.json"), str(tmp_path / "c.json")]) == 0
    assert S.main([str(tmp_path / "c.json"), str(tmp_path / "nope.json")]) == 2


# --- GATE-5 ---
def nd(changed, n=None):
    return dict(nets_a=3, nets_b=3, stats={}, changed_nets=list(changed), n_changed=len(changed) if n is None else n)


def test_gate5_only_the_ripped_nets_changed():
    p = E.plan(MARKS, info(a=LEAF), allow_clock_leaf=True)
    assert E.gate5(nd([A, B]), p)["verdict"] == "PASS"
    r = E.gate5(nd([A, B, "other"]), p)
    assert r["verdict"] == "FAIL" and r["changed_not_ripped"] == ["other"]            # the extra net is NAMED
    r = E.gate5(nd([A, "other"]), p)
    assert r["verdict"] == "FAIL" and r["ripped_not_changed"] == [B] and r["changed_not_ripped"] == ["other"]
    assert E.gate5(nd([A]), p)["verdict"] == "FAIL"
    assert E.gate5(nd([]), dict(ripped_nets=[]))["verdict"] == "FAIL"


def test_gate5_reads_the_real_netdiff_output_file():
    real = json.load(open(HERE / "fixtures/netdiff_real_shape.json"))               # exact shape of netdiff.py's OUT (SIGN-QC-HEAD-R2 rip_scripts)
    p = E.plan(MARKS, info(a=LEAF), allow_clock_leaf=True)
    assert E.gate5(real, p)["verdict"] == "PASS"
    real["changed_nets"].append("zzz")
    real["n_changed"] += 1
    assert E.gate5(real, p)["changed_not_ripped"] == ["zzz"]


def test_gate5_fails_closed_on_missing_or_unknown_keys():
    p = E.plan(MARKS, info(a=LEAF), allow_clock_leaf=True)
    for bad in (dict(n_changed=2, changed=[A, B]), dict(n_changed=2), dict(changed_nets=[A, B]), dict(changed_nets="ab", n_changed=2),
                dict(changed_nets=[A, B], n_changed=3), [A, B]):
        with pytest.raises(E.Gate5Error):
            E.gate5(bad, p)


def test_gate5_cli_exit_codes(tmp_path):
    p = E.plan(MARKS, info(a=LEAF), allow_clock_leaf=True)
    (tmp_path / "p.json").write_text(json.dumps(p))
    for name, doc, rc in (("pass", nd([A, B]), 0), ("fail", nd([A, B, "x"]), 1), ("legacy", dict(n_changed=2, changed=[A, B]), 2)):
        (tmp_path / (name + ".json")).write_text(json.dumps(doc))
        assert E.main(["gate5", str(tmp_path / (name + ".json")), str(tmp_path / "p.json")]) == rc, name
    assert E.main(["gate5", str(tmp_path / "missing.json"), str(tmp_path / "p.json")]) == 2


def test_real_odb_leaf_and_trunk_classified():
    pytest.importorskip("odb")                          # only inside openroad -python in the image; no odb fixture is committed
    pytest.skip("README test 4 needs a real small odb from the image; not available on this workstation")


# --- review round 3: rebased on #397 (classes), is_register_load, self-exclusion, exit code 2 ---
def test_signoff_compare_incomplete_exit_code_is_2(tmp_path):
    new = rec()
    new["internal_hold"]["complete"] = False
    (tmp_path / "c.json").write_text(json.dumps(rec()))
    (tmp_path / "n.json").write_text(json.dumps(new))
    assert S.main([str(tmp_path / "c.json"), str(tmp_path / "n.json")]) == 2
    (tmp_path / "bad.json").write_text("{not json")
    assert S.main([str(tmp_path / "c.json"), str(tmp_path / "bad.json")]) == 2


def test_is_register_load_fails_closed_and_knows_blocks():
    class Bare:                                         # no getMaster at all
        pass

    class NoMaster:
        def getMaster(self):
            return None

    class M:
        def __init__(self, **k):
            for n, v in k.items():
                setattr(self, n, (lambda v=v: v))

    class WithMaster:
        def __init__(self, m):
            self.m = m

        def getMaster(self):
            return self.m
    assert E.is_register_load(Bare()) is False
    assert E.is_register_load(NoMaster()) is False
    assert E.is_register_load(WithMaster(object())) is False                      # master without isSequential/isBlock
    assert E.is_register_load(WithMaster(M(isSequential=True))) is True
    assert E.is_register_load(WithMaster(M(isSequential=False))) is False
    assert E.is_register_load(WithMaster(M(isSequential=False, isBlock=True))) is True       # a macro is a sink


def test_load_driving_only_its_own_net_is_not_a_buffer_load():
    n = Net("n_self", "CLOCK")
    ff = Inst("ff", seq=False)                           # combinational master, but its only output is the same net (self-exclusion)
    IT(ff, n, False)
    IT(ff, n, True)
    assert E.clock_load_info(n) == dict(loads=1, n_buffer_loads=0, is_leaf=True)


def test_recipe_classes_keep_the_leaf_rule():
    marks = FIX["ot_s81hd_he_epc"]
    ni = E.plan(marks, dict(nets={}), classes=("two-net", "same-net"))     # nets unknown: nothing ripped, but the plan runs with the recipe path
    assert ni["ripped_nets"] == []
    m2 = MARKS
    p = E.plan(m2, info(a=TRUNK), allow_clock_leaf=True, classes=("two-net", "same-net"))
    assert p["ripped_nets"] == [] and "not a leaf (1 buffer load)" in p["skipped"][0]["why"]
    p = E.plan(m2, info(a=LEAF), allow_clock_leaf=True, classes=("two-net", "same-net"))
    assert set(p["ripped_nets"]) == {A, B} and p["fz_skip"] == [A]


def test_frozen_clock_neighbour_obeys_the_leaf_rule():
    m = json.loads(json.dumps(MARKS))
    bx = m[0]["box"]
    m[0]["near"] = [dict(kind="wire", owner="nb_clk", box=[bx[0], bx[1], bx[2], bx[3]])]
    for census, ripped in ((LEAF, True), (TRUNK, False)):
        ni = info()
        ni["nets"]["nb_clk"] = dict(clock=True, top_wire="M6", top_guide="M6", **census)
        p = E.plan(m, ni, allow_clock_leaf=True, prev_marks=json.loads(json.dumps(m)))
        assert ("nb_clk" in p["ripped_nets"]) is ripped, census
        assert any("nb_clk" in n for n in p["notes"])


def test_cli_leaf_flag_ignores_env_and_refuses_explicit_allow_clock(tmp_path, monkeypatch):
    (tmp_path / "m.json").write_text(json.dumps(MARKS))
    args = ["plan", str(tmp_path / "m.json"), str(tmp_path / "n.json"), str(tmp_path / "o")]
    monkeypatch.setenv("ECO_ALLOW_CLOCK", "1")
    (tmp_path / "n.json").write_text(json.dumps(info(a=dict(loads=5, n_buffer_loads=2, is_leaf=False))))
    assert E.main(args + ["--allow-clock-leaf"]) == 3                       # env=1 does not widen the leaf rule
    assert json.loads((tmp_path / "o/plan.json").read_text())["ripped_nets"] == []
    assert E.main(args) == 0                                                # env alone keeps its old meaning
    (tmp_path / "n.json").write_text(json.dumps(info(a=LEAF)))
    assert E.main(args + ["--allow-clock-leaf"]) == 0
    with pytest.raises(SystemExit) as ex:
        E.main(args + ["--allow-clock", "--allow-clock-leaf"])
    assert ex.value.code == 2


def test_leaf_neighbour_without_the_flag_stays_frozen_and_plan_json_key_only_when_true():
    m = json.loads(json.dumps(MARKS))
    m[0]["near"] = [dict(kind="wire", owner="nb_clk", box=list(m[0]["box"]))]
    ni = info()
    ni["nets"]["nb_clk"] = dict(clock=True, top_wire="M6", top_guide="M6", **LEAF)
    p = E.plan(m, ni, prev_marks=json.loads(json.dumps(m)))
    assert "nb_clk" not in p["ripped_nets"] and any("frozen CLOCK neighbour nb_clk" in n for n in p["notes"])
    assert "allow_clock_leaf" not in p
    assert E.plan(m, ni, allow_clock_leaf=True, prev_marks=json.loads(json.dumps(m)))["allow_clock_leaf"] is True
