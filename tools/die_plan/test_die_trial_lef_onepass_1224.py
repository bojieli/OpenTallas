"""LEF-ONEPASS 12-24 (COORD, HEAD die kit: 3 h in ports_at_block_pins, one read of a 1 GB abstract per boundary port): the wanted pins are grouped per file and read in ONE pass.
The result equals the former per-pin function on every pin of a small LEF set (missing pin, name[0], two macros in one file, OBS first, macro absent), and the files are opened once."""
import builtins
import os
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import die_trial as DT  # noqa: E402


def old_lef_pin_rect(path, macro, pin):
    """the function of main before this change (oracle)"""
    inm = cur = None
    size = layer = None
    want = {pin, pin + "[0]"}
    with open(path) as fh:
        for ln in fh:
            t = ln.split()
            if not t:
                continue
            if t[0] == "MACRO":
                inm = t[1] == macro
            elif not inm:
                continue
            elif t[0] == "SIZE":
                size = (float(t[1]), float(t[3]))
            elif t[0] == "OBS":
                return None
            elif t[0] == "PIN":
                cur = t[1] if t[1] in want else None
            elif cur and t[0] == "LAYER":
                layer = t[1]
            elif cur and t[0] == "RECT":
                return (layer, *map(float, t[1:5])), size
    return None


A = """MACRO m1
  SIZE 100 BY 50 ;
  PIN p
    PORT
      LAYER M7 ;
        RECT 1 2 3 4 ;
        RECT 9 9 9.5 9.5 ;
    END
  END p
  PIN q[0]
    PORT
      LAYER M8 ;
        RECT 5 6 7 8 ;
    END
  END q[0]
  PIN r
    PORT
      LAYER M9 ;
        RECT 11 12 13 14 ;
    END
  END r
  OBS
    LAYER M7 ;
      RECT 0 0 1 1 ;
  END
  PIN late
    PORT
      LAYER M7 ;
        RECT 70 70 71 71 ;
    END
  END late
END m1
MACRO m2
  SIZE 20 BY 10 ;
  PIN p
    PORT
      LAYER M5 ;
        RECT 0.5 0.5 0.6 0.7 ;
    END
  END p
  PIN a
    PORT
      LAYER M6 ;
        RECT 1 1 2 2 ;
    END
  END a
  PIN a[0]
    PORT
      LAYER M6 ;
        RECT 3 3 4 4 ;
    END
  END a[0]
END m2
"""
B = """MACRO m3
  SIZE 7 BY 8 ;
  PIN z
    PORT
      LAYER M7 ;
        RECT 1 1 2 2 ;
    END
  END z
END m3
MACRO m1
  SIZE 1 BY 1 ;
  PIN p
    PORT
      LAYER M1 ;
        RECT 0 0 1 1 ;
    END
  END p
END m1
"""
PINS = {"m1": ["p", "q", "r", "late", "nope", "q[0]"], "m2": ["p", "a", "a[0]", "b"], "m3": ["z"], "nomacro": ["p"]}


def lefs(tmp):
    (tmp / "A.lef").write_text(A)
    (tmp / "B.lef").write_text(B)
    return tmp / "A.lef", tmp / "B.lef"


def test_one_pass_equals_the_former_function_on_every_pin(tmp_path):
    fa, fb = lefs(tmp_path)
    for f in (fa, fb):
        got = DT._lef_pin_rects_multi(f, {m: set(ps) for m, ps in PINS.items()})
        for m, ps in PINS.items():
            for p in ps:
                assert got[(m, p)] == old_lef_pin_rect(f, m, p), (f.name, m, p)
        assert DT._lef_pin_rect(f, "m2", "a") == old_lef_pin_rect(f, "m2", "a")


def test_the_cases_are_really_the_hard_ones(tmp_path):
    fa, _ = lefs(tmp_path)
    got = DT._lef_pin_rects_multi(fa, {"m1": {"p", "q", "late", "nope"}, "m2": {"a", "b"}, "x": {"p"}})
    assert got[("m1", "p")] == (("M7", 1.0, 2.0, 3.0, 4.0), (100.0, 50.0))          # the first PORT rectangle
    assert got[("m1", "q")][0][0] == "M8"                                           # name[0]
    assert got[("m1", "late")] is None                                              # OBS first
    assert got[("m1", "nope")] is None and got[("m2", "b")] is None and got[("x", "p")] is None
    assert got[("m2", "a")][0] == ("M6", 1.0, 1.0, 2.0, 2.0)                        # `a` before `a[0]`


def test_a_file_is_opened_once_whatever_the_number_of_pins(tmp_path, monkeypatch):
    fa, _ = lefs(tmp_path)
    opened = []
    real = builtins.open

    def counting(p, *a, **k):
        if str(p).endswith(".lef"):
            opened.append(str(p))
        return real(p, *a, **k)
    monkeypatch.setattr(builtins, "open", counting)
    DT._lef_pin_rects_multi(fa, {m: set(ps) for m, ps in PINS.items()})
    assert len(opened) == 1


RV = "module top (" + ", ".join("o%d" % i for i in range(6)) + """);
  output o0, o1, o2, o3, o4, o5;
  m1 a (.p(o0), .q(o1), .r(o2));
  m2 b (.p(o3), .a(o4));
  m1 c (.p(o5));
endmodule
"""


