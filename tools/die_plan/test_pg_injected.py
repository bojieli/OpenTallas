"""R25(5): the PG check covers every supply rectangle and VDDPHY: injected disconnects on a real database, through the real
container path.  At the release gate (OT_RELEASE_GATE=1) a missing container is a failure, not a skip."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pg_connectivity as P  # noqa: E402

IMAGE = os.environ.get("ORFS_IMAGE", "openroad/orfs:latest")
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"


@pytest.fixture(scope="module")
def results(tmp_path_factory):
    if not shutil.which("docker") or subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True).returncode:
        if os.environ.get("OT_RELEASE_GATE") == "1":
            pytest.fail("release gate: no docker / ORFS image: the PG corpus did NOT RUN")
        pytest.skip("needs docker and the ORFS image")
    w = tmp_path_factory.mktemp("pg")
    shutil.copyfile(HERE / "pg_bad_gen.py", w / "gen.py")
    user = "%d:%d" % (os.getuid(), os.getgid())
    p = subprocess.run(["docker", "run", "--rm", "-u", user, "-v", "%s:/w" % w, IMAGE, OPENROAD, "-no_init", "-python", "-exit", "/w/gen.py"],
                       capture_output=True, text=True, timeout=900)
    assert "PGBAD built" in p.stdout, p.stdout[-3000:] + p.stderr[-2000:]
    return {c: P.run(w / (c + ".odb"), w / ("out_" + c), IMAGE, OPENROAD, docker="docker") for c in ("good", "vddphy_cut", "vdd_piece_cut", "phy_pin_on_vdd")}


def test_good_database_counts_every_rectangle_and_vddphy(results):
    c = results["good"]["pin_coverage"]
    assert c["checked"] and set(c["nets"]) == {"VDD", "VSS", "VDDPHY"}, results["good"]
    assert c["nets"]["VDD"]["pin_rects"] == 2 and c["nets"]["VDDPHY"]["pin_rects"] == 1
    assert c["unreached_pieces"] == 0 and c["untouched_pins"] == 0 and c["miswired_count"] == 0


def test_disconnected_vddphy_blocks(results):
    r = results["vddphy_cut"]
    assert r["pin_coverage"]["nets"]["VDDPHY"]["untouched"] == 1, r["pin_coverage"]
    assert P.check_of(r)["verdict"] != "PASS", json.dumps(r)[:1500]


def test_one_unreached_piece_of_a_two_piece_pin_is_counted(results):
    c = results["vdd_piece_cut"]["pin_coverage"]
    assert c["nets"]["VDD"]["partial_pins"] == 1 and c["unreached_pieces"] == 1, c


def test_phy_pin_wired_to_the_core_supply_is_named(results):
    c = results["phy_pin_on_vdd"]["pin_coverage"]
    assert c["miswired_count"] == 1 and c["miswired"][0]["pin"] == "VDDPHY" and c["miswired"][0]["net"] == "VDD", c


def test_missing_map_is_not_covered(tmp_path):
    assert P.pin_coverage(tmp_path / "fast.json") == dict(checked=False)
