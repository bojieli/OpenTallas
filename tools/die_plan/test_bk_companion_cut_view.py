import hashlib
import json
from pathlib import Path

import pytest

import abstract_exact as ae
import bk_companion_cut_view as bk


@pytest.mark.parametrize("master", sorted(bk.SOURCES))
def test_signed_database_and_base_are_registered(master):
    table = Path(__file__).with_name("lef_overrides") / "EXTERNAL-VIEWS.tsv"
    [row] = [line.split("\t") for line in table.read_text().splitlines()
             if line.split("\t")[4] == master]
    spec = bk.SOURCES[master]
    assert row[3] == spec["odb"]
    assert row[0] in {spec["source_sha"], spec["view_sha"]}


@pytest.mark.parametrize("master", sorted(bk.SOURCES))
def test_replay_and_reject_drift(master, tmp_path, monkeypatch):
    spec = bk.SOURCES[master]
    src = tmp_path / "input.lef"
    src.write_text(f"MACRO {master}\n  SIZE 100 BY 50 ;\n  OBS\n    LAYER M4 ;\n"
                   f"     RECT  1 10 30 10.024 ;\n  END\nEND {master}\n")
    cuts = tmp_path / "cuts.json"
    cuts.write_text(json.dumps({"V4": [[x, 20, x + 24, 44]
                                       for x in range(0, 100 * spec["count"], 100)]}))
    dest = tmp_path / "private"
    ref = tmp_path / "expected.lef"
    assert ae.add_cut_obs(src, ref, json.loads(cuts.read_bytes())) == {"V4": spec["count"]}
    for label, f in [("source_sha", src), ("cuts_sha", cuts), ("view_sha", ref)]:
        with pytest.raises(ValueError, match="unexpected SHA-256"):
            bk.stage(master, src, cuts, dest)
        assert not dest.exists()
        monkeypatch.setitem(spec, label, hashlib.sha256(f.read_bytes()).hexdigest())
    result = bk.stage(master, src, cuts, dest)
    assert result == dest / spec["view_sha"] / (master + ".lef")
    assert result.read_bytes() == ref.read_bytes()
    with pytest.raises(FileExistsError):
        bk.stage(master, src, cuts, dest)
