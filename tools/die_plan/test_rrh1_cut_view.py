import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

import abstract_exact as ae
import rrh1_cut_view as view


def test_bad_input_writes_nothing(tmp_path, monkeypatch):
    src, cuts, dest = (tmp_path / n for n in ("base.lef", "cuts.json", "store"))
    src.write_bytes(b"wrong")
    cuts.write_bytes(b"{}")
    with pytest.raises(ValueError, match="base.lef"):
        view.stage(src, cuts, dest)
    monkeypatch.setattr(view, "PREVIOUS", hashlib.sha256(src.read_bytes()).hexdigest())
    with pytest.raises(ValueError, match="cuts.json"):
        view.stage(src, cuts, dest)
    assert not dest.exists()


def test_stage_keeps_source_and_refuses_overwrite(tmp_path, monkeypatch):
    src, cuts, dest = (tmp_path / n for n in ("base.lef", "cuts.json", "store"))
    src.write_text("MACRO core\n  SIZE 100 BY 50 ;\n  OBS\n    LAYER M4 ;\n"
                   "     RECT  1 10 30 10.024 ;\n  END\nEND core\n")
    cuts.write_text(json.dumps({"V4": [[x, 20, x + 24, 44] for x in range(100, 66400, 100)]}))
    original = src.read_bytes()
    expected = tmp_path / "reference.lef"
    assert ae.add_cut_obs(src, expected, json.loads(cuts.read_bytes())) == {"V4": 663}
    for field, file in [("PREVIOUS", src), ("CUTS", cuts), ("EXPECTED", expected)]:
        monkeypatch.setattr(view, field, hashlib.sha256(file.read_bytes()).hexdigest())
    out = view.stage(src, cuts, dest)
    assert out.read_bytes() == expected.read_bytes()
    with pytest.raises(FileExistsError):
        view.stage(src, cuts, dest)
    assert src.read_bytes() == original


@pytest.mark.parametrize("strict", ["0", "1"])
def test_missing_store_from_clean_process(tmp_path, strict):
    """A missing external object never silently selects a previous repair."""
    code = """
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import lef_override as loader

base = Path(sys.argv[2])
assert base.is_file()
try:
    chosen = loader.select(str(base), lambda x: x)
except ValueError as exc:
    assert sys.argv[3] == '1' and 'absent on this host' in str(exc)
else:
    assert sys.argv[3] == '0' and chosen == str(base)
    assert str(base) in loader.FALLBACK and not loader.APPLIED
"""
    tools = Path(view.__file__).parent
    base = tools.parents[1] / "physical/die_plan/s81/cores/eng/lef" / view.NAME
    if not base.is_file():
        pytest.skip("sparse checkout lacks the S81 parent base LEF")
    subprocess.run([sys.executable, "-I", "-c", code, str(tools), str(base), strict],
                   env=dict(os.environ, OT_LEF_VIEW_STORE=str(tmp_path), OT_LEF_STRICT=strict),
                   check=True)


def test_pinned_registry_matches_counted_source():
    folder = Path(__file__).with_name("lef_overrides")
    row = json.loads((folder / "map.json").read_text())[view.NAME]
    assert row["external"] and row["sha256"] == view.EXPECTED
    assert row["base_sha256"] == "65f0fdaa2110de26cddde6e8aeeac24460f0b34ec1b8bf54221c435cf15b4eb8"
    [entry] = [s.split("\t") for s in (folder / "EXTERNAL-VIEWS.tsv").read_text().splitlines()
               if s.split("\t")[4] == "dsdv_eng_rr_h1"]
    assert entry[:4] == [view.EXPECTED, row["md5"], row["base_sha256"],
                         "fb5089a9f3700b0241e1ebf1ca2281bbcd476f62b38ff55832cb5c1275c2a584"]
