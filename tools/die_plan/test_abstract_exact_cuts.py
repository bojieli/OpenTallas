"""abstract_exact CUT OBS (S81-COLMERGE-R2 12-15): write_abstract_lef writes no cut layer, so the generator adds the core's own
V4/V5/V6 cuts at the pins (and at the outline) as cut-layer OBS.  Before: 17 of 17 S81 column masters had no V4 at all, 447
V4.S.1-2-3 + 2 SHORT.V4 merged-DRC markers in 18 of 18 failing columns."""
import json
import re
import sys
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abstract_exact as AE  # noqa: E402
import core_cut_keepout as CCK  # noqa: E402

HEAD = """VERSION 5.8 ;
MACRO core
  CLASS BLOCK ;
  SIZE 100 BY 50 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT  40 20 40.5 20.024 ;
    END
  END a
  PIN ck
    DIRECTION INPUT ;
    USE CLOCK ;
    PORT
      LAYER M5 ;
        RECT  60 10 60.024 10.5 ;
    END
  END ck
  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M5 ;
        RECT  12 1 12.12 49 ;
    END
  END VDD
"""
BLANKET = HEAD + "  OBS\n" + "".join(f"    LAYER M{i} ;\n     RECT  0 0 100 50 ;\n" for i in range(1, 6)) + "  END\nEND core\n"
EXACT = HEAD + "  OBS\n" + "".join(f"    LAYER M{i} ;\n     RECT  0 0 100 50 ;\n" for i in range(1, 4)) + \
    "    LAYER M4 ;\n     RECT  1 10 30 10.024 ;\n    LAYER M5 ;\n     RECT  20 1 20.024 49 ;\n  END\nEND core\n"
AT_PIN = (40100, 20000, 40124, 20024)          # the core's own via on pin a (the pin-access stack)
NEAR_PIN = (40540, 20000, 40564, 20024)        # 40 nm past the end of pin a: a parent via on the pin end is 40 nm from it
FAR = (30000, 30000, 30024, 30024)             # under core metal far from any pin: the metal OBS already keeps the parent away
ON_PG = (12048, 25000, 12072, 25024)           # on the VDD strap: not a landing of a parent signal via
AT_EDGE = (10000, 20, 10024, 44)               # 20 nm inside the outline
AT_CLOCK = (60000, 10100, 60024, 10124)        # V5 on the M5 clock pin
CUTS = {"V4": [list(AT_PIN), list(NEAR_PIN), list(FAR), list(ON_PG), list(AT_EDGE)], "V5": [list(AT_CLOCK)], "V3": [[0, 0, 24, 24]]}


def cut_obs(path):
    got, obs, lay = {}, False, None
    for ln in Path(path).read_text().splitlines():
        t = ln.split()
        if t == ["OBS"]:
            obs = True
        elif t == ["END"]:
            obs = False
        elif obs and t[:1] == ["LAYER"]:
            lay = t[1]
        elif obs and lay and lay.startswith("V") and t[:1] == ["RECT"]:
            got.setdefault(lay, set()).add(tuple(int(round(float(v) * 1000)) for v in t[1:5]))
    return got


def files(tmp_path, base=BLANKET, detail=EXACT, cuts=CUTS):
    b, d, c = tmp_path / "b.lef", tmp_path / "d.lef", tmp_path / "cuts.json"
    b.write_text(base)
    d.write_text(detail)
    c.write_text(json.dumps(cuts))
    return b, d, c


def test_form_emits_the_core_cuts_at_the_pins_as_cut_obs(tmp_path):
    b, d, c = files(tmp_path)
    o, r = tmp_path / "o.lef", tmp_path / "r.json"
    assert AE.form(b, d, o, r, cuts=str(c)) == 0
    rec = json.loads(r.read_text())
    assert rec["verdict"] == "OK" and rec["check_ok"] and rec["cut_obs_added"] == {"V4": 3, "V5": 1}
    assert cut_obs(o) == {"V4": {AT_PIN, NEAR_PIN, AT_EDGE}, "V5": {AT_CLOCK}}


def test_cut_obs_changes_nothing_else(tmp_path):
    """the view with cuts is the view without cuts plus the cut-layer OBS lines, byte for byte"""
    b, d, c = files(tmp_path)
    plain, cut = tmp_path / "plain.lef", tmp_path / "cut.lef"
    assert AE.form(b, d, plain) == 0
    assert AE.form(b, d, cut, cuts=str(c)) == 0
    added = [ln for ln in cut.read_text().splitlines() if ln not in plain.read_text().splitlines()]
    assert all(re.match(r"\s*(LAYER V[45] ;|RECT  [\d. ]+ ;)$", ln) for ln in added) and len(added) == 6
    stripped = re.sub(r"    LAYER V\d ;\n(     RECT  [^\n]*\n)*", "", cut.read_text())
    assert stripped == plain.read_text()


