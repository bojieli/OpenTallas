"""PV-ELASTIC 12-06: latency-insensitive P.V bank front (define OT_KV_PV_ELASTIC).
(1) with the define OFF the pair control tile and the V port are token for token the files before the change (the
    elastic blocks removed, comments and white space ignored): closed kits and binds are untouched;
(2) the V port with the define ON still passes its lock-step bench against the closed r6 module (old outputs unchanged);
(3) unit bench of qkd_pv_el_front: independent delays on both V lanes and both E lanes up to DEPTH - 2 PASS for both
    bank kinds (first half PA / PB) and for a deep front (DEPTH 128, delay 126); negative controls FAIL: delay beyond
    DEPTH (overflow fault), order rule off (MUT 2), E not joined (MUT 3), E valid one edge after its word.
The column lock-step bench (real control tile, V ports, bank tiles and join; Verilator) is
rtl/test/kv_pv_elastic_1206/sweep.sh and is not run here (minutes)."""
import hashlib
import re
import shutil
import subprocess
from pathlib import Path

import pytest

R = Path(__file__).resolve().parents[3]
CTL = R / "rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv"
VPORT = R / "rtl/qwen_sys/kv_bootage_20261019/qkd_pv16_vport_b.sv"
FRONT = R / "rtl/qwen_sys/kv_pv_elastic_20261206/qkd_pv_el_front.sv"
TBF = R / "rtl/test/kv_pv_elastic_1206/tb_kvpe_front.sv"
VB = [R / "rtl/test/kv_bootage_1019/tb_kvba_vport.sv", R / "rtl/qwen_sys/static_kv_20261014/qkd_pv16_vport.sv", VPORT]
# sha256 of tokens() of the two files at main ea1fc32862e (before PV-ELASTIC)
OLD = {CTL: "a8b7aea0352b7439d84ae7d9d3d1e0f8daa23ed2f2de6479ea2dcaeabb14c867", VPORT: "b3a31067e6a5d9dcfed39698698f407ad53d4500588bf262843631ee881a92d2"}
have = pytest.mark.skipif(not (CTL.is_file() and VPORT.is_file()), reason="RTL missing (sparse tree)")
sim = pytest.mark.skipif(shutil.which("iverilog") is None or not (FRONT.is_file() and TBF.is_file()),
                         reason="iverilog or the bench sources missing (sparse tree)")


def define_off(text):
    """The text a preprocessor keeps with OT_KV_PV_ELASTIC undefined (the blocks are not nested)."""
    out, state = [], None                      # None outside, "if" inside the elastic part, "else" inside the old part
    for line in text.splitlines():
        s = line.strip()
        if state is None and s == "`ifdef OT_KV_PV_ELASTIC":
            state = "if"
        elif state == "if" and s == "`else":
            state = "else"
        elif state in ("if", "else") and s == "`endif":
            state = None
        elif state != "if":
            out.append(line)
    assert state is None
    return "\n".join(out).replace("`define OT_PVW_WG 8", "").replace("`OT_PVW_WG'", "8'")


def tokens(text):
    return hashlib.sha256(re.sub(r"\s+", "", re.sub(r"//[^\n]*", "", text)).encode()).hexdigest()


@have
@pytest.mark.parametrize("f", [CTL, VPORT], ids=["ctl_tbf", "vport_b"])
def test_define_off_is_the_old_file(f):
    assert "OT_KV_PV_ELASTIC" in f.read_text()
    assert tokens(define_off(f.read_text())) == OLD[f]


@pytest.mark.skipif(shutil.which("iverilog") is None or not all(f.is_file() for f in VB), reason="iverilog or sources missing")
def test_vport_lockstep_with_define(tmp_path):
    out = tmp_path / "t.vvp"
    subprocess.run(["iverilog", "-g2012", "-DOT_KV_PV_ELASTIC", "-Ptb_kvba_vport.NCYC=800", "-o", str(out), *map(str, VB)],
                   check=True, capture_output=True)
    assert "KVBA_VPORT PASS" in subprocess.run(["vvp", str(out)], check=True, capture_output=True, text=True, cwd=tmp_path,
                                               timeout=300).stdout


def front(tmp_path, **p):
    out = tmp_path / "f.vvp"
    subprocess.run(["iverilog", "-g2012", "-s", "tb", *[f"-Ptb.{k}={v}" for k, v in p.items()], "-o", str(out), str(TBF), str(FRONT)],
                   check=True, capture_output=True)
    return subprocess.run(["vvp", str(out)], check=True, capture_output=True, text=True, cwd=tmp_path, timeout=300).stdout


