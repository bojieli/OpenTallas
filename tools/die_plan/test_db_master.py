"""db_master.py: the database keeps the macro masters of synthesis; a LEF changed afterwards must be seen and can be swapped in (c1x t10, 12-26)."""
import json
import os
from pathlib import Path

import pytest

import db_master as D
import lef_view_check as V

LEF = """MACRO ot_core_a
  SIZE 10 BY 20 ;
  PIN a
    PORT
      LAYER M4 ;
        RECT 0 1 {x} 1.024 ;
    END
  END a
  OBS
    LAYER M5 ;
      RECT 1 1 2 2 ;
  END
END ot_core_a
"""


def kit(tmp_path, x="0.5", stages=("1_synth",)):
    k = tmp_path / "kit"
    (k / "macros").mkdir(parents=True)
    (k / "macros/ot_core_a.lef").write_text(LEF.format(x=x))
    (k / "orfs_image").write_text("img\n")
    base = k / "run/results/asap7/d/base"
    base.mkdir(parents=True)
    for s in stages:
        (base / f"{s}.odb").write_text("old database")
    os.utime(base / "1_synth.odb", (1000, 1000))
    return k, base


def fake(master_x=500, swap_ok=True):
    """stands for openroad in docker: writes the dump of a database whose pin ends at master_x, or the swapped database"""
    def run(img, mounts, env, script, log):
        work = Path(mounts[1][0])
        if "DBM_OUT" in env:
            (work / "dump.txt").write_text(f"M ot_core_a 1000 10000 20000 2\nO - M5 1000 1000 2000 2000\nP a M4 0 1000 {master_x} 1024\nEND\n")
            Path(log).write_text("")
        else:
            (work / "new.odb").write_text("new database")
            Path(log).write_text("VSW RESULT OK\n" if swap_ok else "VSW RESULT FAIL\n")
        return 0
    return run


def test_a_master_that_matches_the_kit_lef_passes(tmp_path):
    k, _base = kit(tmp_path)
    assert D.check(k, run=fake()) == (0, {})


def test_a_master_older_than_the_lef_is_stale_in_every_database_looked_at(tmp_path):
    k, _base = kit(tmp_path, stages=("1_synth", "2_4_floorplan_pdn"))
    rc, bad = D.check(k, run=fake(master_x=400))
    assert rc == 1 and bad == {"1_synth": ["ot_core_a"], "2_4_floorplan_pdn": ["ot_core_a"]}


def test_a_database_that_cannot_be_read_is_not_a_pass(tmp_path):
    k, _base = kit(tmp_path)
    assert D.check(k, run=lambda *a: (Path(a[4]).write_text("boom"), 1)[1])[0] == 2


def test_fix_swaps_keeps_the_old_file_and_its_time(tmp_path):
    k, base = kit(tmp_path)
    assert D.fix(k, "1_synth", run=fake(master_x=400)) == 0
    assert (base / "1_synth.odb").read_text() == "new database" and (base / "1_synth.odb").stat().st_mtime == 1000
    assert (base / "1_synth.odb.oldmaster").read_text() == "old database"
    assert json.loads((k / "DB_MASTER_SWAP_1_synth.json").read_text())["masters"] == ["ot_core_a"]


def test_a_failed_swap_leaves_the_database_alone(tmp_path):
    k, base = kit(tmp_path)
    assert D.fix(k, "1_synth", run=fake(master_x=400, swap_ok=False)) == 2
    assert (base / "1_synth.odb").read_text() == "old database"


@pytest.mark.parametrize("master_x,want", [(500, 0), (400, 1)])
def test_the_view_check_reads_the_database_master(tmp_path, monkeypatch, master_x, want):
    k, _base = kit(tmp_path)
    monkeypatch.setattr(D, "openroad", fake(master_x))
    monkeypatch.setattr(D.check, "__defaults__", (None, D.openroad, print))
    monkeypatch.setattr(V, "check", lambda *a, **kw: [("ot_core_a.lef", "OK", "0" * 64, "0" * 64, "test")])
    assert V.main([str(k)]) == want
