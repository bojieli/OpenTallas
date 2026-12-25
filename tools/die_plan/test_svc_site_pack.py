"""Private S81 svc_hi single-height legalizer and generated pre-DPL chain."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).parent
import gen_phys


def test_scope_and_order(tmp_path, monkeypatch):
    cfg = tmp_path / "config.mk"
    original = "export PRE_DETAIL_PLACE_TCL = /work/existing_chain.tcl\n"
    cfg.write_text(original)
    monkeypatch.delenv("OT_S81_SVC_SITE_PACK", raising=False)
    gen_phys.install_svc_site_pack(tmp_path, "s81", "svc_hi_dsdv_svc_rs__t4")
    monkeypatch.setenv("OT_S81_SVC_SITE_PACK", "1")
    gen_phys.install_svc_site_pack(tmp_path, "other", "svc_hi_dsdv_svc_rs__t4")
    gen_phys.install_svc_site_pack(tmp_path, "s81", "svc_lo_dsdv_svc_rs__t3")
    assert cfg.read_text() == original and set(tmp_path.iterdir()) == {cfg}
    for _ in range(2):
        gen_phys.install_svc_site_pack(tmp_path, "s81", "svc_hi_dsdv_svc_rs__t4")
    assert cfg.read_text().splitlines() == [
        "export PRE_DETAIL_PLACE_TCL = /work/svc_pre_dpl_chain.tcl",
        "export OT_S81_SVC_SITE_PACK = 1",
    ]
    assert (tmp_path / "svc_pre_dpl_chain.tcl").read_text().splitlines()[-2:] == [
        "source /work/existing_chain.tcl", "source /work/svc_site_pack.tcl",
    ]
    for name in ("svc_site_pack.cpp", "svc_site_pack.tcl"):
        assert (tmp_path / name).read_bytes() == (HERE / name).read_bytes()


def test_write_type_kit(tmp_path, monkeypatch):
    from schema import Plan

    name = "svc_hi_site_pack_example"
    raw = json.loads((HERE / "examples" / "tiny_plan.json").read_text().replace('"mid"', json.dumps(name)))
    raw["die"]["name"] = "s81"
    monkeypatch.setenv("OT_S81_SVC_SITE_PACK", "1")
    kit = gen_phys.write_type_kit(Plan(raw), name, tmp_path, [])
    cfg = (kit / "config.mk").read_text()
    assert "export OT_S81_SVC_SITE_PACK = 1" in cfg
    assert cfg.count("export PRE_DETAIL_PLACE_TCL = ") == 1
    sources = (kit / "svc_pre_dpl_chain.tcl").read_text().splitlines()
    assert sources[-2:] == ["source /work/face_flops_release.tcl", "source /work/svc_site_pack.tcl"]
    assert "ot_loop_strip preplace" in (kit / "face_flops_release.tcl").read_text()


@pytest.fixture(scope="module")
def binary(tmp_path_factory):
    if not shutil.which("g++"):
        pytest.skip("needs the C++17 compiler used in the ORFS image")
    path = tmp_path_factory.mktemp("svc-site-pack") / "pack"
    subprocess.run(["g++", "-std=c++17", "-O2", str(HERE / "svc_site_pack.cpp"), "-o", str(path)], check=True)
    return path


def pack(binary, tmp_path, records):
    inp, output = tmp_path / "input", tmp_path / "output"
    inp.write_text(records)
    result = subprocess.run([binary, inp, output], capture_output=True, text=True)
    return result, output.read_text().splitlines()


def test_priorities_split_rows_obstacles_and_orientations(binary, tmp_path):
    result, seats = pack(binary, tmp_path, """R 0 0 2 5 4 R0
R 16 0 2 3 4 R0
R 0 4 2 5 4 MX
F 3 0 5 4
C 0 0 2 4 100001
C 0 0 2 4 0
C 9 0 4 4 3
C 16 0 6 4 2
""")
    assert result.returncode == 0, result.stderr
    assert seats == ["1 0 0 R0", "3 16 0 R0", "2 6 0 R0", "0 0 4 MX"]


@pytest.mark.parametrize("records,reason", [
    ("R 0 0 2 4 4 R0\nR 6 0 2 3 4 R0\n", "overlapping row segments"),
    ("R 0 0 2 4 4 R0\nR 0 3 2 4 4 MX\n", "mixed row lattice"),
    ("R 0 0 2 4 4 R0\nC 0 0 2 8 0\n", "unsupported cell geometry"),
    ("R 0 0 2 4 4 R0\nF 0 0 8 4\nC 0 0 2 4 0\n", "out of legal sites"),
])
def test_unsupported_or_exhausted_geometry(binary, tmp_path, records, reason):
    result, _ = pack(binary, tmp_path, records)
    assert result.returncode and reason in result.stderr
