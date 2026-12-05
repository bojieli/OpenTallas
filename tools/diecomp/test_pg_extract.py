"""pg_cc.cpp on a hand-made record set, and the whole-die run kit text."""
import shutil
import struct
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pg_die_run  # noqa: E402

REC = struct.Struct("<iiiiiBBBB")


@pytest.mark.skipif(not shutil.which("g++"), reason="needs g++")
def test_connectivity_feed_and_trace(tmp_path):
    exe = tmp_path / "pg_cc"
    subprocess.run(["g++", "-O1", "-std=c++17", "-o", str(exe), str(HERE / "pg_cc.cpp")], check=True)
    rows = [((0, 0, 20000, 500), 0, 8, 0), ((900, 0, 1100, 500), 1, 8, 1), ((900, 0, 1100, 500), 1, 9, 1),
            ((800, 0, 1200, 30000), 2, 9, 0), ((5000, 100, 5200, 300), 3, 8, 1), ((5000, 100, 5200, 300), 3, 7, 1),
            ((5000, 0, 5200, 5000), 4, 7, 2), ((1000, 20000, 1000, 20000), 5, 9, 3),
            ((50000, 0, 51000, 500), 6, 8, 0), ((50100, 0, 50300, 500), 7, 7, 2)]   # unfed strap + wrong-layer pin
    (tmp_path / "geom.bin").write_bytes(b"".join(REC.pack(*b, n, ly, k, 0, 0) for b, n, ly, k in rows))
    (tmp_path / "nets.txt").write_text("VDDPHY\n")
    (tmp_path / "pins.tsv").write_text("4\tu\tm\tVDDPHY\tVDDPHY\tM7\n7\tv\tm\tVDDPHY\tVDDPHY\tM7\n")
    out = subprocess.run([str(exe), str(tmp_path), "--trace", "u", "VDDPHY"], capture_output=True, text=True, check=True).stdout
    assert "NET VDDPHY die_components 2 fed 1 largest_shapes 6 shapes_fed 6 shapes_unfed 1 bump_sites 1 on_metal 1" in out
    assert "PINS VDDPHY m/VDDPHY M7 rects 2 contacted 1 fed 1" in out
    assert "with_no_fed_rect 1 v/VDDPHY" in out and "6 nodes (pin first)" in out and "5  bump M9" in out


def test_run_kit_places_every_partition_and_refuses_a_missing_abstract():
    plan = dict(die=dict(outline_um=[100, 200]), partition_types=dict(t=dict(module="m")),
                partitions=[dict(name="u0", type="t", origin_um=[1, 2], orient="MX")])
    top, run = pg_die_run.build(plan, dict(m="/l/m.lef"), "/l/tracks.tcl", "/w")
    assert "  m u0 ();" in top and "ot_place u0 1 2 MX" in run and "read_lef /l/m.lef" in run and "source /w/pdn.tcl" in run
    with pytest.raises(SystemExit):
        pg_die_run.build(plan, {}, "/l/tracks.tcl", "/w")
