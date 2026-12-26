import json
import os
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import column_cut_sources as tool


def test_checked_inventory():
    entries = tool.verify_sources()
    assert sum(e["receipt"] == "external" for e in entries.values()) == 10
    assert len(entries) == 16 and tool.UNRESOLVED not in entries
    assert entries["ot_s81_cfg7_seq"]["lef"] == "1bf0c532046e9b65edcd1e492ff3ac4d4010035200b7dd61b0079f399b44450d"
    assert entries["dsfd_cfifo_crs4"]["lef"] != tool.CFIFO_EDGE


def test_he_rom_libraries_are_the_reproduced_ones():
    # Both files were rebuilt byte-identical from database 8096babd0bb2 on 2026-12-25.
    master = "ot_v41_rom_elem_q_qxpq_w10_gb_he"
    row = json.loads(tool.MANIFEST.read_text())[master]
    views = tool.HERE.parents[1] / "physical/die_plan/s81/cores/views/romq_he_1225"
    for corner in ("tt", "ff"):
        assert tool.digest((views / f"{master}_{corner}.lib").read_bytes()) == row[corner]


def test_overlay_inverse():
    base = b"MACRO x\n  OBS\n    LAYER M4 ;\n     RECT  1 2 3 4 ;\n  END\nEND x\n"
    cut = b"    LAYER V4 ;\n     RECT  0.010 0.110 0.034 0.134 ;\n"
    final = base.replace(b"  END\n", cut + b"  END\n")
    assert tool.restore_base(final) == base
    with pytest.raises(ValueError):
        tool.restore_base(final.replace(b"0.010", b"garbage"))


def test_mixed_donors(tmp_path):
    master = "x"
    lef = b"  MACRO x\n  OBS\n    LAYER M4 ;\n    LAYER V4 ;\n     RECT  0.010 0.110 0.034 0.134 ;\n  END\n"
    row = dict(base=tool.digest(tool.restore_base(lef)), odb="a"*64)
    for suffix, field, data in [(".lef", "lef", lef), ("_tt.lib", "tt", b"slow"),
                                ("_ff.lib", "ff", b"fast"), (".gds", "gds", b"layout")]:
        (tmp_path / (master + suffix)).write_bytes(data)
        row[field] = tool.digest(data)
    check = lambda: tool.check_master(tmp_path, master, row)
    side = tmp_path / "x.odb.sha"
    old = row["odb"] + " " + row["base"] + "\n"
    side.write_text(old)
    assert check() == row["odb"] + " " + row["lef"] + "\n"
    assert side.read_text() == old
    side.write_text("b"*64 + " " + row["base"])
    with pytest.raises(ValueError, match="conflicting"):
        check()
    side.unlink()
    for suffix in (".lef", "_tt.lib", "_ff.lib", ".gds"):
        f = tmp_path / (master + suffix)
        data = f.read_bytes()
        f.write_bytes(data + b"!")
        with pytest.raises(ValueError, match="SHA-256 mismatch"):
            check()
        f.write_bytes(data)


def test_real_candidates(tmp_path):
    if not os.environ.get("OT_COLUMN_CUT_MACROS"):
        pytest.skip("supply the original column views with the corrected CFG7 overlay")
    root = Path(os.environ["OT_COLUMN_CUT_MACROS"])
    out = tmp_path / "sidecars"
    result = tool.stage(root, out)
    assert result["status"] == "partial"
    assert len(list(out.glob("*.odb.sha"))) == 16
    assert not (out / (tool.UNRESOLVED + ".odb.sha")).exists()
    for master, row in result["verified"].items():
        fields = (out / (master + ".odb.sha")).read_text().split()
        assert fields == [row["odb"], tool.digest((root / (master + ".lef")).read_bytes())]
    with pytest.raises(FileExistsError):
        tool.stage(root, out)


def test_bfp_rejects_wrong_candidate(tmp_path):
    from column_cut_proof import verify_bfp

    (tmp_path / "6_final.odb").write_bytes(b"unrelated build")
    with pytest.raises(ValueError, match="6_final.odb"):
        verify_bfp(tmp_path, tmp_path / "candidate.lef", tool.restore_base)


def test_complete_inventory(tmp_path):
    if not os.environ.get("OT_COLUMN_CUT_FULL"):
        pytest.skip("provide the BFP pilot and exact child exports")
    pilot = Path(os.environ["OT_COLUMN_CUT_FULL"])
    evidence = Path(os.environ["OT_COLUMN_BFP"])
    result = tool.stage(pilot, tmp_path / "ordinary", bfp_evidence=evidence)
    assert result["excluded"] == [] and len(result["verified"]) == 17
    assert result["status"] == "sources_verified"
    side = tmp_path / "ordinary" / (tool.UNRESOLVED + ".odb.sha")
    assert side.read_text().split() == [tool.proof.BFP_DB, tool.proof.BFP_LEF]
    for bad in ("b0.lef", "cuts.json"):
        case = tmp_path / ("mixed-" + bad)
        case.mkdir()
        for name in ("6_final.odb", "b0.lef", "cuts.json"):
            if name == bad:
                (case / name).write_bytes(b"wrong")
            else:
                (case / name).symlink_to((evidence / name).resolve())
        with pytest.raises(ValueError, match=bad):
            tool.stage(pilot, case / "out", bfp_evidence=case)
        assert not (case / "out").exists()


def test_cfifo_access_requires_explicit_witness(tmp_path):
    if not os.environ.get("OT_COLUMN_CUT_EDGE"):
        pytest.skip("provide the CFIFO candidate and the original pilot window")
    pilot = Path(os.environ["OT_COLUMN_CUT_EDGE"])
    evidence = Path(os.environ["OT_CFIFO_PILOT"])
    with pytest.raises(ValueError, match="CFIFO edge-port"):
        tool.stage(pilot, tmp_path / "unauthorized")
    assert not (tmp_path / "unauthorized").exists()
    out = tmp_path / "verified"
    receipt = tool.stage(pilot, out, bfp_evidence=Path(os.environ["OT_COLUMN_BFP"]), cfifo_evidence=evidence)
    assert len(list(out.glob("*.odb.sha"))) == 17 and not receipt["excluded"]
    row = receipt["verified"]["dsfd_cfifo_crs4"]
    assert row["original"] != row["lef"] == tool.CFIFO_EDGE
    assert (out / "dsfd_cfifo_crs4.odb.sha").read_text().split() == [row["odb"], tool.CFIFO_EDGE]
