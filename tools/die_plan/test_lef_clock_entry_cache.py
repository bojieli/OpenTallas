"""CLK-TOOL-LEF-CACHE: lef_clock_entry geometry / access functions are cached per content sha; results equal the uncached
functions; die_trial.clock_taps asks die_clock_pins once per type and says where it is."""
import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lef_clock_entry as L  # noqa: E402

LEF = """VERSION 5.8 ;
MACRO m
  CLASS BLOCK ;
  ORIGIN 0 0 ;
  SIZE 100 BY 100 ;
  PIN p
    PORT
      LAYER M5 ;
        RECT 10 10 20 20 ;
    END
  END p
  OBS
    LAYER M6 ;
      RECT 0 0 100 100 ;
    LAYER M7 ;
      RECT 0 0 100 100 ;
  END
END m
END LIBRARY
"""
ACCESS = {"pin": "p", "footprints_um": {"M5": [[12, 12, 18, 18]], "M6": [[12, 12, 18, 40]], "M7": [[12, 30, 18, 40]]}}
SITE = (0.0, 0.0, "R0")
MARGINS = {6: 1.0, 7: 1.0}
BOX = (12, 30, 18, 40)


@pytest.fixture(autouse=True)
def clean(monkeypatch):
    monkeypatch.delenv("OT_LEF_CLOCK_ENTRY_NOCACHE", raising=False)
    for st in L._MEMO.values():
        st.clear()
    L._SHA_BY_ID.clear()


def test_geometry_equals_uncached_and_is_a_copy():
    want = L.geometry.uncached(LEF, "m", "p", 7, SITE)
    got = L.geometry(LEF, "m", "p", 7, SITE)
    assert got == want and len(want[0]) == 2 and len(want[1]) == 1
    got[0].clear()                                              # a caller mutating its list must not poison the cache
    assert L.geometry(LEF, "m", "p", 7, SITE) == want


def test_geometry_second_call_is_served_from_the_store():
    L.geometry(LEF, "m", "p", 7, SITE)
    (k,) = L._MEMO["geometry"]
    L._MEMO["geometry"][k] = (["marker"], [], (1.0, 1.0))        # only a cache read can return this
    assert L.geometry(LEF, "m", "p", 7, SITE) == (["marker"], [], (1.0, 1.0))
    assert L.geometry(LEF, "m", "p", 7, (1.0, 0.0, "R0"))[0] != ["marker"]     # other site: computed


def test_cache_key_separates_text_pin_site_top():
    a = L.geometry(LEF, "m", "p", 7, SITE)
    moved = L.geometry(LEF, "m", "p", 7, (5.0, 0.0, "R0"))
    mirrored = L.geometry(LEF, "m", "p", 7, (0.0, 0.0, "MY"))
    assert moved != a and mirrored != a
    other = LEF.replace("RECT 10 10 20 20", "RECT 10 10 30 20")
    assert L.geometry(other, "m", "p", 7, SITE) != a
    assert len(L._MEMO["geometry"]) == 4
    assert L.geometry(LEF, "m", "p", 7, SITE) == a              # the first entry is still its own


def test_equal_text_in_a_new_object_hits_same_entry():
    L.geometry(LEF, "m", "p", 7, SITE)
    L.geometry("".join(list(LEF)), "m", "p", 7, SITE)
    assert len(L._MEMO["geometry"]) == 1
    assert L.text_sha(LEF) == L.text_sha("".join(list(LEF)))


def test_validate_access_and_failure_not_cached():
    with pytest.raises(ValueError):
        L.validate_access(LEF, "m", ACCESS, 7, SITE, BOX)
    assert not L._MEMO["validate_access"]
    opened, cuts = L.derive_access_lef(LEF, "m", ACCESS, 7, SITE, MARGINS)
    assert cuts == 2
    assert L.validate_access(opened, "m", ACCESS, 7, SITE, BOX) is True
    assert L.validate_access(opened, "m", ACCESS, 7, SITE, BOX) is True
    assert len(L._MEMO["validate_access"]) == 1
    with pytest.raises(ValueError):                              # another entry box: its own (failing) verdict
        L.validate_access(opened, "m", ACCESS, 7, SITE, (12, 30, 18, 41))


def test_derive_access_lef_equals_uncached_and_keeps_object():
    want = L.derive_access_lef.uncached(LEF, "m", ACCESS, 7, SITE, MARGINS)
    got = L.derive_access_lef(LEF, "m", ACCESS, 7, SITE, MARGINS)
    again = L.derive_access_lef(LEF, "m", ACCESS, 7, SITE, MARGINS)
    assert got == want and again[0] is got[0]
    wide = L.derive_access_lef(LEF, "m", ACCESS, 7, SITE, {6: 3.0, 7: 3.0})
    assert wide != got                                           # margins are part of the key


def test_derive_key_includes_access():
    access2 = copy.deepcopy(ACCESS)
    access2["footprints_um"]["M6"] = [[12, 12, 18, 42]]
    a = L.derive_access_lef(LEF, "m", ACCESS, 7, SITE, MARGINS)
    b = L.derive_access_lef(LEF, "m", access2, 7, SITE, MARGINS)
    assert b == L.derive_access_lef.uncached(LEF, "m", access2, 7, SITE, MARGINS) and a != b


RESITE = """MACRO m
CLASS BLOCK ;
ORIGIN 0 0 ;
SIZE 100 BY 100 ;
PIN p
PORT
LAYER M5 ;
RECT 10 10 20 20 ;
END
END p
OBS
LAYER M6 ;
RECT 0 0 100 100 ;
LAYER M7 ;
RECT 0 0 100 100 ;
END
END m
"""


