"""TOOLFIX hints file (COORD 12-24): gen env OT_PLACE_REGIONS_FILE = external place_regions of one type, merged into the kit's place_regions_data.tcl,
sha256 recorded, the plan (and its sha) untouched.   python3 -m pytest -q tools/die_plan/test_place_regions_file.py"""
import copy
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys  # noqa: E402

BANK = {"name": "rp_chdq1_bank", "inst_re": r"u_chdq1\.", "kind": "soft", "util": 0.4, "box_um": [10, 10, 60, 60]}
TYPE = {"outline_um": [400.0, 300.0], "place_regions": [BANK]}


def hints(tmp_path, doc, name="hints.json"):
    p = tmp_path / name
    p.write_text(doc if isinstance(doc, str) else json.dumps(doc))
    return p


def row(i, **kw):
    r = {"name": f"hint_r{i}", "inst_re": rf"u_ctl\.r{i}\[", "kind": "soft", "util": 0.5, "box_um": [20.0 * i, 30, 20.0 * i + 50, 80]}
    r.update(kw)
    return r


def test_hints_are_written_into_place_regions_data_with_the_plan_region_kept(tmp_path, capsys):
    plan_type = copy.deepcopy(TYPE)
    f = hints(tmp_path, {"type": "sle_ctl", "regions": [row(i) for i in range(12)]})
    kit = tmp_path / "kit"
    kit.mkdir()
    cfg = gen_phys.install_place_regions_file(kit, plan_type, "sle_ctl", f)
    data = (kit / "place_regions_data.tcl").read_text()
    assert "rp_chdq1_bank" in data and all(f"hint_r{i} " in data for i in range(12))
    assert data.count("soft") == 13
    sha = hashlib.sha256(f.read_bytes()).hexdigest()
    rec = json.loads((kit / "place_regions_file.json").read_text())
    assert rec["sha256"] == sha and rec["path"] == str(f) and rec["type"] == "sle_ctl" and len(rec["regions"]) == 12 and rec["kept"] == ["rp_chdq1_bank"]
    assert f"PLACE-REGIONS-FILE {sha[:12]} {f}" in capsys.readouterr().out
    assert any(sha in c for c in cfg) and (kit / "place_regions.tcl").is_file()
    assert plan_type == TYPE                                             # the plan type is not touched: its sha cannot move


def test_replace_drops_only_the_named_plan_regions(tmp_path):
    kit = tmp_path / "kit"
    kit.mkdir()
    t = {"outline_um": [400, 300], "place_regions": [BANK, dict(BANK, name="other", inst_re=r"u_oth\.")]}
    gen_phys.install_place_regions_file(kit, t, "x", hints(tmp_path, {"regions": [row(1, name="rp_chdq1_bank")], "replace": ["rp_chdq1_bank"]}))
    data = (kit / "place_regions_data.tcl").read_text()
    assert "other" in data and data.count("rp_chdq1_bank") == 1 and r"u_ctl\.r1\[" in data and r"u_chdq1\." not in data and r"u_oth\." in data
    assert json.loads((kit / "place_regions_file.json").read_text())["replace"] == ["rp_chdq1_bank"]


def test_hint_without_replace_cannot_reuse_a_plan_name(tmp_path):
    with pytest.raises(ValueError):
        gen_phys.place_regions_hints(TYPE, "x", hints(tmp_path, {"regions": [row(1, name="rp_chdq1_bank")]}))


@pytest.mark.parametrize("bad", [
    "{not json", "[]", {"regions": "x"}, {"regions": [], "extra": 1}, {"regions": [row(1, bogus=1)]}, {"regions": [{"inst_re": "a"}]},
    {"regions": [row(1, box_um=[10, 10, 500, 60])]}, {"regions": [row(1, box_um=[-5, 10, 60, 60])]}, {"regions": [row(1, box_um=[10, 10, 60])]},
    {"regions": [{"name": "c", "inst_re": "a", "centre_um": [401, 5]}]}, {"regions": [row(1, kind="fixed")]}, {"regions": [row(1, util=0.95)]},
    {"regions": [row(1, inst_re="a{b")]}, {"regions": [row(1), row(1)]}, {"regions": [], "replace": ["nope"]}, {"type": "other", "regions": []},
    {"regions": [], "replace": "rp_chdq1_bank"}, {"regions": [row(1, box_um=[True, 1, 2, 3])]}])
def test_malformed_or_outside_files_are_refused(tmp_path, bad):
    with pytest.raises(ValueError):
        gen_phys.place_regions_hints(TYPE, "x", hints(tmp_path, bad))


def test_missing_file_is_refused_and_nothing_is_written(tmp_path):
    kit = tmp_path / "kit"
    kit.mkdir()
    with pytest.raises(ValueError):
        gen_phys.install_place_regions_file(kit, TYPE, "x", tmp_path / "absent.json")
    assert list(kit.iterdir()) == []


def test_malformed_file_writes_nothing_into_the_kit(tmp_path):
    kit = tmp_path / "kit"
    kit.mkdir()
    with pytest.raises(ValueError):
        gen_phys.install_place_regions_file(kit, TYPE, "x", hints(tmp_path, {"regions": [row(1, box_um=[0, 0, 999, 9])]}))
    assert list(kit.iterdir()) == []


def test_gen_calls_the_hints_only_with_the_env():
    src = Path(gen_phys.__file__).read_text()
    assert 'os.environ.get("OT_PLACE_REGIONS_FILE", "").strip()' in src
    assert "install_place_regions_file(kd, P.types[tn], tn, _prf) if _prf else install_place_regions(kd, P.types[tn].get(\"place_regions\"))" in src
