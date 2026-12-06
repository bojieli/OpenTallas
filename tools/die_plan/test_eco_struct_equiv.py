"""eco_struct_equiv.compare on synthetic netlists (no OpenROAD needed): what passes, what is only classified, what fails."""
import collections, copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eco_struct_equiv as E

R = "_ASAP7_75t_R"
def db(insts, ports):
    """insts {name: (master, {pin: net})}; outputs are Y/Q/QN; ports {name: (io, net)}."""
    I, drv = {}, collections.defaultdict(list)
    for n, (m, pins) in insts.items():
        p = {k: ("OUTPUT" if k in ("Y", "Q", "QN", "H", "L") else "INPUT", v) for k, v in pins.items()}
        f = E.fam(m); I[n] = (m, f, E.kind(f, p), p)
        for k, (io, net) in p.items():
            if io == "OUTPUT": drv[net].append(("I", n, k))
    for n, (io, net) in ports.items():
        if io == "INPUT": drv[net].append(("P", n))
    return dict(insts=I, ports=dict(ports), drv=drv, nload={}, load_s=0)
def base():
    return ({"g": ("AND2x2" + R, {"A": "a", "B": "b", "Y": "n1"}),
             "lk": ("DLLx1" + R, {"CLK": "ck", "D": "n1", "Q": "n2"}),
             "f": ("DFFHQNx1" + R, {"CLK": "ck", "D": "n2", "QN": "qn"}),
             "o": ("INVx1" + R, {"A": "qn", "Y": "z"})},
            {"a": ("INPUT", "a"), "b": ("INPUT", "b"), "ck": ("INPUT", "ck"), "z": ("OUTPUT", "z")})
def run(edit):
    i, p = base(); i2, p2 = copy.deepcopy(i), copy.deepcopy(p); edit(i2, p2)
    return E.compare(db(i, p), db(i2, p2))

def test_identity_and_buffers_resize_rename():
    def ed(i, p):
        i["g"] = ("AND2x4" + R, {"A": "a_buf", "B": "b", "Y": "renamed"})            # resize + net rename
        i["hb"] = ("HB4xp67" + R, {"A": "a", "Y": "a_buf"})                           # hold pad on a data pin
        i["lk"][1]["D"] = "renamed"
        i["ckb"] = ("BUFx4" + R, {"A": "ck", "Y": "ck2"}); i["f"][1]["CLK"] = "ck2"  # clock retap in one tree
        i["i1"] = ("INVx2" + R, {"A": "b", "Y": "bn"}); i["i2"] = ("INVx2" + R, {"A": "bn", "Y": "bb"}); i["g"][1]["B"] = "bb"
    r = run(ed)
    assert r["verdict"] == "EQUIVALENT" and r["mismatches"] == 0 and r["resized"] == 1, r
    assert r["counts"]["added_buf"] == 2 and r["counts"]["added_inv"] == 2
def test_input_permutation_of_symmetric_gate():
    r = run(lambda i, p: i["g"][1].update(A="b", B="a"))
    assert r["verdict"] == "EQUIVALENT" and r["input_permutations"] == 1, r
def test_wrong_driver_and_single_inverter_fail():
    r = run(lambda i, p: i["lk"][1].update(D="a"))
    assert r["verdict"] == "DIFFERENT" and r["mismatch_classes"] == {"pin": 1}, r
    def inv(i, p):
        i["x"] = ("INVx1" + R, {"A": "n1", "Y": "n1n"}); i["lk"][1]["D"] = "n1n"
    assert run(inv)["verdict"] == "DIFFERENT"
    assert run(lambda i, p: i.__setitem__("g", ("OR2x2" + R, i["g"][1])))["mismatch_classes"] == {"master": 1}
def test_output_port_driver_checked():
    assert run(lambda i, p: p.__setitem__("z", ("OUTPUT", "qn")))["mismatch_classes"] == {"port": 1}
def test_latch_bypass_is_declared_not_passed():
    r = run(lambda i, p: i["f"][1].update(D="n1"))
    assert r["verdict"] == "DIFFERENT_DECLARED" and r["declared"] == {"latch_bypass": 1}, r
def test_added_register_rank_is_declared_not_passed():
    def ed(i, p):
        i["rk"] = ("DFFHQNx1" + R, {"CLK": "ck", "D": "n1", "QN": "rq"}); i["ri"] = ("INVx1" + R, {"A": "rq", "Y": "n1d"})
        i["lk"][1]["D"] = "n1d"
    r = run(ed)
    assert r["verdict"] == "DIFFERENT_DECLARED" and r["declared"] == {"rank_plus1": 1}, r
    assert r["rank_clock"] == {"same_clock_root_as_sink": 1}
def test_rank_with_wrong_polarity_fails():
    def ed(i, p):
        i["rk"] = ("DFFHQNx1" + R, {"CLK": "ck", "D": "n1", "QN": "rq"}); i["lk"][1]["D"] = "rq"
    assert run(ed)["verdict"] == "DIFFERENT"
