import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).with_name("rows_kv_tree_of_record.py")


@pytest.mark.parametrize("good", [True, False])
def test_binds_only_matching_files(tmp_path, good):
    value = {}
    for key, name in (("tree_json", "tree.json"), ("ctree_v", "ctree.v"), ("spef_tt", "clock_tt.spef")):
        (tmp_path / name).write_text(name)
        value[key] = {"path": name, "sha12": hashlib.sha256(name.encode()).hexdigest()[:12] if good else "0" * 12}
    rec = tmp_path / "rec.json"
    rec.write_text(json.dumps({"die": "qwen_kvsys", "row": {"path": "clock.spine.tree_of_record", "value": value}}))
    (tmp_path / "in.json").write_text(json.dumps({"clock": {"spine": {}}}))
    run = subprocess.run([sys.executable, str(SCRIPT), tmp_path / "in.json", tmp_path / "out.json", tmp_path / "rep.json", rec, tmp_path])
    assert (run.returncode == 0) == good
    if good:
        assert json.loads((tmp_path / "out.json").read_text())["clock"]["spine"]["tree_of_record"] == value
