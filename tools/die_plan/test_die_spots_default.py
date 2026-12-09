"""die_bays: the die's per-type spot list is applied to a generated kit by default"""
import json
import hashlib
from pathlib import Path

import die_bays

HERE = Path(__file__).resolve().parent


def test_manifest_matches_lists():
    man = json.loads((HERE / "die_spots/s81_head/MANIFEST.json").read_text())
    for name, row in man["lists"].items():
        data = (HERE / "die_spots/s81_head" / (name + ".tsv")).read_bytes()
        assert hashlib.sha256(data).hexdigest() == row["sha256"]
        assert len(die_bays.read_tsv(HERE / "die_spots/s81_head" / (name + ".tsv"))) == row["spots"]


def test_default_on_listed_type_off_otherwise():
    assert die_bays.spot_list("s81_head", "hd_tile", env={}).name == "hd_tile.tsv"
    assert die_bays.spot_list("s81_head", "hd_tile", env={"OT_GEN_DIE_BAYS": "0"}) is None
    assert die_bays.spot_list("s81_head", "no_such_type", env={}) is None
    assert die_bays.spot_list("s81", "hd_tile", env={}) is None


def test_add_spots_replaces_the_export(tmp_path):
    (tmp_path / "config.mk").write_text("export A = 1\nexport DIE_BAYS_EXTRA = /work/old.tsv\n")
    die_bays.add_spots(tmp_path, die_bays.spot_list("s81_head", "hd_ctl", env={}))
    cfg = (tmp_path / "config.mk").read_text()
    assert cfg.count("DIE_BAYS_EXTRA") == 1 and "/work/die_spots.tsv" in cfg and (tmp_path / "die_spots.tsv").is_file()


def test_face_flops_reserves_the_list():
    text = (HERE / "face_flops.tcl").read_text()
    assert text.index("DIE_SPOT_FF_RESERVE") < text.index("KW-FIX-43 11-10 LAND-RESERVE")
