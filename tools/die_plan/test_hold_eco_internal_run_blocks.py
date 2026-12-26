"""BLOCK-DIR 12-25 (S81-COL): hold_eco_internal_run.py --block-dir, from the folder to the line the route log prints for it."""
import json
import re
import shutil
import sys
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hold_eco_internal_run as H  # noqa: E402
import test_eol_ripset as ER  # noqa: E402

LAYERS = ["M%d" % i for i in range(1, 10)]
GOOD = {"block_M2.tsv": "# x0 y0 x1 y1\n1.000 2.000 1.160 2.070\n\n", "block_M3.tsv": "3.0 4.0 3.055 4.220\r\n5\t6\t7\t8\tnote\n"}
MARKERS = "violation type: Short\n\tsrcs: net:da net:sel1\n\tbbox = (1, 1) - (2, 2) on Layer M2\n"
KEY = "OT_HEI_BLOCK_DIR=/out/blocks"


def _env(cmd):
    return [cmd[i + 1] for i in range(len(cmd) - 1) if cmd[i] == "-e"]


def _folder(path, files):
    path.mkdir(parents=True)
    for n, t in files.items():
        (path / n).write_text(t, newline="")
    return path


@pytest.fixture
def w(tmp_path, monkeypatch):
    """a fresh run (standard insert, frozen route) with every container stubbed.  The route stub lays what the real Tcl would read from the mounted folder"""
    ro = tmp_path / "rt/tools/die_plan/post_route_drv"
    ro.mkdir(parents=True)
    for f in ("hold_eco_internal_insert.tcl", "hold_eco_internal_route.tcl"):
        (ro / f).write_text("#")
    (tmp_path / "rt/tools/die_plan/hold_eco_internal.py").write_text("#")
    base, kit, so1 = tmp_path / "base", tmp_path / "kit", tmp_path / "so1"
    base.mkdir()
    kit.mkdir()
    (base / "6_final.odb").write_text("odb")
    (kit / "config.mk").write_text("")
    for c in ("ff", "tt"):
        (so1 / c).mkdir(parents=True)
        (so1 / c / "session.tcl").write_text("#")
        (so1 / c / ("ep_%s.tsv" % c)).write_text("x")
        (so1 / c / "cmd.sh").write_text("docker run -v /nomcap_src:/nomcap:ro x\n")
    s = types.SimpleNamespace(tmp=tmp_path, routes=[], tech=[], containers=[], lose=None, rc=0, markers="", grt=False, blocks=_folder(tmp_path / "blk", GOOD),
                              argv=["--base", str(base), "--kit", str(kit), "--name", "u", "--rt", str(tmp_path / "rt"), "--first-signoff", str(so1)])

    def run(cmd, log=None, dry=False, **kw):
        cmd = [str(x) for x in cmd]
        s.containers.append(cmd)
        name = Path(log).name if log else ""
        if name == "drv.log":
            for f in H.RESUME_FILES:
                p = Path(log).parents[1] / f
                if not p.exists():
                    p.write_text("x\n")
            Path(log).write_text("DRV check_placement OK\n")
        elif name == "plan.log":
            (Path(log).parent / "plan.tsv").write_text("u/a/D\t2\n# summary {}\n")
        elif name == "relchk.log":
            Path(log).write_text("RELCHK da OK \n")
        elif name == "route.log":
            s.routes.append(cmd)
            ins = Path(next(x for x in cmd if x.endswith(":/out")).rsplit(":", 1)[0])
            second = Path(log).parent.name == "pass2"
            r = Path(log).parent / "route"
            r.mkdir(exist_ok=True)
            text = ""
            if any(x.startswith("OT_HEI_GRT_IN=") for x in _env(cmd)):
                rows = sum(b["rows"] for b in H.read_block_dir(ins / "blocks")) + s.spot_rects
                text = "OT_HEI_ROUTE checkpoint block rects present: %d of 99 obstructions, base 5\n" % (rows - (1 if s.lose == "ckpt" else 0))
            elif KEY in _env(cmd):
                for f in sorted((ins / "blocks").iterdir()):
                    n = sum(1 for ln in f.read_text().split("\n") if re.match(r"\s*-?[0-9.]+\s+-?[0-9.]+\s+-?[0-9.]+\s+-?[0-9.]+", ln))
                    if s.lose == ("pass2" if second else "pass1"):
                        n -= 1
                    text += "OT_HEI_ROUTE blocked %d rect(s) on %s from %s for this route\n" % (n, f.stem[6:], f.name)
            if s.grt:
                (r / "hei_grt.odb").write_text("g")
            (r / "selected_nets.txt").write_text("sel1\n")
            (r / "fz_state.tsv").write_text("x\n")
            if s.rc and not second:
                Path(log).write_text(text)
                return s.rc
            (r / "hei_routed.odb").write_text("pass2" if second else "pass1")
            (r / "hei_drc.rpt").write_text("" if second else s.markers)
            Path(log).write_text(text + "OT_HEI_ROUTE_DONE nets 3\n")
        return 0
    s.spot_rects = 0
    monkeypatch.setattr(H, "run", run)
    monkeypatch.setattr(H, "own_memory_limit_gb", lambda *a, **k: 200.0)
    monkeypatch.setattr(H, "native_tables", lambda so: True)
    monkeypatch.setattr(H, "libs_from_receipt", lambda p: (["/l/a.lib"], ["/OpenROAD-flow-scripts/a.lib"]))
    monkeypatch.setattr(H, "merge_endpoints", lambda d, o: 1)
    monkeypatch.setattr(H, "check_limits", lambda *a, **k: [])
    monkeypatch.setattr(H, "welded_cmd", lambda *a, **k: ["welded"])
    monkeypatch.setattr(H, "welded_check", lambda *a, **k: (0, "", None))
    monkeypatch.setattr(H, "count_obstructions", lambda *a, **k: 5)
    monkeypatch.setattr(H, "rt_sha", lambda rt: "r" * 40)
    monkeypatch.setattr(H, "block_tech", lambda user, image, odb: (s.tech.append(str(odb)), (1000, LAYERS))[1])
    monkeypatch.delenv("OT_HEI_ALLOW_CONGESTION", raising=False)

    def go(out, *extra):
        return H.main(s.argv + ["--out", str(tmp_path / out)] + [str(x) for x in extra])
    s.go = go
    s.res = lambda out: json.loads((tmp_path / out / "RESULT.json").read_text())
    return s


