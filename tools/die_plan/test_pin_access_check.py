"""PIN-ACCESS 12-06: pin_access_check.py on synthetic geometry and on the measured qfd_tile_nl_a0c rawfault clk pin (DRT-1231)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pin_access_check as P  # noqa: E402


def dump(tmp_path, rows):
    base = [
        "D\t1000\t0\t0\t100000\t100000",
        "L\tM4\t4\tH\t48\t3\t24\t24\t0", "L\tM5\t5\tV\t48\t0\t24\t24\t0", "L\tM6\t6\tH\t64\t0\t32\t32\t0",
        "L\tM7\t7\tV\t64\t0\t32\t32\t1",
        "T\tM4\tV\t12\t48\t30000", "T\tM4\tH\t12\t48\t30000", "T\tM5\tV\t12\t48\t30000", "T\tM5\tH\t12\t48\t30000",
        "T\tM6\tV\t16\t64\t30000", "T\tM6\tH\t16\t64\t30000", "T\tM7\tV\t16\t64\t30000", "T\tM7\tH\t16\t64\t30000",
        "X\tV5\tVIA56\tM5\t-12\t-27\t12\t27\tM6\t-23\t-16\t23\t16\tV5\t-12\t-16\t12\t16",
        "X\tV6\tVIA67\tM6\t-27\t-16\t27\t16\tM7\t-16\t-27\t16\t27\tV6\t-16\t-16\t16\t16",
    ]
    p = tmp_path / "pins.tsv"
    p.write_text("\n".join(base + rows) + "\n")
    return P.Dump.read(str(p))


# the measured pin: M5 x 79236-79284, y 1064904-1065384; M6 VSS y 1064544-1064832, VDD y 1064928-1065216 (wide stripes)
REAL = "P\tI\tcore/clk\tnetA\tCLOCK\tM5\t79236\t1064904\t79284\t1065384\t21600\t994944\t136944\t1135344"
OBS = "S\tOBS\tM5\t21600\t994944\t136944\t1135344\tcore"   # the macro blocks its own M5 around the pin: no planar exit
PG = ["S\tPG\tM6\t6324\t1064544\t451404\t1064832\tVSS", "S\tPG\tM6\t6516\t1064928\t451596\t1065216\tVDD"]
D = "D\t1000\t0\t0\t457920\t1157760"


def test_rawfault_clk_pin_is_under_pg(tmp_path):
    d = dump(tmp_path, [D, REAL, OBS] + PG)
    rows, cnt = P.run_check(d)
    assert cnt["UNDER_PG"] == 1 and rows[0]["name"] == "core/clk"
    assert rows[0]["sites"] == 0


def test_same_pin_without_stripes_is_ok(tmp_path):
    d = dump(tmp_path, [D, REAL])
    rows, cnt = P.run_check(d)
    assert cnt["OK"] == 1 and not [r for r in rows if r["cls"] != "OK"]


def test_only_site_protruding_pin_end_is_pin_end(tmp_path):
    # VDD only: the single track above it (y = 1065360) puts the 27 nm half-length enclosure 3 nm above the pin top
    d = dump(tmp_path, [D, REAL, PG[1]])
    ev = P.evaluate(d, d.pins[0])
    assert (79260, 1065360) not in ev["sites"] and ev["reasons"]["pin_end"] >= 1


def test_top_layer_pin_is_top_layer(tmp_path):
    pin = "P\tI\tcore/p\tn\tSIGNAL\tM7\t10000\t10000\t10032\t10600\t0\t0\t90000\t90000"
    d = dump(tmp_path, [D, pin, "S\tOBS\tM7\t9000\t9500\t11000\t12000\tother"])
    rows, cnt = P.run_check(d)
    assert cnt["TOP_LAYER"] + cnt["PLANAR_ONLY"] == 1


def test_names_file_and_exit_code(tmp_path):
    d = dump(tmp_path, [D, REAL, OBS] + PG)
    (tmp_path / "d.tsv").write_text(Path(str(tmp_path / "pins.tsv")).read_text())
    names = tmp_path / "names.txt"
    rc = P.main(["check", str(tmp_path / "pins.tsv"), "--names", str(names)])
    assert rc == 3 and names.read_text() == "core/clk\n"


def test_port_clock_tag(tmp_path):
    pin = "P\tB\tclk_t3\tclk_t3\tCLOCK\tM5\t10000\t0\t10048\t480\t0\t0\t100000\t100000"
    d = dump(tmp_path, [D, pin])
    rows, cnt = P.run_check(d)
    assert cnt["PORT_CLOCK"] == 1 and any(r["tag"] == "PORT_CLOCK" for r in rows)


def test_notch_names_hook_and_reopen_hook_exist():
    here = Path(__file__).resolve().parent
    t = (here / "pg_pin_notch.tcl").read_text()
    assert "OT_PG_PIN_NOTCH_PINS" in t and "haswant" in t
    r = (here / "port_clock_reopen.tcl").read_text()
    assert "OT_ECO_REOPEN_PORT_CLOCKS" in r and "dbWire_destroy" in r
