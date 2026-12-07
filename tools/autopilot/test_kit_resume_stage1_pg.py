"""COL-CREDIT 12-07: toolcheck heals the PG checker a stage-1 record needs, when the kit's signoff.py uses it."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_resume as KR


def _mk(tmp_path, body):
    kit, rt = tmp_path / "kit", tmp_path / "rt"
    kit.mkdir(); (rt / "current" / "tools" / "die_plan").mkdir(parents=True)
    (kit / "signoff.py").write_text(body)
    for n in ("signoff.py", "pg_connectivity.py", "pg_connectivity.tcl"):
        (rt / "current" / "tools" / "die_plan" / n).write_text("x\n")
    return kit, rt


def test_pg_checker_is_healed(tmp_path):
    kit, rt = _mk(tmp_path, 'SIGNOFF_BUNDLE = ("signoff.py",)\ndef f():\n    import pg_connectivity\n')
    got = KR.toolcheck(str(kit), rt_root=str(rt))
    assert (kit / "pg_connectivity.py").is_file() and (kit / "pg_connectivity.tcl").is_file()
    assert not got["missing"]


def test_a_signoff_without_it_is_left_alone(tmp_path):
    kit, rt = _mk(tmp_path, 'SIGNOFF_BUNDLE = ("signoff.py",)\n')
    KR.toolcheck(str(kit), rt_root=str(rt))
    assert not (kit / "pg_connectivity.py").exists()