def test_the_folder_is_copied_recorded_and_given_to_the_route(w):
    assert w.go("o", "--stop-after-route", "--block-dir", w.blocks) == 5
    assert len(w.routes) == 1 and _env(w.routes[0]).count(KEY) == 1
    assert {f.name: f.read_bytes() for f in (w.tmp / "o/ins/blocks").iterdir()} == {f.name: f.read_bytes() for f in w.blocks.iterdir()}
    want = [{"name": n, "layer": n[6:8], "rows": r, "sha256": H.file_sha256(w.blocks / n)} for n, r in (("block_M2.tsv", 1), ("block_M3.tsv", 2))]
    assert w.res("o")["blocks"] == want and json.loads((w.tmp / "o/INSERTED.json").read_text())["blocks"] == want
    assert w.tech == [str(w.tmp / "base/6_final.odb")]                              # checked against the database that is routed


def test_without_the_option_nothing_is_added(w):
    assert w.go("o", "--stop-after-route") == 5
    assert "BLOCK" not in " ".join(w.routes[0]) and "blocks" not in w.res("o") and not (w.tmp / "o/ins/blocks").exists() and not w.tech
    args = (8, w.tmp / "kit", 0, 0, ["-e", "F=1"], "M1 M2")
    plain = H.route_env(*args, environ={})
    assert H.route_env(*args, environ={}, blocks=None) == plain and H.route_env(*args, environ={}, blocks=[{}]) == plain + ["-e", KEY]


@pytest.mark.parametrize("files, text", [
    (None, "is not a directory"),
    ({}, "has a row"),
    ({"block_M2.tsv": "# nothing\n"}, "has a row"),
    ({**GOOD, "block.tsv": "1 2 3 4\n"}, "blk2/block.tsv is not a block_M<n>.tsv"),
    ({**GOOD, "block_M2_notes.tsv": "1 2 3 4\n"}, "blk2/block_M2_notes.tsv is not a block_M<n>.tsv"),
    ({"block_M2.tsv": "1 2 3 4\n1 2 3\n"}, "block_M2.tsv:2 is not"),
    ({"block_M2.tsv": "x0 y0 x1 y1\n1 2 3 4\n"}, "block_M2.tsv:1 is not"),
    ({"block_M2.tsv": "1 2 3 4\n\n1e0 2 3 4\n"}, "block_M2.tsv:3 is not"),
    ({"block_M2.tsv": "1 2 3 4um\n"}, "block_M2.tsv:1 is not"),
    ({"block_M2.tsv": "1.2.3 2 3 4\n"}, "block_M2.tsv:1 is not"),
    ({"block_M2.tsv": "1 2 3 4 {open\n"}, "block_M2.tsv:1 is not"),
    ({"block_M10.tsv": "1 2 3 4\n"}, "block_M10.tsv: the technology has no routing layer M10"),
    ({"block_M2.tsv": "1 2 3 4\n1 2 1 4\n"}, "block_M2.tsv:2: the rect 1 2 1 4 has no area"),
    ({"block_M2.tsv": "1 4 3 2\n"}, "block_M2.tsv:1: the rect 1 4 3 2 has no area"),
    ({"block_M2.tsv": "1.0001 2 1.0004 4\n"}, "block_M2.tsv:1: the rect 1.0001 2 1.0004 4 has no area")])          # less than the database grid
