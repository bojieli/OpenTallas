"""Which wires the router's DRC reads differently from the database.  READS was measured with check_drc (openroad/orfs:asap7lock-ot6, 12-25):
test shapes on M3 to M8 lay over the continued wire, and the layer with the Short marker is the layer the DRC had read."""
import os
import random
import shutil
import subprocess

import pytest

import wire_form as W

P, Q, R = ("PT", 0, 0), ("PT", 100, 0), ("PT", 100, 100)


def via(lo):
    return ("VIA", lo, lo + 1, "VIA%d%d" % (lo, lo + 1))


# name: (start level, vias, true level, level the DRC read)
READS = {"down": (5, [4], 4, 4), "up": (4, [4], 5, 5), "up2": (4, [4, 5], 6, 6), "down2": (6, [5, 4], 4, 5), "down3": (7, [6, 5, 4], 4, 5),
         "down_up": (5, [4, 4], 5, 4), "up_down": (5, [5, 5], 5, 6), "up_up_down": (5, [5, 6, 6], 6, 7)}


@pytest.mark.parametrize("name", READS)
@pytest.mark.parametrize("last,points", [(Q, 1), (("RECT",), 0)])
def test_measured_vias(name, last, points):
    start, vias, true, read = READS[name]
    got = W.judge_ops([("NEW", start), P] + [via(v) for v in vias] + [last])
    if read == true:
        assert got == []
    else:
        assert [(g["kind"], g["true"], g["read"]) for g in got] == [("wrong_layer", true, read)]


def test_points_between_the_vias_do_not_change_what_it_compares_with():
    got = W.judge_ops([("NEW", 6), P, Q, via(5), R, via(4), P])
    assert [(g["true"], g["read"], g["at"]) for g in got] == [(4, 5, [100, 100])]


@pytest.mark.parametrize("name", READS)
def test_a_new_piece_after_every_via_is_always_read_right(name):
    start, vias, _t, _r = READS[name]
    ops, cur = [("NEW", start), P, Q], start
    for v in vias:
        ops += [("NEW", cur), Q, via(v)]
        cur = v if cur == v + 1 else v + 1
    assert W.judge_ops(ops + [("NEW", cur), Q, R]) == []


@pytest.mark.parametrize("ops,unread", [
    ([P, ("RECT",)], 0), ([P, Q, ("RECT",)], 1), ([P, Q, ("RECT",), R], 1), ([P, ("RECT",), Q], 0), ([P, ("RECT",), ("RECT",)], 0),
    ([P, ("RECT",), via(4)], 0), ([P, Q, via(4), ("RECT",), via(4)], 0), ([P, via(4), Q, ("RECT",)], 1), ([P, Q, ("NEW", 4), Q, ("RECT",)], 0)])
def test_measured_patches(ops, unread):
    got = W.judge_ops([("NEW", 4)] + ops)
    assert [g["kind"] for g in got] == ["unread_patch"] * unread


@pytest.mark.parametrize("ops", [[P], [("NEW", 4), P, via(6)], [("NEW", 4), ("WHAT",)]])
def test_unknown_steps_are_errors(ops):
    with pytest.raises(ValueError):
        W.judge_ops(ops)


def test_text_says_not_provable_and_no_rebuild():
    t = W.text(dict(wires=9, nets=dict(wrong_layer=1, unread_patch=0), first=[dict(net="a/b", after_via="VIA45", layer="M4", read_as="M5", at=[1, 2])]))
    assert t.startswith("NOT PROVABLE") and "a/b after VIA45 on M4 read as M5 at [1, 2]" in t and "no rebuild" in t


class Layer:
    def __init__(self, n):
        self.n = n

    def getRoutingLevel(self):
        return self.n

    def getName(self):
        return "M%d" % self.n


