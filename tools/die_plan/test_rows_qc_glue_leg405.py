#!/usr/bin/env python3
"""rows_qc_glue_leg405.py --move-core: origin written, sites pushed off the macro, overlaps refused."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

TOOL = Path(__file__).resolve().parent / "rows_qc_glue_leg405.py"


def run(*extra):
    d = Path(tempfile.mkdtemp())
    t = dict(outline_um=[500, 500], placement_guides=[dict(inst="u_a", bbox_um=[10, 10, 60, 60])],
             hard_cores=[dict(inst="m0", origin_um=[100, 100], outline_um=[40, 60]), dict(inst="m1", origin_um=[300, 300], outline_um=[40, 40])],
             relay_sites={"a": [200.0, 230.0], "b": [20.0, 20.0]})
    (d / "in.json").write_text(json.dumps(dict(partition_types=dict(glue=t))))
    r = subprocess.run([sys.executable, str(TOOL), str(d / "in.json"), str(d / "out.json"), str(d / "rep.json"), *extra], capture_output=True, text=True)
    return r, d


def test_move_core():
    r, d = run("--move-core", "m0", "190", "200")
    assert r.returncode == 0, r.stderr
    t = json.loads((d / "out.json").read_text())["partition_types"]["glue"]
    assert t["hard_cores"][0]["origin_um"] == [190.0, 200.0]
    x, y = t["relay_sites"]["a"]
    assert not (184 < x < 236 and 194 < y < 266), (x, y)
    assert t["relay_sites"]["b"] == [20.0, 20.0]
    assert json.loads((d / "rep.json").read_text())["moved_cores"][0]["sites_pushed"] == 1
    for args, why in ((("m0", "290", "290"), "overlaps"), (("m0", "20", "20"), "covers guide"), (("m0", "480", "10"), "outline"), (("zz", "1", "1"), "hard cores")):
        r, _ = run("--move-core", *args)
        assert r.returncode != 0 and why in r.stderr, (args, r.stderr)
    print("PASS")


if __name__ == "__main__":
    test_move_core()
