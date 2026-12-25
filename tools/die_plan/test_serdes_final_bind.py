"""serdes_final_bind: one database per serdes record (swap / verify) and the run_kit wiring."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import serdes_final_bind as SFB  # noqa: E402


def mk(base, **extra):
    base.mkdir(parents=True, exist_ok=True)
    for f in SFB.FILES:
        (base / f).write_text("orig " + f)
    for f, t in extra.items():
        (base / f).write_text(t)


def test_swap_moves_all_three_and_records_sha(tmp_path):
    mk(tmp_path, **{"6_final.odb.bind": "new odb", "6_final.def.bind": "new def", "6_final.v.bind": "new v"})
    (tmp_path / "a.json").write_text(json.dumps(dict(renamed=1, antenna_nets=0)))
    rec = SFB.swap(tmp_path, tmp_path / "a.json", tmp_path / "o.json")
    assert rec["rewritten"] and rec["renamed"] == 1 and rec["antenna_nets"] == 0
    assert (tmp_path / "6_final.odb").read_text() == "new odb" and not (tmp_path / "6_final.odb.bind").exists()
    assert rec["sha256"]["6_final.v"] == SFB.sha(tmp_path / "6_final.v")


def test_swap_without_rename_keeps_files(tmp_path):
    mk(tmp_path)
    (tmp_path / "a.json").write_text(json.dumps(dict(renamed=0, antenna_nets=3)))
    rec = SFB.swap(tmp_path, tmp_path / "a.json", tmp_path / "o.json")
    assert not rec["rewritten"] and (tmp_path / "6_final.def").read_text() == "orig 6_final.def"


def test_swap_partial_rewrite_refused(tmp_path):
    mk(tmp_path, **{"6_final.odb.bind": "x"})
    (tmp_path / "a.json").write_text("{}")
    with pytest.raises(SystemExit):
        SFB.swap(tmp_path, tmp_path / "a.json", tmp_path / "o.json")


def verify_setup(tmp_path, merged_sha=None):
    mk(tmp_path)
    (tmp_path / "a.json").write_text(json.dumps(dict(renamed=0, antenna_nets=0)))
    rec = SFB.swap(tmp_path, tmp_path / "a.json", tmp_path / "bind.json")
    (tmp_path / "short.json").write_text(json.dumps(dict(shorts=0, short_pairs=0, macro_overlaps=5, db="x")))
    (tmp_path / "drc.rpt").write_text("violation type: Metal Spacing\n\tsrcs: net:a\nviolation type: Min Width\n")
    (tmp_path / "m.json").write_text(json.dumps(dict(verdict="PASS", parent_def_sha256=merged_sha or rec["sha256"]["6_final.def"],
                                                      empty_allowed=["ot_sram_x"], new_hardcore=0)))
    return ["verify", "--base", str(tmp_path), "--bind", str(tmp_path / "bind.json"), "--short", str(tmp_path / "short.json"),
            "--drc", str(tmp_path / "drc.rpt"), "--merged", str(tmp_path / "m.json"), "--out", str(tmp_path / "final.json")]


def test_verify_bound(tmp_path):
    assert SFB.main(verify_setup(tmp_path)) == 0
    r = json.loads((tmp_path / "final.json").read_text())
    assert r["bound"] and r["check_drc_markers"] == 2 and r["short_scan"]["shorts"] == 0 and r["merged_drc"]["verdict"] == "PASS"


def test_verify_merged_on_other_def_fails(tmp_path):
    assert SFB.main(verify_setup(tmp_path, merged_sha="0" * 64)) == 3
    assert not json.loads((tmp_path / "final.json").read_text())["bound"]


def test_verify_db_changed_after_bind_fails(tmp_path):
    args = verify_setup(tmp_path)
    (tmp_path / "6_final.odb").write_text("changed")
    assert SFB.main(args) == 3


def test_tcl_and_sh_wiring():
    tcl = (HERE / "serdes_final_bind.tcl").read_text()
    assert tcl.index("source /work/output_net_identity.tcl") < tcl.index("[ot_output_net_identity]") < tcl.index("write_verilog $base")
    assert "write_def" in tcl and "check_antennas" in tcl
    sh = (HERE / "serdes_final_bind.sh").read_text()
    assert "swap" in sh and "verify" in sh and "odb_short_scan.py" in sh and "check_drc" in sh
    assert (HERE / "post_route_drv" / "output_net_identity.tcl").is_file()


def test_gen_phys_stages_and_runs_only_with_the_flag():
    g = (HERE / "gen_phys.py").read_text()
    assert 'OT_SERDES_FINAL_BIND' in g and "serdes_final_bind.on" in g
    i = g.index("bash /work/serdes_final_bind.sh bind")
    j = g.index("bash /work/serdes_final_bind.sh post")
    k = g.index("merged_gds_drc.py kit --kit /work --local")
    a = g.index("abstract_exact.py form --base")
    assert i < a < k < j
    assert "[ -f /work/serdes_final_bind.on ]" in g[i - 400:i]