def test_routing_layers_need_nothing_but_the_cuts_still_land(tmp_path):
    """an already exact view (NOTHING-TO-DO on M4-M7) still gets the cut OBS: blanket or exact, no LEF had any V4"""
    b, d, c = files(tmp_path, base=EXACT)
    o, r = tmp_path / "o.lef", tmp_path / "r.json"
    assert AE.form(b, d, o, r) == 1 and not o.exists()             # unchanged without --cuts
    assert AE.form(b, d, o, r, cuts=str(c)) == 0
    assert json.loads(r.read_text())["verdict"] == "CUTS-ONLY"
    assert cut_obs(o) == {"V4": {AT_PIN, NEAR_PIN, AT_EDGE}, "V5": {AT_CLOCK}}
    assert AE.add_cut_obs(o, o, CUTS) == {}                         # idempotent: no cut is written twice
    assert cut_obs(o)["V4"] == {AT_PIN, NEAR_PIN, AT_EDGE}


def test_unreadable_or_malformed_cuts_refuse_the_form(tmp_path):
    b, d, c = files(tmp_path)
    o, r = tmp_path / "o.lef", tmp_path / "r.json"
    assert AE.form(b, d, o, r, cuts=str(tmp_path / "missing.json")) == 2
    assert json.loads(r.read_text())["verdict"] == "REFUSED" and not o.exists()
    for bad in ([[1, 2, 3, 4]], {"V4": [[1, 2, 3]]}, {"V4": [[1.5, 2, 3, 4]]}):
        c.write_text(json.dumps(bad))
        assert AE.form(b, d, o, r, cuts=str(c)) == 2 and not o.exists()


def test_cuts_only_keeps_the_view_in_place(tmp_path):
    """NOTHING-TO-DO + cuts adds the cut OBS to the existing out (stage1_fast: a newer $L than its .blanket), never to base"""
    b, d, c = files(tmp_path, base=EXACT)
    o, r = tmp_path / "o.lef", tmp_path / "r.json"
    o.write_text(EXACT.replace("RECT  1 10 30 10.024", "RECT  1 10 31 10.024"))
    assert AE.form(b, d, o, r, cuts=str(c)) == 0
    assert "RECT  1 10 31 10.024" in o.read_text() and cut_obs(o)["V5"] == {AT_CLOCK}


def test_failed_cut_obs_refuses_the_formed_view(tmp_path, monkeypatch):
    b, d, c = files(tmp_path)
    o, r = tmp_path / "o.lef", tmp_path / "r.json"

    def boom(*a):
        raise ValueError("no OBS")
    monkeypatch.setattr(AE, "add_cut_obs", boom)
    assert AE.form(b, d, o, r, cuts=str(c)) == 2
    assert "no OBS" in json.loads(r.read_text())["cut_obs_error"]


def test_receipt_lists_pins_whose_own_via_is_now_cut_obs(tmp_path):
    b, d, c = files(tmp_path)
    o, r = tmp_path / "o.lef", tmp_path / "r.json"
    assert AE.form(b, d, o, r, cuts=str(c)) == 0
    assert json.loads(r.read_text())["pins_under_cut_obs"] == {"a": 1, "ck": 1}


