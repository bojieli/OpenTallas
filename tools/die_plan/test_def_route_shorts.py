"""Geometry regressions for OpenROAD's DEF exporter, including negative controls."""
import pathlib
import subprocess

import pytest

HERE = pathlib.Path(__file__).parent

TECH = """LAYER M1
 TYPE ROUTING ;
 WIDTH 0.018 ;
END M1
LAYER V1
 TYPE CUT ;
END V1
LAYER M2
 TYPE ROUTING ;
 WIDTH 0.018 ;
END M2
VIA V12 Default
 LAYER M1 ;
 RECT -0.020 -0.009 0.020 0.009 ;
 LAYER V1 ;
 RECT -0.009 -0.009 0.009 0.009 ;
 LAYER M2 ;
 RECT -0.009 -0.014 0.009 0.014 ;
END V12
LAYER M3
 TYPE ROUTING ;
 WIDTH 0.018 ;
END M3
LAYER M4
 TYPE ROUTING ;
 WIDTH 0.024 ;
END M4
VIA V23 Default
 LAYER M2 ;
 RECT -0.014 -0.009 0.014 0.009 ;
 LAYER M3 ;
 RECT -0.009 -0.014 0.009 0.014 ;
END V23
VIA V34 Default
 LAYER M3 ;
 RECT -0.009 -0.017 0.009 0.017 ;
 LAYER M4 ;
 RECT -0.020 -0.012 0.020 0.012 ;
END V34
"""

@pytest.fixture(scope="module")
def scanner(tmp_path_factory):
    root = tmp_path_factory.mktemp("short-scan")
    binary = root / "scan"
    subprocess.run(["g++", "-std=c++17", "-O1", str(HERE / "def_route_shorts.cpp"), "-o", binary], check=True)
    tech = root / "tech.lef"
    tech.write_text(TECH)
    return lambda text: subprocess.run([binary, tech], input=text, text=True, capture_output=True)


def design(nets, other=""):
    return ("UNITS DISTANCE MICRONS 1000 ;\n" + other + f"NETS {len(nets)} ;\n"
            + "".join(f"- {n} ;\n" for n in nets) + "END NETS\nEND DESIGN\n")


def test_clock_crossing(scanner):
    base = "clk + FIXED M2 ( 137853 11385 ) ( 139221 * )"
    data = "data + ROUTED M2 ( 138681 11385 ) ( 138717 * )"
    result = scanner(design([base,data]))
    assert result.returncode == 0, result.stderr
    assert "M2\tclk\tdata\tarea\t138672\t11376\t138726\t11394" in result.stdout
    assert "pair_layers=0" in scanner(design([base,data.replace("11385", "11421")])).stdout


def test_via_cut_array_pg_pin_and_extension(scanner):
    other = """VIAS 1 ;
- grid + VIARULE G + CUTSIZE 6 4 + LAYERS M1 V1 M2 + CUTSPACING 14 16 + ENCLOSURE 2 3 5 4 + ROWCOL 2 3 ;
END VIAS
PINS 1 ;
- p + NET b + PORT + LAYER M2 ( -1 -1 ) ( 1 1 ) + FIXED ( 120 110 ) N ;
END PINS
SPECIALNETS 1 ;
- VDD + ROUTED M1 0 + SHAPE STRIPE ( 100 100 ) grid ;
END SPECIALNETS
"""
    nets = ["b + ROUTED M1 ( 120 110 ) V12",
            "patch + ROUTED M1 ( 150 100 ) RECT ( -28 -1 -26 1 )"]
    result = scanner(design(nets,other))
    assert result.returncode == 0, result.stderr
    assert "V1\tb\tVDD\tarea" in result.stdout
    assert "M1\tVDD\tpatch\tarea" in result.stdout
    assert "M2\tb\tVDD\tarea" in result.stdout
    # Single-cut probe in the generated array's cut gap. Its M1/M2
    # enclosures touch VDD while its V1 rectangle cannot.
    other = other.replace("VIAS 1 ;", "VIAS 2 ;").replace(
        "END VIAS", "- needle + RECT V1 ( -1 -1 ) ( 1 1 ) + RECT M1 ( -1 -1 ) ( 1 1 ) "
        "+ RECT M2 ( -1 -1 ) ( 1 1 ) ;\nEND VIAS")
    gap = scanner(design(["gap + ROUTED M1 ( 110 100 ) needle"], other))
    assert gap.returncode == 0, gap.stderr
    assert "V1\tVDD\tgap" not in gap.stdout
    assert "M1\tVDD\tgap\tarea" in gap.stdout


