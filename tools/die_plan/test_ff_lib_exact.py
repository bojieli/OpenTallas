import gzip
import hashlib
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ff_lib_exact as F  # noqa: E402

S = lambda b: hashlib.sha256(b).hexdigest()
OLD, NEW, TT = b"library(old){}", b"library(exact){}", b"library(tt){}"


def kit(tmp_path, ff=OLD, tt=TT, m="core_a"):
    k = tmp_path / "kit" / "macros"
    k.mkdir(parents=True)
    (k / f"{m}_ff.lib").write_bytes(ff)
    (k / f"{m}_tt.lib").write_bytes(tt)
    lib = tmp_path / "lib"
    lib.mkdir()
    (lib / (S(NEW)[:12] + ".lib.gz")).write_bytes(gzip.compress(NEW))
    return k.parent, lib


def row(new=S(NEW), tt=S(TT), m="core_a"):
    return [dict(module=m, old=S(OLD), tt=tt, new=new)]


def test_swaps_stale_and_leaves_hard_link_source(tmp_path):
    k, lib = kit(tmp_path)
    os.link(k / "macros/core_a_ff.lib", tmp_path / "source.lib")
    out = F.apply(k, row(), lib)
    assert [r["state"] for r in out] == ["SWAPPED"]
    assert (k / "macros/core_a_ff.lib").read_bytes() == NEW
    assert (tmp_path / "source.lib").read_bytes() == OLD
    assert [r["state"] for r in F.apply(k, row(), lib)] == ["EXACT"]


def test_dry_run_and_tt_mismatch_never_swap(tmp_path):
    k, lib = kit(tmp_path)
    assert F.apply(k, row(), lib, dry=True)[0]["state"] == "SWAPPED"
    assert (k / "macros/core_a_ff.lib").read_bytes() == OLD
    assert F.apply(k, row(tt=S(b"other")), lib)[0]["state"] == "STALE_NO_EXACT"
    assert F.apply(k, row(new="-", tt="-"), lib)[0]["state"] == "STALE_NO_EXACT"
    assert (k / "macros/core_a_ff.lib").read_bytes() == OLD


def test_other_version_not_judged(tmp_path):
    k, lib = kit(tmp_path, ff=b"library(newer){}")
    assert F.apply(k, row(), lib) == []


def test_shipped_table_libs_match():
    rows = F.load_table()
    assert any(r["module"] == "ot_s81_kp4_dchn" and r["new"].startswith("8bc587a4f5b9") for r in rows)
    for r in rows:
        if r["new"] != "-":
            data = gzip.decompress((F.HERE / (r["new"][:12] + ".lib.gz")).read_bytes())
            assert S(data) == r["new"], r["module"]


def test_lib_integ_1205_rows_are_exact_corner_libs():
    """LIB-INTEG 12-05: the rows added for the 25 C / 0.70 V (or non-FF-data) libs name regens at 0 C / 0.77 V from the signed ODB + SPEF"""
    import re
    added = {"ot_v41_rom_elem_q_qxpq_w10_gb_hw", "dsdv_bksel_q", "qfd_dv_s8_station_tail1_h15_n9_s10", "qfd_dv_s8_station_tail1_h16_n9_s10",
             "s81p_slice_station__t51_ot_s81_station_t51_native_e", "sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9",
             "sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b"}
    seen = set()
    for r in F.load_table():
        if r["module"] in added and r["new"] != "-":
            text = gzip.decompress((F.HERE / (r["new"][:12] + ".lib.gz")).read_bytes()).decode()
            assert re.search(r"nom_voltage\s*:\s*0\.77\s*;", text) and re.search(r"nom_temperature\s*:\s*0\.0\s*;", text), r["module"]
            seen.add(r["module"])
    assert seen == added
