import pytest

db = pytest.importorskip("klayout.db")

import macro_corridor as corridor
import merged_gds_drc as merged


@pytest.fixture
def inputs(tmp_path):
    base = tmp_path / "core.lef"
    base.write_text("""MACRO core
  SIZE 1 BY 1 ;
  PIN A
    PORT
      LAYER M4 ;
        RECT  0.5 0.5 0.52 0.52 ;
    END
  END A
  OBS
    LAYER M4 ;
     RECT  0 0 1 1 ;
  END
END core
END LIBRARY
""")
    layout = db.Layout()
    layout.dbu = .00025
    top = layout.create_cell("core")
    child = layout.create_cell("child")
    child.shapes(layout.layer(40, 0)).insert(db.Box(1860, 1800, 1900, 2200))
    top.insert(db.CellInstArray(child.cell_index(), db.Trans()))
    gds = tmp_path / "core.gds"
    layout.write(str(gds))
    odb = tmp_path / "core.odb"
    odb.write_bytes(b"test ODB")
    receipt = dict(master="core", empty_cells=[], view_lef_sha256=corridor.digest(base),
                   gds_sha256=corridor.digest(gds), db_sha256=corridor.digest(odb))
    return [base, odb, gds, receipt, ["M4"], [[500, 0, 800, 1000]]]


def test_outside_edge_and_merged_binding(inputs, tmp_path):
    lef = tmp_path / "opened.lef"
    output, report = corridor.form(*inputs)
    lef.write_bytes(output)
    assert merged.needs_gate(lef)
    assert report["layers"]["M4"]["clip_first_missing_um2"] > 0
    obs = output.decode().split("  OBS\n")[1]
    rects = [corridor.parse_rect(line) for line in obs.splitlines() if line.strip().startswith("RECT")]
    actual = corridor.region(rects, 1)
    assert (db.Region(db.Box(500, 450, 523, 490)) - actual).is_empty()
    assert (actual & db.Region(db.Box(500, 500, 520, 520))).is_empty()
    assert (actual & db.Region(db.Box(524, 450, 800, 490))).is_empty()
    verdict = dict(core_sha256={"core": inputs[3]["gds_sha256"]},
                   corridor_lef_sha256={"core": corridor.digest(lef)}, empty_allowed=["ot_rom_test"])
    assert merged.corridor_binding(verdict, [lef])
    for change in ({"corridor_lef_sha256": {}}, {"core_sha256": {}}, {"empty_allowed": ["ot_sram_x"]},
                   {"allow_empty": "ot_rom_x|ot_sram_x"}, {"allow_empty": ".*"}):
        assert not merged.corridor_binding(dict(verdict, **change), [lef])
    lef.write_bytes(output + b"\n")
    assert not merged.corridor_binding(verdict, [lef])


@pytest.mark.parametrize("key", ["empty_cells", "db_sha256", "view_lef_sha256", "gds_sha256"])
def test_missing_receipt(inputs, key):
    del inputs[3][key]
    with pytest.raises(ValueError, match=key):
        corridor.form(*inputs)


@pytest.mark.parametrize("index", [0, 1, 2])
def test_stale_input(inputs, index):
    with inputs[index].open("ab") as stream:
        stream.write(b"stale")
    with pytest.raises(ValueError, match="sha256"):
        corridor.form(*inputs)


def test_hidden_empty_child(inputs):
    gds = inputs[2]
    layout = db.Layout()
    layout.read(str(gds))
    top = layout.top_cell()
    child = layout.create_cell("absent")
    top.insert(db.CellInstArray(child.cell_index(), db.Trans()))
    layout.write(str(gds))
    inputs[3]["gds_sha256"] = corridor.digest(gds)
    with pytest.raises(ValueError, match="empty cells"):
        corridor.form(*inputs)
