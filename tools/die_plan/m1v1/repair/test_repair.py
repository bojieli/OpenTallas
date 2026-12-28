"""The host-side pieces of the via-move repair that run without klayout / OpenROAD: marker counting and blacklisting."""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(script, *args):
    return subprocess.run([sys.executable, "-I", str(HERE / script), *map(str, args)], capture_output=True, text=True, check=True).stdout


def test_runner_parses_and_finds_the_repo_deck():
    subprocess.run(["bash", "-n", str(HERE / "run.sh")], check=True)
    assert (HERE.parent / "short.lydrc").is_file()


def test_count_splits_own_and_library_markers(tmp_path):
    item = "<item><category>'M1.S.6'</category><cell>%s</cell></item>"
    rep = tmp_path / "c.lyrdb"
    rep.write_text("<report-database><items>%s%s</items></report-database>" % (item % "top", item % "NAND_ASAP7"))
    got = json.loads(run("count.py", rep, "top"))
    assert got == dict(own_total=1, own={"M1.S.6": 1}, libcell=1)


def test_router_marker_blacklists_the_near_move_only(tmp_path):
    (tmp_path / "plan.json").write_text(json.dumps([dict(x=1.0, y=1.0, dx_nm=2), dict(x=9.0, y=9.0, dx_nm=2)]))
    (tmp_path / "r.rpt").write_text("  violation type: x\n    srcs: net:a net:b\n    bbox = ( 0.99, 0.99) - ( 1.01, 1.01) on Layer M2\n")
    assert "moves blacklisted 1" in run("black.py", tmp_path, tmp_path / "r.rpt")
    assert json.loads((tmp_path / "black.json").read_text()) == [[1.0, 1.0, 2]]


def test_no_rewired_nets_is_a_no_op(tmp_path):
    (tmp_path / "rb.log").write_text("ROUTE_BIND OK\n")
    assert "REWIRED none" in run("black_rewired.py", tmp_path, tmp_path)


def test_verdict_says_repend_only_when_clean(tmp_path):
    def go(rd, total):
        return subprocess.run([sys.executable, "-I", str(HERE / "verdict.py"), "u", "new.odb", "ab", rd,
                               json.dumps(dict(own_total=total, own={}, libcell=1))], capture_output=True, text=True)
    ok = go("0", 0)
    assert ok.returncode == 0 and ok.stdout.startswith("REPEND u ")
    for rd, total in (("0", 3), ("1", 0), ("NOCHECK", 0)):
        bad = go(rd, total)
        assert bad.returncode == 2 and bad.stdout.startswith("NOTCLEAN u ") and "REPEND" not in bad.stdout


def test_runner_ends_with_the_verdict():
    text = (HERE / "run.sh").read_text()
    assert "verdict.py" in text.rstrip("\n").split("\n")[-1] and 'echo "REPEND' not in text
