"""Run the two-instance integration case with OT_AP_TEST_OPENROAD=/path/to/openroad."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
from types import SimpleNamespace

import pytest

import macro_ap_catalog as ap


def test_empty_cohort_and_absent_index():
    block = SimpleNamespace(getInsts=lambda: [])
    with pytest.raises(ValueError, match="no macro"):
        ap._inspect_private_copy(block)
    master = SimpleNamespace(isBlock=lambda: True, getId=lambda: 1,
                             getLib=lambda: SimpleNamespace(getId=lambda: 1))
    for idx in (-1, 4294967295):
        inst = SimpleNamespace(getMaster=lambda: master, getName=lambda: "u",
                               getPinAccessIdx=lambda: idx)
        block.getInsts = lambda: [inst]
        with pytest.raises(ValueError, match="missing AP index"):
            ap._inspect_private_copy(block)


def test_overlapping_pin_ids_on_different_masters(monkeypatch):
    masters = {}
    rows = {}
    a, b = (1, 1), (2, 1)
    for mid in (a, b):
        def clear(index, mid=mid):
            for key in list(rows):
                if rows[key][0] == mid and key % 2 == index:
                    del rows[key]

        pin = SimpleNamespace(clearPinAccess=clear)
        term = SimpleNamespace(getMPins=lambda pin=pin: [pin])
        masters[mid] = SimpleNamespace(getMTerms=lambda term=term: [term])
    monkeypatch.setattr(ap, "_snapshot", lambda *_: dict(rows))
    rows.update({1: (a, 4, "M5", 5, 6), 2: (a, 4, "M5", 7, 8),
                 3: (b, 4, "M5", 1, 2), 4: (b, 4, "M5", 3, 4)})
    catalog, unused = ap._consume(None, masters, {a: {0, 1}, b: {1}})
    assert unused == 1
    assert dict(catalog) == {(a, 1, 4): [[1, "M5", 5, 6]], (a, 0, 4): [[2, "M5", 7, 8]],
                             (b, 1, 4): [[3, "M5", 1, 2]]}


def test_changed_snapshot_rejected(monkeypatch):
    snapshots = iter([{}, {1: ((1, 2), 3, "M5", 5, 6)}])
    monkeypatch.setattr(ap, "_snapshot", lambda *_: next(snapshots))
    with pytest.raises(ValueError, match="added or changed"):
        ap._consume(None, {1: SimpleNamespace(getMTerms=lambda: [])}, {1: {0}})


@pytest.mark.skipif(not os.getenv("OT_AP_TEST_OPENROAD"), reason="requires OpenROAD with Python")
def test_same_master_two_access_indices(tmp_path):
    tech = Path(__file__).resolve().parents[2] / "physical/common_flow/stack13/stack13.lef"
    shutil.copyfile(tech, tmp_path / "stack13.lef")
    shutil.copyfile(ap.__file__, tmp_path / "probe.py")
    (tmp_path / "macro.lef").write_text("""VERSION 5.8 ;
UNITS
 DATABASE MICRONS 1000 ;
END UNITS
MACRO BK
 CLASS BLOCK ;
 SIZE 10 BY 10 ;
 SYMMETRY X Y R90 ;
 PIN A
  DIRECTION INPUT ;
  USE SIGNAL ;
  PORT
   LAYER M5 ;
    RECT 2.16 0 2.28 0.48 ;
  END
  PORT
   LAYER M5 ;
    RECT 5.16 9.52 5.28 10 ;
  END
 END A
END BK
END LIBRARY
""")
    tracks = "".join(f"TRACKS {axis} {9 if i < 4 else pitch // 2} DO 600 STEP {pitch} LAYER M{i} ;\n"
                     for i, pitch in enumerate([36, 36, 36, 48, 48, 64, 64, 80, 80], 1)
                     for axis in "XY")
    (tmp_path / "test.def").write_text("""VERSION 5.8 ;
DESIGN test_ap ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 48000 48000 ) ;
""" + tracks + """COMPONENTS 2 ;
- instA BK + FIXED ( 2304 2304 ) N ;
- instB BK + FIXED ( 15444 2304 ) FS ;
END COMPONENTS
NETS 2 ;
- data_A ( instA A ) ;
- data_B ( instB A ) ;
END NETS
END DESIGN
""")
    (tmp_path / "fixture.tcl").write_text("""read_lef stack13.lef
read_lef macro.lef
read_def test.def
set_routing_layers -signal M2-M9
pin_access
write_db both.odb
set i [[ord::get_db_block] findInst instB]
set ps [[[$i findITerm A] getMTerm] getMPins]
[lindex $ps 0] clearPinAccess [$i getPinAccessIdx]
write_db partial.odb
[lindex $ps 1] clearPinAccess [$i getPinAccessIdx]
write_db missing.odb
""")
    command = [os.environ["OT_AP_TEST_OPENROAD"], "-threads", "1", "-no_init", "-exit"]
    subprocess.run(command + ["fixture.tcl"], check=True, cwd=tmp_path)
    for label, missing, empty in [("both", 0, 0), ("partial", 0, 1), ("missing", 1, 2)]:
        src = tmp_path / (label + ".odb")
        dst = tmp_path / (label + ".json")
        sha = hashlib.sha256(src.read_bytes()).hexdigest()
        env = dict(os.environ, OT_AP_ODB=src.name, OT_AP_JSON=dst.name)
        probe = command + ["-python", "probe.py"]
        run = subprocess.run(probe, env=env, cwd=tmp_path)
        assert (run.returncode != 0) == bool(empty)
        result = json.loads(dst.read_text())
        assert result["odb_sha256"] == sha == hashlib.sha256(src.read_bytes()).hexdigest()
        assert result["empty_ports"] == empty
        assert result["missing_terminals"] == missing
        a, b = (result["instances"][k] for k in ("instA", "instB"))
        assert a["index"] != b["index"] and a["master"] == b["master"]
        assert not a["missing_terminals"] and not a["empty_ports"]
        assert b["missing_terminals"] == (["A"] if missing else [])
        assert b["empty_ports"] == empty
        if label == "both":
            original = a
            ids = lambda r: {pt[0] for pts in r["terminals"]["A"]["ports"].values() for pt in pts}
            assert ids(a).isdisjoint(ids(b))
        assert a == original
    dst.write_text("existing")
    assert subprocess.run(probe, env=env, cwd=tmp_path).returncode
    assert dst.read_text() == "existing"