def test_what_the_route_could_not_use_stops_before_any_container(w, files, text):
    d = w.tmp / "blk2"
    if files is not None:
        _folder(d, files)
    with pytest.raises(SystemExit) as e:
        w.go("o", "--stop-after-route", "--block-dir", d)
    assert text in str(e.value)
    assert not w.containers and not (w.tmp / "o").exists()


@pytest.mark.parametrize("lose, log", [("pass1", "ins/route.log"), ("pass2", "ins/pass2/route.log")])
def test_a_route_that_laid_fewer_rects_fails(w, lose, log):
    w.lose, w.markers = lose, MARKERS
    assert w.go("o", "--stop-after-route", "--release-pass", "--block-dir", w.blocks) == 4
    why = w.res("o")["why"]
    assert log in why and "block_M3.tsv:1" in why and "recorded block_M2.tsv:1 block_M3.tsv:2" in why
    assert len(w.routes) == (1 if lose == "pass1" else 2)


def test_the_release_pass_of_the_run_gets_the_blocks_too(w):
    w.markers = MARKERS
    assert w.go("o", "--stop-after-route", "--release-pass", "--block-dir", w.blocks) == 5
    assert [_env(c).count(KEY) for c in w.routes] == [1, 1] and w.res("o")["limits"]["release_pass"]["adopted"]


def _failed(w, *extra, grt=False):
    w.rc, w.grt = 1, grt
    assert w.go("first", *extra) == 3
    w.rc, w.grt = 0, False
    del w.routes[:]


@pytest.mark.parametrize("again", [False, True])
def test_a_resume_takes_the_recorded_blocks_by_itself(w, again):
    _failed(w, "--block-dir", w.blocks)
    extra = ["--block-dir", w.blocks] if again else []
    assert w.go("o", "--stop-after-route", "--resume-route-from", w.tmp / "first", *extra) == 5
    assert _env(w.routes[0]).count(KEY) == 1 and w.res("o")["blocks"] == w.res("first")["blocks"]
    assert (w.tmp / "o/ins/blocks/block_M3.tsv").read_bytes() == (w.blocks / "block_M3.tsv").read_bytes()


@pytest.mark.parametrize("spots, lose, rc", [(False, None, 5), (True, None, 5), (False, "ckpt", 4)])
def test_a_resume_at_the_detail_route_counts_the_rects_of_the_checkpoint(w, spots, lose, rc):
    (w.tmp / "spots.tsv").write_text("0 0 1 1\n2 2 3 3\n")
    _failed(w, "--block-dir", w.blocks, *(["--die-spots", w.tmp / "spots.tsv", "--die-spots-layers", "M1 M2 M3"] if spots else []), grt=True)
    w.spot_rects, w.lose = 6 if spots else 0, lose
    assert w.go("o", "--stop-after-route", "--resume-route-from", w.tmp / "first") == rc
    assert w.res("o")["resumed_stage"] == "detail_route"
    if rc == 4:
        assert "the checkpoint holds 2 temporary rect(s), recorded 3" in w.res("o")["why"]


BREAK = [("other", "differs from what the first run recorded"), ("gone", "block_M2.tsv is missing"), ("changed", "is not the recorded block file"), ("more", "did not record: block_M4.tsv")]


def _break(w, out, what):
    if what == "other":
        return ["--block-dir", _folder(w.tmp / "blk3", {"block_M2.tsv": GOOD["block_M2.tsv"]})]
    f = w.tmp / out / "ins/blocks/block_M2.tsv"
    if what == "gone":
        f.unlink()
    elif what == "changed":
        f.write_text("1 2 3 4\n")
    else:
        f.with_name("block_M4.tsv").write_text("1 2 3 4\n")
    return []


@pytest.mark.parametrize("what, text", BREAK)
def test_a_resume_with_other_or_missing_blocks_stops(w, what, text):
    _failed(w, "--block-dir", w.blocks)
    extra = _break(w, "first", what)
    with pytest.raises(SystemExit) as e:
        w.go("o", "--resume-route-from", w.tmp / "first", *extra)
    assert text in str(e.value) and "--resume-route-from" in str(e.value) and not w.routes and not (w.tmp / "o").exists()