@sim
@pytest.mark.parametrize("p", [dict(), dict(HI=1), dict(DV0=6), dict(DV1=6), dict(DE0=6), dict(DE1=6), dict(HI=1, DV0=6, DE1=3),
                               dict(HI=1, DV1=5, DE0=6), dict(DV0=3, DV1=1, DE0=6, DE1=2), dict(DV0=6, DV1=6, DE0=6, DE1=6),
                               dict(DEPTH=16, DV1=14, DE0=9), dict(DEPTH=128, HI=1, DV0=126, DE1=74),
                               dict(DEPTH=128, DV1=74, DE0=126, NB=9, LASTN=16),
                               dict(EDEPTH=128, VLATE=120, DV0=3, DE1=5), dict(EDEPTH=128, HI=1, VLATE=126, DV1=6),
                               dict(EDEPTH=256, VLATE=250, NB=20)])
def test_front_skew_pass(tmp_path, p):
    assert "PASS" in front(tmp_path, **p)


@sim
@pytest.mark.parametrize("p", [dict(DV0=9), dict(DE1=12), dict(DEPTH=16, DE1=40), dict(MUT=2, HI=1, DV1=5), dict(MUT=3, DE0=2),
                               dict(MUT=3, DV1=3), dict(MUT=4), dict(ETL=1), dict(VLATE=40), dict(EDEPTH=16, VLATE=120)])
def test_front_negative_controls_fail(tmp_path, p):
    assert "FAIL" in front(tmp_path, **p)


ETAG = [R / "rtl/test/kv_pv_elastic_1206/tb_kvpe_etag.sv", R / "rtl/qwen_sys/kv_pv_elastic_20261206/qkd_pv_el_etag.sv"]


@pytest.mark.skipif(shutil.which("iverilog") is None or not all(f.is_file() for f in ETAG), reason="iverilog or sources missing")
@pytest.mark.parametrize("mut,want", [(0, "PASS"), (1, "FAIL"), (2, "FAIL")])
def test_etag_cell(tmp_path, mut, want):
    out = tmp_path / "e.vvp"
    subprocess.run(["iverilog", "-g2012", "-s", "tb", f"-Ptb.MUT={mut}", "-o", str(out), *map(str, ETAG)], check=True, capture_output=True)
    assert "KVPE_ETAG" in (r := subprocess.run(["vvp", str(out)], check=True, capture_output=True, text=True, timeout=300).stdout) and want in r


def test_lanes_generator(tmp_path):
    import importlib.util
    import json
    spec = importlib.util.spec_from_file_location("kvpe_lanes", Path(__file__).with_name("kvpe_lanes.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    t = {b: {f"x_pv_{s}_{i:03d}.s0": {"v_skew": [i % 75, -5 if i == 7 else 1], "e_late": [14 + i % 116, 129]} for s in "NS" for i in range(256)}
         for b in ("m4",)}
    (tmp_path / "b.json").write_text(json.dumps(t))
    m.main(tmp_path / "b.json", tmp_path / "o")
    rows = [list(map(int, x.split())) for x in (tmp_path / "o/lanes_m4_N_r4.txt").read_text().splitlines()]
    assert len(rows) == 32 and all(len(r) == 48 for r in rows)
    assert rows[0][2 * 4] == 80 and rows[0][2 * 4 + 1] == 79 and rows[0][16 + 2 * 4] == 94 and rows[0][16 + 2 * 4 + 1] == 209   # bank 0 -> slot 4
    assert rows[0][2 * 3 + 1] == 85                                                                             # bank 7 (5 late) -> slot 3


TJ = [R / "rtl/test/kv_pv_elastic_1206/tb_kvpe_tagjoin.sv", R / "rtl/qwen_sys/kv_pv_elastic_20261206/qkd_pv_el_tagjoin.sv", FRONT]


def tagjoin(tmp_path, **p):
    out = tmp_path / "j.vvp"
    subprocess.run(["iverilog", "-g2012", "-s", "tb", *[f"-Ptb.{k}={v}" for k, v in p.items()], "-o", str(out), *map(str, TJ)],
                   check=True, capture_output=True)
    return subprocess.run(["vvp", str(out)], check=True, capture_output=True, text=True, timeout=300).stdout


@pytest.mark.skipif(shutil.which("iverilog") is None or not all(f.is_file() for f in TJ), reason="iverilog or sources missing")
def test_split_piece_valid_join(tmp_path):
    """A piece on two sub-routes: equal depth PASS; unequal depth must FAULT (fail closed); and the negative control of
    the join itself: without its bad output the same unequal depths give torn words and NO fault."""
    for da, db in ((0, 0), (3, 3), (17, 17)):
        assert " NOFAULT PASS" in tagjoin(tmp_path, DA=da, DB=db)
    for da, db in ((3, 4), (4, 3), (0, 9), (12, 2)):
        r = tagjoin(tmp_path, DA=da, DB=db)
        assert " FAULT " in r and r.strip().splitlines()[0].endswith("FAIL")
    r = tagjoin(tmp_path, DA=3, DB=5, NOJOIN=1)
    assert " NOFAULT " in r and "torn=0 " not in r
