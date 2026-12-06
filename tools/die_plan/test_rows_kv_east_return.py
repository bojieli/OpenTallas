import json
from pathlib import Path
import subprocess
import sys


def test_conflicting_sidecar_leaves_both_inputs_and_output_intact(tmp_path):
    files = {
        "in.json": {"ports": ["west"]},
        "out.json": {"previous": "output"},
        "table.json": {"bands": ["newer"]},
        "asbuilt.json": {"clock_landing_table": "table.json"},
        "plan.json": {"ops": [{"op": "replace", "path": "/ports/0", "old": "west", "value": "east"}]},
        "side.json": {"ops": [{"op": "replace", "path": "/bands/0", "old": "west", "value": "east"}]},
    }
    for path, value in files.items():
        (tmp_path / path).write_text(json.dumps(value))
    run = subprocess.run([
        sys.executable, "-IB", str(Path(__file__).with_name("rows_kv_east_return.py")),
        "in.json", "out.json", "report.json", "--asbuilt", "asbuilt.json", "--patches", ".",
    ], cwd=tmp_path, capture_output=True, text=True)
    assert run.returncode != 0 and "/bands/0" in run.stderr
    for path, value in files.items():
        assert json.loads((tmp_path / path).read_text()) == value
    assert not (tmp_path / "report.json").exists()
