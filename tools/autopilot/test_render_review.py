import json
from pathlib import Path
import subprocess
import sys

import pytest


@pytest.mark.parametrize("routed", [False, True])
def test_review_renders_with_or_without_signoff(tmp_path, routed):
    meta = {"kit": "/kit", "odb": "/kit/checkpoint.odb"}
    if routed:
        signoff = tmp_path / "signoff.json"
        signoff.write_text(json.dumps({"verdict": "NOT SIGNED", "reasons": ["timing"]}))
        meta["signoff"] = str(signoff)
    (tmp_path / "review.json").write_text(json.dumps(meta))
    (tmp_path / "layout.json").write_text(json.dumps({"die": [0, 0, 100, 100]}))
    renderer = Path(__file__).with_name("render_review.py")

    subprocess.run([sys.executable, "-I", str(renderer), str(tmp_path)], check=True)

    assert (tmp_path / "floorplan.png").is_file()
    assert (tmp_path / "paths.png").is_file()
    summary = (tmp_path / "summary.txt").read_text()
    assert "odb /kit/checkpoint.odb" in summary
    assert ("verdict NOT SIGNED" in summary) == routed
    assert ("  - timing" in summary) == routed
