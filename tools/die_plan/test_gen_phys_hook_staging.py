"""KV-GATES 12-06: every gen_phys staging list that copies tt_setup_repair.tcl also stages grt_pg_replay.tcl, which it sources
(kit preflight hook_sources failed every kit with a post-place measure)."""
import re
from pathlib import Path


def test_tt_setup_repair_is_staged_with_the_file_it_sources():
    here = Path(__file__).resolve().parent
    assert "grt_pg_replay.tcl" in (here / "tt_setup_repair.tcl").read_text()
    lists = re.findall(r"for _f in \(([^)]*\"tt_setup_repair\.tcl\"[^)]*)\)", (here / "gen_phys.py").read_text())
    assert lists
    assert all('"grt_pg_replay.tcl"' in x for x in lists), lists