def test_reflected_quarter_turns(scanner):
    # Coordinates independently read back from OpenDB's transformed pin boxes.
    pins = """PINS 2 ;
- p + NET a + PORT + LAYER M2 ( 11 31 ) ( 15 40 ) + FIXED ( 100 100 ) FW ;
- q + NET b + PORT + LAYER M2 ( 11 31 ) ( 15 40 ) + FIXED ( 100 100 ) FE ;
END PINS
"""
    result = scanner(design(["probe + ROUTED M2 ( 0 0 ) RECT ( 130 110 145 120 )"], pins))
    assert result.returncode == 0, result.stderr
    assert "M2\ta\tprobe\tarea\t131\t111\t140\t115" in result.stdout
    assert "pair_layers=1" in result.stdout


def test_ndr_taper_and_pg_extension(scanner):
    other = """NONDEFAULTRULES 1 ;
- thick + LAYER M1 WIDTH 40 ;
END NONDEFAULTRULES
SPECIALNETS 1 ;
- VDD + ROUTED M1 20 + SHAPE STRIPE ( 0 0 ) ( 100 * ) ;
END SPECIALNETS
"""
    n = "a + NONDEFAULTRULE thick + ROUTED M1 ( 10 24 ) ( 90 * )"
    assert "pair_layers=1" in scanner(design([n],other)).stdout
    assert "pair_layers=0" in scanner(design([n.replace("M1 (", "M1 TAPER (")],other)).stdout
    # Explicit extension 0 and a special wire's flush end leave a gap.
    assert "pair_layers=0" in scanner(design(["a + ROUTED M1 ( 101 0 0 ) ( 200 * 0 )"],other)).stdout


def test_rejects_partial_input(scanner):
    result = scanner(design(["a + ROUTED MX ( 1 2 ) ( 3 * )"]))
    assert result.returncode != 0
    assert "#SUMMARY" not in result.stdout
    assert scanner(design(["a + ROUTED M1 ( 1 2 ) ( 3 * )"]).replace("END DESIGN","")).returncode != 0



def test_inline_via_chain(scanner):
    # dbWirePathItr on the production asap7lock image decoded the chain as
    # M2 (91,91)-(209,109), M4 (188,88)-(212,312),
    # M3 (191,291)-(409,309), and M2 (391,291)-(409,450).
    chain = ("chain + ROUTED M1 ( 100 100 ) V12 ( 200 * ) V23 V34 ( * 300 ) "
             "V34 ( 400 * ) V23 ( * 450 0 )")
    probes = ["a + ROUTED M2 ( 0 0 ) RECT ( 130 90 150 110 )",
              "b + ROUTED M4 ( 0 0 ) RECT ( 180 170 220 200 )",
              "c + ROUTED M3 ( 0 0 ) RECT ( 320 290 340 310 )",
              "d + ROUTED M2 ( 0 0 ) RECT ( 390 440 410 455 )",
              "clear + ROUTED M1 ( 0 0 ) RECT ( 130 90 150 110 )"]
    result = scanner(design([chain, *probes]))
    assert result.returncode == 0, result.stderr
    assert "M2\tchain\ta\tarea\t130\t91\t150\t109" in result.stdout
    assert "M4\tchain\tb\tarea\t188\t170\t212\t200" in result.stdout
    assert "M3\tchain\tc\tarea\t320\t291\t340\t309" in result.stdout
    assert "M2\tchain\td\tarea\t391\t440\t409\t450" in result.stdout
    assert "pair_layers=4" in result.stdout


def test_via_resets_source_extension(scanner):
    # OpenDB restarts a wire after a via with the destination layer endcap.
    chain = "chain + ROUTED M1 ( 100 100 0 ) V12 ( 200 * 3 )"
    probe = "probe + ROUTED M2 ( 0 0 ) RECT ( 90 90 205 110 )"
    narrow = """VIAS 1 ;
- narrow + RECT M1 ( -1 -1 ) ( 1 1 ) + RECT M2 ( -1 -1 ) ( 1 1 ) + RECT V1 ( -1 -1 ) ( 1 1 ) ;
END VIAS
"""
    result = scanner(design([chain.replace("V12", "narrow"), probe], narrow))
    assert result.returncode == 0, result.stderr
    assert "M2\tchain\tprobe\tarea\t91\t91\t203\t109" in result.stdout