def test_blocks_cannot_be_added_to_a_run_that_had_none(w):
    _failed(w)
    with pytest.raises(SystemExit, match="recorded \\(no blocks\\)"):
        w.go("o", "--resume-route-from", w.tmp / "first", "--block-dir", w.blocks)
    assert w.go("o", "--stop-after-route", "--resume-route-from", w.tmp / "first") == 5 and "BLOCK" not in " ".join(w.routes[0])


def _released(w, *extra):
    """a finished frozen run whose release pass is run on its own afterwards"""
    w.markers = MARKERS
    assert w.go("o", "--stop-after-route", *extra) == 5
    del w.routes[:]


@pytest.mark.parametrize("again", [False, True])
def test_release_only_takes_the_recorded_blocks_by_itself(w, again):
    _released(w, "--block-dir", w.blocks)
    assert w.go("o", "--release-only", *(["--block-dir", w.blocks] if again else [])) == 5
    assert len(w.routes) == 1 and _env(w.routes[0]).count(KEY) == 1
    info = json.loads((w.tmp / "o/RELEASE-ONLY.json").read_text())
    assert info["blocks"] == w.res("o")["blocks"] and info["blocks_not_laid"] == "" and info["release_pass"]["adopted"]


@pytest.mark.parametrize("what, text", BREAK)
def test_release_only_with_other_or_missing_blocks_stops(w, what, text):
    _released(w, "--block-dir", w.blocks)
    extra = _break(w, "o", what)
    with pytest.raises(SystemExit) as e:
        w.go("o", "--release-only", *extra)
    assert text in str(e.value) and "--release-only" in str(e.value) and not w.routes


def test_release_only_fails_when_the_second_route_laid_fewer_rects(w, capsys):
    _released(w, "--block-dir", w.blocks)
    w.lose = "pass2"
    assert w.go("o", "--release-only") == 4
    assert "OT_LIMIT block_dir: laid block_M2.tsv:0 block_M3.tsv:1" in capsys.readouterr().out
    assert "block_M3.tsv:1" in json.loads((w.tmp / "o/RELEASE-ONLY.json").read_text())["blocks_not_laid"]


def test_die_spots_and_blocks_together(w):
    spots = w.tmp / "spots.tsv"
    spots.write_text("0 0 1 1\n")
    _released(w, "--block-dir", w.blocks, "--die-spots", spots)
    assert w.go("o", "--release-only") == 5
    ev = _env(w.routes[0])
    assert KEY in ev and "OT_HEI_BLOCK_TSV=/out/spots.tsv" in ev and "OT_HEI_BLOCK_LAYERS=" + H.DIE_SPOT_LAYERS in ev
    assert w.res("o")["die_spots"]["rows"] == 1 and len(w.res("o")["blocks"]) == 2


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh not installed")
def test_the_route_tcl_lays_what_is_recorded(tmp_path):
    """the real Tcl of the route on the same files: its log lines are the ones that are compared"""
    r = ER.route_fragment(tmp_path, "set ::env(OT_HEI_BLOCK_DIR) @D\n", GOOD)
    assert r.returncode == 0, r.stderr
    got = H.read_block_dir(tmp_path / "blk")
    H.check_blocks(tmp_path / "blk", got, 1000, LAYERS)
    assert H.blocks_not_laid(H.block_record(got), r.stdout) == ""
    (tmp_path / "blk/block_M3.tsv").write_text("3 4 5 6\n")
    assert "laid block_M2.tsv:1 block_M3.tsv:2, recorded block_M2.tsv:1 block_M3.tsv:1" == H.blocks_not_laid(H.block_record(H.read_block_dir(tmp_path / "blk")), r.stdout)
    tcl = ER.ROUTE.read_text()
    assert 'puts "OT_HEI_ROUTE checkpoint block rects present: [llength $hei_ck_rows] of ' in tcl          # the line of a resumed detail route


def test_the_layers_come_from_the_database(monkeypatch):
    seen = []
    monkeypatch.setattr(H.subprocess, "run", lambda cmd, **k: (seen.append((cmd, Path(cmd[cmd.index("-v", cmd.index("-v") + 1) + 1].split(":")[0], "tech.tcl").read_text())),
                                                               types.SimpleNamespace(stdout="x\nOT_BLOCK_TECH 4000 M1 M2\n"))[1])
    assert H.block_tech(["-u", "1:1"], "img", "/b/6_final.odb") == (4000, ["M1", "M2"])
    cmd, tcl = seen[0]
    assert "/b/6_final.odb:/in.odb:ro" in cmd and "getDbUnitsPerMicron" in tcl and '"ROUTING"' in tcl
    monkeypatch.setattr(H.subprocess, "run", lambda cmd, **k: types.SimpleNamespace(stdout="error\n"))
    with pytest.raises(SystemExit, match="could not be read"):
        H.block_tech([], "img", "/b/6_final.odb")