def test_resite_geometry_cached_and_keyed_by_site():
    want = L.resite_geometry.uncached(RESITE, "m", "p", 7, SITE)
    assert L.resite_geometry(RESITE, "m", "p", 7, SITE) == want
    moved = L.resite_geometry(RESITE, "m", "p", 7, (3.0, 4.0, "R0"))
    assert moved == L.resite_geometry.uncached(RESITE, "m", "p", 7, (3.0, 4.0, "R0")) and moved != want
    assert L.resite_geometry(RESITE, "m", "p", 7, SITE) == want and len(L._MEMO["resite_geometry"]) == 2


def test_access_windows_copy_and_key():
    want = L.access_windows.uncached(LEF, "m", ACCESS, 7, SITE, MARGINS)
    got = L.access_windows(LEF, "m", ACCESS, 7, SITE, MARGINS)
    assert got == want
    got[6].append("junk")
    assert L.access_windows(LEF, "m", ACCESS, 7, SITE, MARGINS) == want
    access2 = copy.deepcopy(ACCESS)
    access2["footprints_um"]["M6"] = [[12, 12, 18, 41]]
    assert L.access_windows(LEF, "m", access2, 7, SITE, MARGINS) != want


def test_nocache_env(monkeypatch):
    monkeypatch.setenv("OT_LEF_CLOCK_ENTRY_NOCACHE", "1")
    assert L.geometry(LEF, "m", "p", 7, SITE) == L.geometry.uncached(LEF, "m", "p", 7, SITE)
    assert not L._MEMO["geometry"]


def test_bounded():
    for i in range(10):
        L.derive_access_lef(LEF.replace("SIZE 100", f"SIZE 1{i:02d}"), "m", ACCESS, 7, SITE, MARGINS)
    assert len(L._MEMO["derive_access_lef"]) == 6


# ---- gen_phys readers --------------------------------------------------------------------------------------------

def test_gen_phys_lef_read_cache(tmp_path, monkeypatch):
    import gen_phys
    monkeypatch.setattr(gen_phys, "_LEF_TEXT", {})
    f = tmp_path / "a.lef"
    f.write_text(LEF)
    t1 = gen_phys._lef_read(f)
    assert gen_phys._lef_read(f) is t1
    f.write_text(LEF + "# changed\n")                            # size / mtime change: re-read, never stale
    assert gen_phys._lef_read(f) == LEF + "# changed\n"
    f.write_bytes(LEF.encode() + b"\xff")
    assert "\ufffd" in gen_phys._lef_read(f, "replace")
    with pytest.raises(UnicodeDecodeError):
        gen_phys._lef_read(f)
    monkeypatch.setenv("OT_LEF_CLOCK_ENTRY_NOCACHE", "1")
    assert gen_phys._lef_read(f, "replace") is not gen_phys._lef_read(f, "replace")


def test_lef_metal_top_cached():
    import gen_phys
    assert gen_phys._lef_metal_top_cached(LEF) == 7 == gen_phys._lef_metal_top(LEF)
    assert gen_phys._lef_metal_top_cached(LEF.replace("M7", "M9")) == 9


# ---- die_trial.clock_taps ----------------------------------------------------------------------------------------

class _P:
    def __init__(self):
        self.parts = {"p3": {"type": "B"}, "p1": {"type": "A"}, "p2": {"type": "A"}, "p4": {"type": "B"}, "p5": {"type": "A"}}

    def to_die(self, n, xy):
        k = int(n[1:])
        return (xy[0] + 100.0 * k + 0.0004, xy[1] - 7.0 * k + 0.0004)


def _old_clock_taps(P, gen_phys):
    out = []
    for n, p in sorted(P.parts.items()):
        for port, x, y in gen_phys.die_clock_pins(P, p["type"]):
            X, Y = P.to_die(n, (x, y))
            out.append((n, port, round(X, 3), round(Y, 3)))
    return out


def test_clock_taps_once_per_type_same_result(monkeypatch, capsys):
    import die_trial
    P = _P()
    calls = []

    def fake(P_, tn):
        calls.append(tn)
        return [(f"clk_{tn}{i}", 1.5 * i, 2.25 * i) for i in range(3)]
    monkeypatch.setattr(die_trial.gen_phys, "die_clock_pins", fake)
    want = _old_clock_taps(P, die_trial.gen_phys)
    assert len(calls) == 5
    calls.clear()
    monkeypatch.setenv("OT_CLOCK_TAPS_LOG_EVERY", "2")
    got = die_trial.clock_taps(P)
    assert got == want and sorted(calls) == ["A", "B"]
    err = capsys.readouterr().err
    assert err.count("clock_taps:") == 2 and "4/5 partitions, 2 types" in err


def test_clock_taps_error_surfaces(monkeypatch):
    import die_trial

    def boom(P_, tn):
        raise ValueError("no entry for " + tn)
    monkeypatch.setattr(die_trial.gen_phys, "die_clock_pins", boom)
    with pytest.raises(ValueError, match="no entry for A"):
        die_trial.clock_taps(_P())


def test_clock_taps_log_off(monkeypatch, capsys):
    import die_trial
    monkeypatch.setattr(die_trial.gen_phys, "die_clock_pins", lambda P_, tn: [("c", 0.0, 0.0)])
    monkeypatch.setenv("OT_CLOCK_TAPS_LOG_EVERY", "0")
    die_trial.clock_taps(_P())
    assert capsys.readouterr().err == ""
