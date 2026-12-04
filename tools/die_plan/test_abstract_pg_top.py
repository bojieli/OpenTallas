"""PG-VIEW-TOP: a hard core whose own upper supply straps are OBS on the tile strap phase becomes landable once those
straps are its supply pins.   python3 -m pytest -q tools/die_plan/test_abstract_pg_top.py"""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import abstract_pg_top as T  # noqa: E402
import gen_phys  # noqa: E402

# tile M6: VSS centre at 1.968 + k x 4.32 from the core origin, VDD 0.384 above; the child's straps sit 0.012 above them
VSS6 = [(0.5, y + 0.012 - 0.144, 19.5, y + 0.012 + 0.144) for y in (1.968, 6.288)]
VDD6 = [(0.7, y + 0.396 - 0.144, 19.7, y + 0.396 + 0.144) for y in (1.968, 6.288)]
M5 = {"VDD": [(3.0, 0.5, 3.12, 9.5)], "VSS": [(2.8, 0.5, 2.92, 9.5)]}
SIG = (5.0, 4.0, 5.5, 4.032)
STRIPES = "".join(f"add_pdn_stripe -grid {{top}} -layer {{{l}}} -width {{0.288}} -spacing {{0.096}} -pitch {{{p}}} "
                  f"-offset {{{o}}}\n" for l, p, o in (("M6", 4.32, 1.968), ("M7", 8.64, 4.128)))


def _r(r):
    return "RECT  " + " ".join(T.fmt(v) for v in r) + " ;"


def _view(obs6, m5_obs=((0.0, 0.0, 20.0, 10.0),)):
    pins = "".join(f"  PIN {n}\n    DIRECTION INOUT ;\n    USE {u} ;\n    PORT\n      LAYER M5 ;\n"
                   + "".join(f"        {_r(r)}\n" for r in M5[n]) + f"    END\n  END {n}\n"
                   for n, u in (("VDD", "POWER"), ("VSS", "GROUND")))
    obs = "    LAYER M5 ;\n" + "".join(f"     {_r(r)}\n" for r in m5_obs) + "    LAYER M6 ;\n" + "".join(
        f"     {_r(r)}\n" for r in obs6)
    return f"MACRO core\n  SIZE 20 BY 10 ;\n  PIN a\n    USE SIGNAL ;\n  END a\n{pins}  OBS\n{obs}  END\nEND core\n"


def _pg(vias=3, top="M6", drop=()):
    return {n: (top, [(r, vias) for r in rs if r not in drop]) for n, rs in (("VDD", VDD6), ("VSS", VSS6))}


def _reach(tmp_path, text, name):
    f = tmp_path / f"{name}.lef"
    f.write_text(text)
    macros = [("u_t", "core", str(f), None, 0.0, 0.012 * 0, "R0")]
    return gen_phys.core_pg_unreached(STRIPES, macros, (0.0, 0.0))


def test_top_straps_become_pins_and_the_parent_grid_reaches_them(tmp_path):
    base = _view(VDD6 + VSS6 + [SIG])
    dead, _ = _reach(tmp_path, base, "base")
    assert dead == [("u_t", "M6", "VDD/VSS")]                      # failing control: the as-cut view is unpowerable
    new, rep = T.splice(base, _pg())
    assert rep["top_layer"] == "M6" and rep["obs_rects_moved"] == 4
    f = tmp_path / "new.lef"
    f.write_text(new)
    assert gen_phys.macro_pg_pin_layers(f) == {"VDD": {"M6"}, "VSS": {"M6"}}
    assert gen_phys.core_pg_connect_layer(f) == ("M6", "M7")       # generic rule: highest supply pin layer -> strap above
    assert _reach(tmp_path, new, "new2") == ([], [])
    assert T.obs_by_layer(T.obs_span(new)[1])["M6"] == [SIG]       # signal OBS kept, strap OBS gone
    assert "PIN a" in new and "USE POWER" in new


@pytest.mark.parametrize("base,pg,msg", [
    (_view(VDD6 + VSS6), _pg(vias=0), "no via"),                              # strap not connected inside the core
    (_view([(0.0, 0.0, 20.0, 10.0)]), _pg(), "not exact OBS"),                # blanket OBS view
    (_view(VDD6 + VSS6[:1]), _pg(), "not exact OBS"),                         # view of another ODB
    (_view(VDD6 + VSS6, m5_obs=((0.0, 0.0, 1.0, 1.0),)), _pg(), "not covered"),  # lower rail would become routable
    (_view(VDD6 + VSS6), _pg(top="M5"), "already pins"),                      # nothing above the pin layer
    (_view(VDD6 + VSS6), {**_pg(), "VSS": ("M7", [((0, 0, 1, 1), 1)])}, "different layers"),
])
def test_refusals(base, pg, msg):
    with pytest.raises(ValueError, match=msg):
        T.splice(base, pg)


def test_dump_round_trip_and_cli(tmp_path):
    (tmp_path / "v.lef").write_text(_view(VDD6 + VSS6))
    (tmp_path / "pg.tsv").write_text("".join(f"{n}\tM6\t" + "\t".join(T.fmt(v) for v in r) + "\t5\n"
                                             for n, rs in (("VDD", VDD6), ("VSS", VSS6)) for r in rs))
    argv = ["splice", "--base", str(tmp_path / "v.lef"), "--pg", str(tmp_path / "pg.tsv"), "--out", str(tmp_path / "o.lef"),
            "--report", str(tmp_path / "rep.json")]
    assert T.main(argv) == 0 and "LAYER M6" in (tmp_path / "o.lef").read_text()
    argv[2] = str(tmp_path / "o.lef")                              # applying twice is refused, nothing overwritten
    argv[6] = str(tmp_path / "o2.lef")
    assert T.main(argv) == 2 and not (tmp_path / "o2.lef").exists()