def test_cli_with_the_cut_env_set_is_still_the_cli(tmp_path):
    import subprocess
    b, d, c = files(tmp_path)
    env = dict(AE_CUTS_ODB="/nonexistent.odb", PATH="/usr/bin:/bin")
    p = subprocess.run([sys.executable, "-I", AE.__file__, "form", "--base", str(b), "--detail", str(d), "--out", str(tmp_path / "o.lef"),
                        "--cuts", str(c)], env=env, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr


def test_a_view_without_obs_gets_an_obs_section(tmp_path):
    v = tmp_path / "v.lef"
    v.write_text(HEAD + "END core\n")
    assert AE.add_cut_obs(v, v, CUTS) == {"V4": 3, "V5": 1}
    text = v.read_text()
    assert text.index("  OBS\n") > text.index("  END VDD") and text.rstrip().endswith("END core")
    assert cut_obs(v)["V5"] == {AT_CLOCK}


def test_pin_rule_is_the_core_cut_keepout_rule():
    """the generator and the GDS-side repair (core_cut_keepout pin select) pick the same cuts at the pins"""
    assert AE.CUT_METALS == CCK.CUT_METALS and AE.CUT_NEAR_NM == CCK.NEAR
    pins = AE.non_pg_pin_rects(HEAD.splitlines())
    away = {L: [r for r in rs if r != list(AT_EDGE)] for L, rs in CUTS.items()}
    got = AE.select_cuts(away, pins, 100000, 50000)
    want = CCK.cut_obs(away, pins)
    assert {L: set(rs) for L, rs in got.items()} == {L: set(rs) for L, rs in want.items()} == {"V4": {AT_PIN, NEAR_PIN},
                                                                                               "V5": {AT_CLOCK}}


class _Box:
    def __init__(self, layer, r):
        self.layer, self.r = layer, r

    def getTechLayer(self):
        return types.SimpleNamespace(getName=lambda: self.layer)

    def xMin(self):
        return self.r[0]

    def yMin(self):
        return self.r[1]

    def xMax(self):
        return self.r[2]

    def yMax(self):
        return self.r[3]


VIA45 = types.SimpleNamespace(getBoxes=lambda: [_Box("M4", (-20, -12, 20, 12)), _Box("V4", (-12, -12, 12, 12)),
                                                _Box("M5", (-12, -20, 12, 20))])


def _fake_odb(shapes, swires=(), origin=(0, 0)):
    """a block with one net: routed via shapes (via, x, y) and special-wire via boxes (via, x, y, as an odb.Point-like)"""
    class Itr:
        def begin(self, w):
            self.paths = [list(shapes)]

        def getNextPath(self, path):
            if not self.paths:
                return False
            self.cur = self.paths.pop(0)
            return True

        def getNextShape(self, ps):
            if not self.cur:
                return False
            via, x, y = self.cur.pop(0)
            ps.shape = types.SimpleNamespace(isVia=lambda: True, getTechVia=lambda: via, getVia=lambda: None,
                                             getViaXY=lambda: (x, y))
            return True
    sw = types.SimpleNamespace(getWires=lambda: [types.SimpleNamespace(isVia=lambda: True, getTechVia=lambda: v, getBlockVia=lambda: None,
                                                                       getViaXY=lambda x=x, y=y: types.SimpleNamespace(x=lambda: x, y=lambda: y))
                                                 for v, x, y in swires])
    net = types.SimpleNamespace(getSWires=lambda: [sw], getWire=lambda: object())
    die = types.SimpleNamespace(xMin=lambda: origin[0], yMin=lambda: origin[1])
    blk = types.SimpleNamespace(getDbUnitsPerMicron=lambda: 1000, getNets=lambda: [net], getDieArea=lambda: die)
    odb = types.SimpleNamespace(dbWirePathItr=Itr, dbWirePath=types.SimpleNamespace, dbWirePathShape=types.SimpleNamespace)
    return odb, blk


def test_cut_export_reads_routed_and_special_vias():
    odb, blk = _fake_odb([(VIA45, 1000, 80)], [(VIA45, 5000, 5000)])
    assert AE.odb_cuts(odb, blk) == {"V4": [[988, 68, 1012, 92], [4988, 4988, 5012, 5012]]}


def test_cut_export_is_in_the_view_frame():
    """a die that does not start at (0, 0): cuts stay in raw block coordinates, the frame write_abstract_lef writes the pins in
    (OpenROAD 26Q3, DIEAREA ( 1000 2000 ): pin at 1.988 2 in the LEF, via cut at 1988 2068 in the export)"""
    odb, blk = _fake_odb([(VIA45, 2000, 2080)], [(VIA45, 3000, 3000)], origin=(1000, 2000))
    assert AE.odb_cuts(odb, blk) == {"V4": [[1988, 2068, 2012, 2092], [2988, 2988, 3012, 3012]]}


def _run_kit_abstract_block(tmp_path, cut_export_ok):
    """the run_kit.sh post-route abstract step, unescaped by bash exactly as the kit container sees it, run with stub tools"""
    import subprocess
    import gen_phys
    rk = gen_phys.RUN_KIT
    i = rk.rfind("\n", 0, rk.index("[ -f /work/abstract_exact.py ] && { [ $GOAL = route ]")) + 1
    end = "(blanket view kept)\\\" | tee -a /work/abstract_exact.log; fi; done; fi;"
    block = rk[i:rk.index(end, i) + len(end)]
    inner = subprocess.run(["bash", "-c", 'GOAL=route; inner="%s"; printf "%%s" "$inner"' % block], capture_output=True, text=True,
                           check=True).stdout
    k, bin_ = tmp_path / "kit", tmp_path / "bin"
    (k / "run/results/asap7/x/base").mkdir(parents=True)
    (k / "run/results/asap7/x/base/6_final.odb").write_text("")
    (k / "run/results/asap7/x/base/x.lef").write_text("blanket\n")
    (k / "abstract_exact.py").write_text("")
    bin_.mkdir()
    (bin_ / "openroad").write_text('#!/bin/bash\nif [ -n "$AE_CUTS_ODB" ]; then %s; echo "{}" > "$AE_CUTS_OUT"; exit 0; fi\n'
                                   'touch %s/abstract_exact_b0.lef\n' % ("true" if cut_export_ok else "exit 3", k))
    (bin_ / "python3").write_text('#!/bin/bash\necho "$@" >> %s/form_args\n' % k)
    for f in ("openroad", "python3"):
        (bin_ / f).chmod(0o755)
    r = subprocess.run(["bash", "-c", "rc=0; " + inner.replace("/work", str(k))], env=dict(PATH="%s:/usr/bin:/bin" % bin_),
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return k, r.stdout


def test_run_kit_hands_the_core_cuts_to_the_form(tmp_path):
    k, out = _run_kit_abstract_block(tmp_path, True)
    args = (k / "form_args").read_text()
    assert "abstract_exact.py form" in args and "--cuts %s/abstract_exact_cuts.json" % k in args
    assert "ABSTRACT_EXACT rc 0" in out and (k / "abstract_exact_cuts.json").is_file()      # kept beside the receipt


def test_run_kit_says_when_the_cut_export_fails(tmp_path):
    k, out = _run_kit_abstract_block(tmp_path, False)
    assert "cut export failed" in out and "--cuts" not in (k / "form_args").read_text()
