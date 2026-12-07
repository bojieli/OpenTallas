"""COL-CREDIT 12-06: the flow refresh creates grt_pg_replay.tcl beside tt_setup_repair.tcl (which sources it); a kit without the latter is untouched."""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_wave as K


def test_companion_created_only_beside_its_user(tmp_path):
    a, b = tmp_path / "a", tmp_path / "b"
    a.mkdir(); b.mkdir()
    (a / "tt_setup_repair.tcl").write_text("old\n")
    for kit in (a, b):
        subprocess.run(["bash", "-c", K.flow_files_refresh_cmd(str(kit))], check=True)
    assert (a / "grt_pg_replay.tcl").stat().st_size > 0 and "grt_pg_replay" in (a / "tt_setup_repair.tcl").read_text()
    assert not list(b.iterdir())