def test_ports_at_block_pins_opens_each_abstract_once(tmp_path, monkeypatch):
    d = tmp_path / "k"
    (d / "grt").mkdir(parents=True)
    (d / "abstracts").mkdir()
    lefs(d / "abstracts")
    (d / "grt" / "route.v").write_text(RV)
    P = SimpleNamespace(parts={i: {"origin_um": [0.0, 0.0], "orient": "R0"} for i in "abc"})
    opened = []
    real = builtins.open

    def counting(p, *a, **k):
        if str(p).endswith(".lef"):
            opened.append(Path(p).name)
        return real(p, *a, **k)
    monkeypatch.setattr(builtins, "open", counting)
    names = ["o%d" % i for i in range(6)]
    lines, rest, rows = DT.ports_at_block_pins(P, d / "grt", names, ["A.lef", "B.lef"])
    assert opened == ["A.lef"]                                      # every wanted macro is in A.lef: B.lef is not even opened; and A is read once
    assert [r[0] for r in rows] == names and rest == []
    assert rows[0][3] == "M7" and rows[2][3] == "M9" and rows[3][3] == "M5" and rows[4][3] == "M6"


def test_ports_at_block_pins_gives_the_same_rows_as_the_former_function(tmp_path):
    d = tmp_path / "k"
    (d / "grt").mkdir(parents=True)
    (d / "abstracts").mkdir()
    fa, fb = lefs(d / "abstracts")
    (d / "grt" / "route.v").write_text(RV + "")
    P = SimpleNamespace(parts={i: {"origin_um": [0.0, 0.0], "orient": "R0"} for i in "abc"})
    names = ["o%d" % i for i in range(6)]
    lines, rest, rows = DT.ports_at_block_pins(P, d / "grt", names, ["A.lef", "B.lef"])
    mf = {"m1": fa, "m2": fa, "m3": fb}                              # the first file that holds the macro
    for (name, inst, pin, layer, x, y), (_, _i, pn, mod) in zip(rows, [("o0", "a", "p", "m1"), ("o1", "a", "q", "m1"), ("o2", "a", "r", "m1"),
                                                                       ("o3", "b", "p", "m2"), ("o4", "b", "a", "m2"), ("o5", "c", "p", "m1")]):
        old = old_lef_pin_rect(mf[mod], mod, pn)
        (l, x0, y0, x1, y1), (w, h) = old
        assert layer == l and abs(x - round((x0 + x1) / 2, 4)) < 1e-4 and abs(y - round((y0 + y1) / 2, 4)) < 1e-4, name


def old_lef_pin_rects(path, pin):
    """lef_pin_rects of main before this change (oracle)"""
    out, ins, layer = [], False, None
    with open(path, errors="replace") as f:
        for line in f:
            t = line.split()
            if not t:
                continue
            if t[0] == "PIN":
                ins = t[1] == pin
            elif ins and t[0] == "LAYER":
                layer = t[1]
            elif ins and t[0] == "RECT" and layer:
                v = [float(a) for a in (t[1:5] if t[1] != "MASK" else t[3:7])]
                out.append((layer, *v))
            elif t[0] == "OBS":
                if ins:
                    break
    return out


STUB = """MACRO s1
  SIZE 10 BY 10 ;
  PIN a
    PORT
      LAYER M7 ;
        RECT 1 1 2 2 ;
        RECT MASK 1 3 3 4 4 ;
      LAYER M8 ;
        RECT 5 5 6 6 ;
    END
  END a
  PIN b
    PORT
      LAYER M8 ;
        RECT 7 7 8 8 ;
    END
  END b
  OBS
    LAYER M7 ;
      RECT 0 0 9 9 ;
  END
END s1
MACRO s2
  PIN a
    PORT
      LAYER M7 ;
        RECT 20 20 21 21 ;
    END
  END a
  PIN c
    PORT
      RECT 30 30 31 31 ;
    END
  END c
  PIN b
    PORT
      LAYER M5 ;
        RECT 40 40 41 41 ;
    END
  END b
  OBS
    LAYER M7 ;
      RECT 0 0 9 9 ;
  END
END s2
"""


def test_lef_pin_rects_equals_the_former_reader_for_every_pin(tmp_path):
    f = tmp_path / "s.lef"
    f.write_text(STUB)
    for pin in ("a", "b", "c", "zz", "a[0]"):
        assert DT.lef_pin_rects(f, pin) == old_lef_pin_rects(f, pin), pin
    assert DT.lef_pin_rects(f, "a")[:2] == [("M7", 1.0, 1.0, 2.0, 2.0), ("M7", 3.0, 3.0, 4.0, 4.0)]
    assert DT.lef_pin_rects(f, "c") == []                                    # a RECT before any LAYER of its own is not a rectangle


def test_the_tap_loop_reads_a_lef_once_not_once_per_tap(tmp_path, monkeypatch):
    f = tmp_path / "t.lef"
    f.write_text(STUB)
    opened = []
    real = builtins.open

    def counting(p, *a, **k):
        if str(p).endswith(".lef"):
            opened.append(str(p))
        return real(p, *a, **k)
    monkeypatch.setattr(builtins, "open", counting)
    for _ in range(50):
        for pin in ("a", "b", "c"):
            DT.lef_pin_rects(f, pin)
    assert len(opened) == 1
    f.write_text(STUB + "\n")                                               # a changed file is read again
    DT.lef_pin_rects(f, "a")
    assert len(opened) == 2
