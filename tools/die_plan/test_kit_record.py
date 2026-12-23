"""kit_record: the write-once record of a built kit OUTSIDE the kit dir, and count_align_plan's use of it"""
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_record as KR
import count_align_plan as cap
import test_count_align_starttree as TS


def _kit(tmp_path, none=False, stages=b'{"stages": []}'):
    kit = tmp_path / "kit"; (kit / "die_cells").mkdir(parents=True)
    (kit / "die_cells" / "s.json").write_bytes(stages)
    kj = dict(plan_sha256="p" * 64, die_cells_file=dict(status="NONE") if none else dict(name="die_cells/s.json", sha256=hashlib.sha256(stages).hexdigest()))
    (kit / "kit.json").write_text(json.dumps(kj))
    return kit


def test_write_is_write_once_idempotent_and_named_by_the_kit_sha(tmp_path):
    kit = _kit(tmp_path); rd = tmp_path / "rec"
    p, new = KR.write(kit, rd)
    assert new and p.name == hashlib.sha256((kit / "kit.json").read_bytes()).hexdigest() + ".json"
    assert KR.write(kit, rd) == (p, False)                                    # the same record again: unchanged
    p.chmod(0o644); p.write_text(p.read_text().replace('"plan_sha256": "' + "p" * 64, '"plan_sha256": "' + "q" * 64))
    with pytest.raises(ValueError, match="never overwritten"):                # a different record for this kit sha
        KR.write(kit, rd)
    assert "q" * 64 in p.read_text()                                          # and it was not touched


def test_check_finds_a_forged_kit_and_a_forged_copy(tmp_path):
    kit = _kit(tmp_path); p, _ = KR.write(kit, tmp_path / "rec")
    assert KR.check(kit, p) == []
    (kit / "die_cells" / "s.json").write_bytes(b'{"stages": [1]}')           # stages file replaced, kit.json untouched
    assert any("not the file kit.json records" in x for x in KR.check(kit, p))
    forged = _kit(tmp_path / "f", stages=b'{"stages": [2]}')                  # a whole forged kit (own stages, own kit.json, own sha)
    assert any("kit_json_sha256 differs" in x for x in KR.check(forged, p))
    assert any("not named by" in x for x in KR.check(kit, _rename(p, tmp_path / "other.json")))


def _rename(p, to):
    to.write_bytes(p.read_bytes()); return to


def test_none_and_missing_records(tmp_path):
    kit = _kit(tmp_path, none=True); p, _ = KR.write(kit, tmp_path / "rec")
    assert json.loads(p.read_text())["die_cells"] == {"status": "NONE"} and KR.check(kit, p) == []
    old = tmp_path / "old"; old.mkdir(); (old / "kit.json").write_text(json.dumps(dict(plan_sha256="p")))
    with pytest.raises(ValueError, match="no die_cells_file record"):
        KR.write(old, tmp_path / "rec2")


def test_a_kit_forged_as_a_whole_is_refused_by_the_consumer_without_its_record(tmp_path):
    f, plan, kit = TS._mk(tmp_path)                                           # honest kit + record written at build time
    rec = TS._RECS[str(kit)]
    assert TS._load(f, plan, kit)["kit_record"] == str(rec)
    with pytest.raises(ValueError, match="needs --start-solved-kit-record"):
        cap.load_start_solved(f, plan, kit, pins_of=TS.PINS)                  # no record given
    # forge the whole kit: own stages, own kit.json, own sha, legs file of its own: consistent, but the record of the real build does not name it
    fake_dir = tmp_path / "forge"; fake_dir.mkdir()
    g, p2, k2 = TS._mk(fake_dir, stages_mut=lambda sd: sd.update(note="forged"))
    with pytest.raises(ValueError, match="kit_json_sha256 differs|not named by"):
        TS._load(g, p2, k2, kit_record=rec)


def test_main_check_and_write_exit_codes(tmp_path, capsys):
    kit = _kit(tmp_path)
    assert KR.main(["write", str(kit), "--record-dir", str(tmp_path / "r")]) == 0
    rec = next((tmp_path / "r").glob("*.json"))
    assert KR.main(["check", str(kit), str(rec)]) == 0
    (kit / "kit.json").write_text(json.dumps(dict(plan_sha256="x", die_cells_file=dict(status="NONE"))))
    assert KR.main(["check", str(kit), str(rec)]) == 1
