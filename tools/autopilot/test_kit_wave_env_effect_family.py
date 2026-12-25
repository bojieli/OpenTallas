import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as K


def _rec(noenv, fam):
    return {"stage": "env_effect", "reason": "unclassified failure @env_effect", "block_sha": "b",
            "input_parts": {"v": 2, "noenv": noenv, "env": {}, "fam": fam, "stg": {}, "pc": {}, "rf": {}}}


def test_env_effect_is_generator_family():
    assert K.stage_family("env_effect") == "gen"


def test_generator_fix_releases_env_effect_row(monkeypatch):
    now = {"v": 2, "noenv": "n", "env": {}, "fam": {"gen": "new", "flow": "f"}, "stg": {}, "pc": {}, "rf": {}}
    monkeypatch.setattr(K, "input_parts", lambda *a, **k: now)
    monkeypatch.setattr(K, "is_infra_fail", lambda rec: False)
    assert not K.so_same_input({}, "d", {"item": "i"}, _rec("n", {"gen": "old", "flow": "f"}))
    assert K.so_same_input({}, "d", {"item": "i"}, _rec("n", {"gen": "new", "flow": "f"}))