class TechVia:
    def __init__(self, lo):
        self.lo = lo

    def getBottomLayer(self):
        return Layer(self.lo)

    def getTopLayer(self):
        return Layer(self.lo + 1)

    def getName(self):
        return "VIA%d%d" % (self.lo, self.lo + 1)


class Decoder:
    """dbWireDecoder over a list of (step, value)"""
    PATH, JUNCTION, SHORT, VWIRE, POINT, POINT_EXT, VIA, TECH_VIA, RECT, ITERM, BTERM, RULE, END_DECODE, OTHER = range(14)

    def begin(self, wire):
        self.w = iter(wire + [(self.END_DECODE, None)])

    def next(self):
        k, self.v = next(self.w)
        return k

    getLayer = getPoint = getTechVia = getVia = lambda self: self.v


class Odb:
    dbWireDecoder = Decoder


class Block:
    """block, database, tech and nets in one"""
    def __init__(self, wires):
        self.wires = wires

    getDb = getTech = lambda self: self

    def findRoutingLayer(self, n):
        return Layer(n)

    def getNets(self):
        class Net:
            def __init__(self, n, w):
                self.getName, self.getWire = (lambda: n), (lambda: w)
        return [Net(n, w) for n, w in self.wires.items()]


D = Decoder
GOOD = [(D.PATH, Layer(5)), (D.ITERM, None), (D.POINT, (0, 0)), (D.POINT, (9, 0)), (D.TECH_VIA, TechVia(4)), (D.POINT, (9, 9))]
BAD = [(D.PATH, Layer(6)), (D.POINT, (0, 0)), (D.VIA, TechVia(5)), (D.TECH_VIA, TechVia(4)), (D.POINT_EXT, (9, 9))]
PATCH = [(D.JUNCTION, Layer(5)), (D.POINT, (0, 0)), (D.POINT, (9, 0)), (D.RECT, None)]


def test_scan_counts_the_nets_and_names_net_layer_and_place():
    r = W.scan(Odb, Block(dict(good=GOOD, none=None, bad=BAD, bad2=BAD, patch=PATCH)))
    assert r["wires"] == 4 and r["nets"] == dict(wrong_layer=2, unread_patch=1)
    assert [f["net"] for f in r["first"]] == ["bad", "bad2", "patch"]
    assert r["first"][0] == dict(net="bad", findings=1, kind="wrong_layer", after_via="VIA45", layer="M4", read_as="M5", at=[0, 0])
    r = W.scan(Odb, Block(dict(bad=BAD, bad2=BAD)), cap=1)
    assert r["nets"]["wrong_layer"] == 2 and len(r["first"]) == 1         # the list is short, the count is not


def test_scan_starts_again_with_each_piece():
    """the layer of the first piece must not be used for the vias of the second"""
    assert W.scan(Odb, Block(dict(n=GOOD + [(D.PATH, Layer(4)), (D.POINT, (9, 9)), (D.TECH_VIA, TechVia(4)), (D.POINT, (20, 9)), (D.PATH, Layer(6)),
                                            (D.POINT, (0, 0)), (D.TECH_VIA, TechVia(6)), (D.POINT, (3, 0))])))["nets"]["wrong_layer"] == 0


def test_scan_stops_on_a_wire_step_it_does_not_know():
    with pytest.raises(ValueError, match="net n: wire step"):
        W.scan(Odb, Block(dict(n=GOOD + [(D.OTHER, None)])))


