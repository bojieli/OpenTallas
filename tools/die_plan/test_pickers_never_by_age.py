"""R26 C5: no picker settles two different inputs by age"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adv_colsync as CS  # noqa: E402
import adv_tied_bits as TB  # noqa: E402
import cts_read as CR  # noqa: E402


def put(p, text, age):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    os.utime(p, (age, age))


def test_two_different_files_give_no_answer(tmp_path):
    put(tmp_path / "a.json", "1", 1000)
    assert TB._newest(tmp_path, "*.json").endswith("a.json")
    put(tmp_path / "b.json", "1", 2000)
    assert TB._newest(tmp_path, "*.json") is not None                 # identical content is one input
    put(tmp_path / "b.json", "2", 2000)
    assert TB._newest(tmp_path, "*.json") is None


def test_two_sidecars_and_two_cts_logs(tmp_path):
    d = tmp_path / "physical" / "die_plan" / "x"
    put(d / "one_sidecar.json", '{"collector": 1}', 1000)
    assert CS._find_sidecar(tmp_path, {}).endswith("one_sidecar.json")
    put(d / "two_sidecar.json", '{"collector": 2}', 2000)
    assert CS._find_sidecar(tmp_path, {}) is None
    assert CS._find_sidecar(tmp_path, dict(sidecar="x.json")) == "x.json"
    for n, age in (("a", 1000), ("b", 2000)):
        put(tmp_path / "run" / "logs" / "asap7" / n / "base" / "4_1_cts.log", n, age)
    assert CR._log_of(str(tmp_path)) is None
