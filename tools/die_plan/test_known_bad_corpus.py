"""Known-bad database corpus (REVIEW-R22 1.4): one real OpenDB per defect, run through the real container path of each short check.
Every defect must FAIL, the clean database must pass, a half-routed one must be NOT RUN.  At the release gate (OT_RELEASE_GATE=1)
a missing container is a FAILURE, not a skip.  Other checks add their cases here.
    python3 -m pytest -q tools/die_plan/test_known_bad_corpus.py"""
import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
IMAGE = os.environ.get("ORFS_IMAGE", "openroad/orfs:latest")
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
DEFECTS = ("pin_pin", "wire_on_block_pin", "wire_on_macro_pin", "wire_on_cell_pin", "wire_wire", "strap_on_macro_pin")


def have_docker():
    return bool(shutil.which("docker")) and subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True).returncode == 0


def run(work, *args, **env):
    e = [x for k, v in env.items() for x in ("-e", "%s=%s" % (k, v))]
    return subprocess.run(["docker", "run", "--rm", "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/w" % work] + e +
                          [IMAGE, OPENROAD, "-no_init", "-python", "-exit"] + list(args), capture_output=True, text=True, timeout=900)


@pytest.fixture(scope="module")
def corpus(tmp_path_factory):
    if not have_docker():
        if os.environ.get("OT_RELEASE_GATE") == "1":
            pytest.fail("release gate: no docker / ORFS image: the corpus did NOT RUN")
        pytest.skip("needs docker and the ORFS image")
    w = tmp_path_factory.mktemp("kb")
    for f, src in (("gen.py", HERE / "known_bad_gen.py"), ("odb_short_scan.py", HERE / "odb_short_scan.py"),
                   ("short_scan.py", HERE.parent / "physloop" / "actions" / "short_scan.py")):
        shutil.copyfile(src, w / f)
    p = run(w, "/w/gen.py")
    assert "CORPUS built" in p.stdout, p.stdout[-3000:] + p.stderr[-2000:]
    return w


def record_scan(w, case):
    p = run(w, "/w/odb_short_scan.py", OT_SHORT_SCAN_ARGS="/w/%s.odb --out /w/%s.json --min-wired-frac 0.5 --fail-exit" % (case, case))
    rep = json.loads((w / (case + ".json")).read_text()) if (w / (case + ".json")).exists() else None
    return p, rep


@pytest.mark.parametrize("case", DEFECTS)
def test_record_scan_fails_each_defect(corpus, case):
    p, rep = record_scan(corpus, case)
    assert p.returncode != 0 and rep and rep["shorts"] >= 1, (case, p.stdout[-2000:])
    assert "ODB_SHORT_SCAN LOADED" in p.stdout


def test_record_scan_passes_the_clean_database_and_says_what_it_loaded(corpus):
    p, rep = record_scan(corpus, "clean")
    assert p.returncode == 0 and rep["shorts"] == 0, p.stdout[-2000:]
    s = rep["stats"]
    assert s["block_pin_shapes"] and s["macro_pin_shapes"] and s["cell_pin_shapes"] and s["wired"] == 4


def test_wire_over_a_macro_obstruction_is_reported_and_own_pin_access_is_not(corpus):
    p, rep = record_scan(corpus, "wire_over_macro_obs")
    assert p.returncode == 1 and rep["shorts"] == 0 and rep["macro_overlaps"] >= 1, p.stdout[-2000:]
    _p, clean = record_scan(corpus, "clean")              # its wire ends on its own pin under the same blanket obstruction
    assert clean["macro_overlaps"] == 0 and clean["macro_pin_cover"] >= 1 and clean["stats"]["macro_obs_shapes"] == 1


def test_a_connection_that_ends_on_a_block_which_is_not_pin_metal_is_open(corpus):
    p, rep = record_scan(corpus, "open_on_blanket_pin")
    assert p.returncode == 1 and rep["stats"]["macro_pin_landing"]["open_on_suspect"] == 1, p.stdout[-2000:]
    _p, clean = record_scan(corpus, "clean")
    assert clean["stats"]["macro_pin_landing"] == dict(rule=2, checked=1, open_on_suspect=0, first=[], macro_masters=1, suspect_masters=1,
                                                       macro_connections=2)


def test_the_landing_check_holds_on_a_mirrored_macro(corpus):
    _p, ok = record_scan(corpus, "mirrored_clean")
    assert ok["shorts"] == 0 and ok["stats"]["macro_pin_landing"]["checked"] == 1 and ok["stats"]["macro_pin_landing"]["open_on_suspect"] == 0
    p, bad = record_scan(corpus, "mirrored_open_on_blanket_pin")
    assert p.returncode == 1 and bad["stats"]["macro_pin_landing"]["open_on_suspect"] == 1, p.stdout[-2000:]


def test_two_exchanged_macro_pin_nets_fail(corpus):
    p, rep = record_scan(corpus, "net_swap")
    assert p.returncode == 1 and rep["shorts"] >= 1, p.stdout[-2000:]


def test_signal_metal_inside_a_die_pad_fails_whatever_the_kit_script_says(corpus):
    for case, want in (("wire_in_die_pad", True), ("clean", False)):
        p = run(corpus, "/w/odb_short_scan.py", OT_SHORT_SCAN_ARGS="/w/%s.odb --out /w/%s.pads.json --die-pads --fail-exit" % (case, case))
        dp = json.loads((corpus / (case + ".pads.json")).read_text())["stats"]["die_pads"]
        assert dp["tap_pads"] and dp["pg_pads"] and bool(dp["tap_hits"]) is want, (case, dp, p.stdout[-1500:])
        assert (p.returncode == 1) is want, p.stdout[-1500:]


def test_the_tap_nets_own_metal_is_excluded_and_counted(corpus):
    p = run(corpus, "/w/odb_short_scan.py", OT_SHORT_SCAN_ARGS="/w/own_wire_in_die_pad.odb --out /w/own.json --die-pads")
    dp = json.loads((corpus / "own.json").read_text())["stats"]["die_pads"]
    assert dp["tap_hits"] == 0 and dp["own_net_excluded"] >= 1 and dp["shapes_checked"] >= 1, (dp, p.stdout[-1500:])


def test_half_routed_is_not_a_pass(corpus):
    p, _rep = record_scan(corpus, "half_routed")
    assert p.returncode == 3 and "UNROUTED" in p.stdout, p.stdout[-2000:]


@pytest.mark.parametrize("case", DEFECTS + ("clean",))
def test_physloop_scan_agrees(corpus, case):
    p = run(corpus, "/w/short_scan.py", SS_DB="/w/%s.odb" % case, SS_OUT="/w/%s.ss.json" % case)
    rep = json.loads((corpus / (case + ".ss.json")).read_text())
    assert (p.returncode == 1 and rep["shorts"] >= 1) if case in DEFECTS else (p.returncode == 0 and rep["shorts"] == 0), (case, p.stdout[-1500:])
