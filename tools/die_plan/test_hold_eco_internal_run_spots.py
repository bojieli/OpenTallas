"""--resume-route-from keeps the die spots of the first run: the resumed route avoids them without being told again, and stops when the list is gone"""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

import hold_eco_internal_run as H
from test_hold_eco_internal_run_blocks import _env, _failed, w  # noqa: F401  (w: the run with every container stubbed)

TSV = "OT_HEI_BLOCK_TSV=/out/spots.tsv"
LAY = "OT_HEI_BLOCK_LAYERS=M8 M9"


def _spots(w, name="spots.tsv", text="0 0 1 1\n2 2 3 3\n"):
    (w.tmp / name).write_text(text)
    return ["--die-spots", w.tmp / name, "--die-spots-layers", "M8 M9"]


@pytest.mark.parametrize("again", [False, True])
def test_a_resume_takes_the_recorded_spots_by_itself(w, again):
    _failed(w, *_spots(w))
    if not again:
        (w.tmp / "spots.tsv").unlink()                      # the caller's file isn't needed any more
    assert w.go("o", "--stop-after-route", "--resume-route-from", w.tmp / "first", *(_spots(w) if again else [])) == 5
    assert TSV in _env(w.routes[0]) and LAY in _env(w.routes[0])
    assert (w.tmp / "o/ins/spots.tsv").read_text() == "0 0 1 1\n2 2 3 3\n"
    rec = w.res("o")["die_spots"]
    assert rec == w.res("first")["die_spots"] and rec["rows"] == 2 and rec["sha256"] == H.file_sha256(w.tmp / "o/ins/spots.tsv")


def test_a_resume_of_a_resume_and_its_release_pass_keep_them_too(w):
    _failed(w, *_spots(w))
    w.rc = 1
    assert w.go("second", "--resume-route-from", w.tmp / "first") == 3
    w.rc = 0
    del w.routes[:]
    assert w.go("o", "--stop-after-route", "--release-pass", "--resume-route-from", w.tmp / "second") == 5
    assert w.routes and all(TSV in _env(c) and LAY in _env(c) for c in w.routes)


def test_a_record_without_a_sha_from_an_older_tool_is_taken(w):
    _failed(w, *_spots(w))
    f = w.tmp / "first/RESULT.json"
    r = json.loads(f.read_text())
    del r["die_spots"]["sha256"]
    f.write_text(json.dumps(r))
    assert w.go("o", "--stop-after-route", "--resume-route-from", w.tmp / "first") == 5 and TSV in _env(w.routes[0])


@pytest.mark.parametrize("what, text", [("gone", "had die spots, but"), ("changed", "is not the recorded spot list"), ("other", "differs from the first run's"),
                                        ("layers", "differs from the first run's")])
def test_a_resume_with_other_or_missing_spots_stops(w, what, text):
    _failed(w, *_spots(w))
    kept, extra = w.tmp / "first/ins/spots.tsv", []
    if what == "gone":
        kept.unlink()
    elif what == "changed":
        kept.write_text("0 0 1 1\n")
    elif what == "other":
        extra = _spots(w, "b.tsv", "5 5 6 6\n")
    else:
        extra = _spots(w)[:2] + ["--die-spots-layers", "M9"]
    with pytest.raises(SystemExit) as e:
        w.go("o", "--resume-route-from", w.tmp / "first", *extra)
    assert text in str(e.value) and "--resume-route-from" in str(e.value) and not w.routes and not (w.tmp / "o").exists()


def test_spots_cannot_be_added_to_a_run_that_had_none(w):
    _failed(w)
    with pytest.raises(SystemExit, match="the first run had none"):
        w.go("o", "--resume-route-from", w.tmp / "first", *_spots(w))
    assert w.go("o", "--stop-after-route", "--resume-route-from", w.tmp / "first") == 5 and "BLOCK" not in " ".join(w.routes[0])


def test_a_missing_list_stops_before_any_container(w):
    with pytest.raises(SystemExit, match="--die-spots: .* is missing"):
        w.go("o", "--die-spots", w.tmp / "nothere.tsv")
    assert not w.containers and not (w.tmp / "o").exists()


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")
@pytest.mark.parametrize("env, out", [(None, "none"), ("", "none"), ("x.tsv", "stop"), ("a.tsv", "read")])
def test_the_route_tcl_stops_when_the_named_list_is_missing(tmp_path, env, out):
    src = (Path(H.__file__).parent / "post_route_drv/hold_eco_internal_route.tcl").read_text()
    a = src.index("set hei_blocks {}")
    head = src[a:src.index("set hei_bl [", a)] + "puts read\n} else { puts none }\n"
    (tmp_path / "a.tsv").write_text("0 0 1 1\n")
    (tmp_path / "t.tcl").write_text(("" if env is None else "set ::env(OT_HEI_BLOCK_TSV) {%s}\n" % (tmp_path / env if env else "")) + "if {[catch {\n" + head + "} m]} { puts \"stop $m\" }\n")
    r = subprocess.run(["tclsh", str(tmp_path / "t.tcl")], capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
    assert r.stdout.split()[0] == out, r.stdout + r.stderr
    assert out != "stop" or "x.tsv is missing" in r.stdout