IMAGE = os.environ.get("OT_TEST_IMAGE", "openroad/orfs:asap7lock-ot6")
MAKE = r'''
import json, odb, random
LEF = "/OpenROAD-flow-scripts/flow/platforms/asap7/lef/"
db = odb.dbDatabase.create(); odb.read_lef(db, LEF + "asap7_tech_1x_201209.lef"); T = db.getTech(); random.seed(@SEED@)
b = odb.dbBlock.create(odb.dbChip.create(db, T), "wf"); b.setDefUnits(1000); b.setDieArea(odb.Rect(0, 0, 364000, 16000))
def enc(n):
    x = odb.dbNet.create(b, n); e = odb.dbWireEncoder(); e.begin(odb.dbWire.create(x)); return e
truth = {}
for k in range(30):
    x, y, cur = 2000 + 12000 * k, 2000, random.choice((4, 5, 6)); e = enc("v%d" % k); e.newPath(T.findLayer("M%d" % cur), "ROUTED"); e.addPoint(x, y); s = 0
    for step in range(4):
        nx, ny = (x + 1700, y) if cur % 2 == 0 else (x, y + 1700); e.addPoint(nx, ny); truth["%d_%d" % (k, s)] = cur
        for i in range(6):
            p = enc("p%d_%d_%d" % (k, s, i + 3)); p.newPath(T.findLayer("M%d" % (i + 3)), "ROUTED"); d = 250 + 230 * i
            for q in (((x + d, y), (x + d + 60, y)) if cur % 2 == 0 else ((x, y + d), (x, y + d + 60))): p.addPoint(*q)
            p.end()
        x, y, s, j = nx, ny, s + 1, None
        for _ in range(random.choice((1, 1, 2, 3)) if step < 3 else 0):
            lo = cur if cur == 3 or (cur < 7 and random.random() < .5) else cur - 1; j = e.addTechVia(T.findVia("VIA%d%d" % (lo, lo + 1))); cur = lo + 1 if cur == lo else lo
        r = random.random()
        if j and r < .15: e.newPath(j)
        elif j and r < .3: e.newPath(T.findLayer("M%d" % cur), "ROUTED"); e.addPoint(x, y)
    e.end()
g = odb.dbGCellGrid.create(b); g.addGridPatternX(0, 638, 570); g.addGridPatternY(0, 28, 570)
json.dump(truth, open("/w/truth.json", "w")); odb.write_db(db, "/w/x.odb")
'''


@pytest.mark.skipif(not shutil.which("docker") or subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True).returncode != 0, reason="no router image")
def test_the_scan_agrees_with_the_real_check_drc(tmp_path):
    """random wires: the scan names exactly the nets whose metal the real check_drc reads on a wrong layer"""
    import json
    import re
    from pathlib import Path
    seed = random.randrange(10 ** 6)
    (tmp_path / "make.py").write_text(MAKE.replace("@SEED@", str(seed)))
    (tmp_path / "c.tcl").write_text("read_db /w/x.odb\ndrt::check_drc -output_file /w/c.rpt\n")
    (tmp_path / "wire_form.py").write_text(Path(W.__file__).read_text())
    for step in (["-python", "-exit", "/w/make.py"], ["-python", "-exit", "/w/wire_form.py"], ["-exit", "/w/c.tcl"]):
        subprocess.run(["docker", "run", "--rm", "--network", "none", "--memory", "8g", "--cpus", "2", "--user", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/w" % tmp_path,
                        "-e", "ODB=/w/x.odb", "-e", "OUT=/w/form.json", IMAGE, "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad", "-no_init"] + step,
                       check=True, capture_output=True, timeout=300)
    truth, read = json.loads((tmp_path / "truth.json").read_text()), {}
    for m in re.split(r"(?=violation type)", (tmp_path / "c.rpt").read_text()):
        nets = set(re.findall(r"net:(\w+)", m)) if re.search(r"violation type: *Short", m) else ()
        for n in nets:
            if n[0] == "p" and "v" + n[1:].split("_")[0] in nets:
                k, s, level = n[1:].split("_")
                read.setdefault("%s_%s" % (k, s), set()).add(int(level))
    assert set(read) == set(truth), seed
    want = {"v" + k.split("_")[0] for k in truth if read[k] != {truth[k]}}
    form = json.loads((tmp_path / "form.json").read_text())
    assert want and {f["net"] for f in form["first"]} == want and form["nets"]["wrong_layer"] == len(want), seed
