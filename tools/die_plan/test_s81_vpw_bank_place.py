"""FIX-S81-VPW 11-17: s81_vpw_bank.tcl on a mock ODB in tclsh (no OpenROAD).
(1) a block with no VP SRAMs and no VPW FFs (col types) is skipped with a no-op clock record;
(2) banks ~420 um apart (S81 leaf t10/t74): FFs go FIRM next to the nearest bank, not >100 um away at the centroid."""
import shutil
import subprocess
from pathlib import Path

import pytest

TCL = Path(__file__).with_name("s81_vpw_bank.tcl")

MOCK = r'''
namespace eval ord {}
proc ord::get_db_block {} {return blk}
proc ord::get_db_tech {} {return tech}
proc tech {m} {return 1000}
proc obj {name body} {proc $name {m args} "switch -- \$m {$body default {error \"\$m\"}}"}
set ::placed {}
obj core {xMin {return 0} yMin {return 0} xMax {return 1000000} yMax {return 1000000}}
obj site {getWidth {return 54} getHeight {return 2700}}
obj sram {isBlock {return 1} getName {return SRAM} getWidth {return 10000} getHeight {return 10000}}
obj dff {isBlock {return 0} getName {return DFFHQNx1} getWidth {return 1000} getHeight {return 2700}}
proc mkbox {n x0 y0 x1 y1} {obj $n "xMin {return $x0} yMin {return $y0} xMax {return $x1} yMax {return $y1}"}
proc mkinst {n name master bx st} {
  obj $n "getMaster {return $master} getName {return {$name}} getBBox {return $bx} getPlacementStatus {return $st}
          setPlacementStatus {} setOrient {} setLocation {lappend ::placed \[list {$name} {*}\$args\]}"
}
set ::insts {}; set ::rows {}
proc mkrows {y0 y1} {
  for {set y $y0; set k 0} {$y < $y1} {incr y 2700; incr k} {
    mkbox rb$k 0 $y 1000000 [expr {$y+2700}]
    obj row$k "getOrigin {return {0 $y}} getSite {return site} getBBox {return rb$k} getOrient {return R0}"
    lappend ::rows row$k
  }
}
mkbox tb 500000 500000 500100 500100
obj bt0 {getName {return clk_t1} getBBox {return tb}}
proc blk {m} {
  switch -- $m {getCoreArea {return core} getInsts {return $::insts} getBlockages {return {}}
                getRows {return $::rows} getBTerms {return bt0}}
}
rename open _open
proc open {p args} {_open [string map [list /work $::env(VB_DIR)] $p] {*}$args}
'''

FAR = r'''
mkbox b0box 0 0 10000 10000
mkbox b1box 0 420000 10000 430000
mkinst b0 u_bound.u_u_lf4_u_vp_u_b0 sram b0box FIRM
mkinst b1 u_bound.u_u_lf4_u_vp_u_b1 sram b1box FIRM
lappend ::insts b0 b1
for {set i 0} {$i < 6} {incr i} {
  mkbox fb$i 0 0 0 0
  mkinst f$i "u_bound.u_u_lf4_u_vp_g_wr1_u_w.wa0\[$i\]\$_DFF_P_" dff fb$i PLACED
  lappend ::insts f$i
}
mkrows 0 480000
'''


def _run(tmp_path, body, env=None):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    src = MOCK + body + f"\nsource {TCL}\nputs \"PLACED [llength $::placed] $::placed\"\n"
    src = "if {[catch {\n" + src + "\n} e]} {puts stderr $e; exit 1}\n"
    r = subprocess.run(["tclsh"], input=src, text=True, capture_output=True, env={"VB_DIR": str(tmp_path), **(env or {})})
    return r


def test_block_without_vp_macros_is_skipped(tmp_path):
    r = _run(tmp_path, "mkrows 0 27000\n")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "OT_VPW_BANK SKIP" in r.stdout and "PLACED 0" in r.stdout
    clk = (tmp_path / "vpw_bank_clock.tcl").read_text()
    assert "OT_TAP_GROUP" not in clk


def test_far_banks_place_at_nearest_bank(tmp_path):
    r = _run(tmp_path, FAR)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "PLACED 6" in r.stdout and "WARN" not in r.stdout, r.stdout
    rows = [ln.split("\t") for ln in (tmp_path / "vpw_bank_sites.tsv").read_text().splitlines()[1:]]
    assert len(rows) == 6 and max(float(x[3]) for x in rows) <= 100.0
    assert "OT_TAP_GROUP_FIXED" in (tmp_path / "vpw_bank_clock.tcl").read_text()


def test_vp_block_with_banks_but_no_ffs_still_fails(tmp_path):
    body = FAR.replace("for {set i 0} {$i < 6}", "for {set i 0} {$i < 0}")
    r = _run(tmp_path, body)
    assert r.returncode != 0 and "no VPW FFs" in r.stderr + r.stdout


XR_FAR = r'''
mkbox b0box 0 0 10000 10000
mkbox b1box 0 420000 10000 430000
mkbox vsbox 900000 0 950000 50000
mkinst b0 u_bound.u_u_lf4_u_vp_u_b0 sram b0box FIRM
mkinst b1 u_bound.u_u_lf4_u_vp_u_b1 sram b1box FIRM
mkinst vs u_bound.u_u_lf4_u_vs sram vsbox FIRM
lappend ::insts b0 b1 vs
for {set i 0} {$i < 4} {incr i} {
  mkbox xb$i 0 0 0 0
  mkinst x$i "u_bound.u_u_lf4_u_vp_g_wr1_u_w.g_xr.wa_q\[$i\]\$_DFF_P_" dff xb$i PLACED
  lappend ::insts x$i
}
for {set i 0} {$i < 2} {incr i} {
  mkbox fb$i 0 0 0 0
  mkinst f$i "u_bound.u_u_lf4_u_vp_g_wr1_u_w.wa0\[$i\]\$_DFF_P_" dff fb$i PLACED
  lappend ::insts f$i
}
mkrows 0 480000
'''


def test_xr_mid_places_cohort_on_the_vs_to_bank_line(tmp_path):
    """XR-MID-1 (S81-GEOM-OPUS 11-18): VS centre (925,25) to the far bank centre (5,425) = 1320 um, MIN 600 / D 500 ->
    the 4 g_xr flops go to 500 um from VS along that line (target ~(576,177)), the 2 other write-port flops stay at
    the bank; the tap group excludes g_xr"""
    r = _run(tmp_path, XR_FAR, {"OT_S81_VPW_XR_MID": "600:500"})
    assert r.returncode == 0, r.stdout + r.stderr
    assert "OT_VPW_XR_MID placed 4 of 4" in r.stdout, r.stdout
    mid = [ln.split("\t") for ln in (tmp_path / "vpw_xr_mid_sites.tsv").read_text().splitlines()[1:]]
    assert len(mid) == 4 and all(abs(float(x[1]) - 576.5) + abs(float(x[2]) - 176.5) <= 10 for x in mid), mid
    bank = [ln.split("\t") for ln in (tmp_path / "vpw_bank_sites.tsv").read_text().splitlines()[1:]]
    assert len(bank) == 2 and all("g_xr" not in x[0] for x in bank) and max(float(x[3]) for x in bank) <= 100.0
    assert "(?!g_xr[._/])" in (tmp_path / "vpw_bank_clock.tcl").read_text()


def test_xr_mid_keeps_bank_form_under_min(tmp_path):
    r = _run(tmp_path, XR_FAR, {"OT_S81_VPW_XR_MID": "1400:500"})
    assert r.returncode == 0, r.stdout + r.stderr
    assert "OT_VPW_XR_MID KEEP" in r.stdout and "PLACED 6" in r.stdout
    assert "(?!g_xr" not in (tmp_path / "vpw_bank_clock.tcl").read_text()


def test_vpw_xr_mid_types_exports_only_listed_types():
    import gen_phys
    b = {"vpw_xr_mid_types": {"ot_s81sl_leaf__t3": {"min_um": 600, "d_um": 500}}}
    assert gen_phys._vpw_xr_mid(b, "ot_s81sl_leaf__t3") == ["export OT_S81_VPW_XR_MID = 600:500"]
    assert gen_phys._vpw_xr_mid(b, "ot_s81sl_leaf__t4") == []
    assert gen_phys._vpw_xr_mid({}, "ot_s81sl_leaf__t3") == []


AFF = r"""
mkbox b0box 0 0 10000 10000
mkbox b1box 0 420000 10000 430000
mkinst b0 u_bound.u_u_lf4_u_vp_u_b0 sram b0box FIRM
mkinst b1 u_bound.u_u_lf4_u_vp_u_b1 sram b1box FIRM
lappend ::insts b0 b1
set n 0
foreach name {
  {u_bound.u_u_lf4_u_vp_g_wr1_u_w.g_slr.g_b\[1\].g_r\[0\].sa_q\[0\]$_DFF_P_}
  {u_bound.u_u_lf4_u_vp_g_wr1_u_w.g_xrb.g_b\[0\].sw_d_q\[3\]$_DFF_P_}
  {u_bound.u_u_lf4_u_vp_g_wr1_u_w.g_xrb.g_b\[1\].sw_d_q\[3\]$_DFF_P_}
  {u_bound.u_u_lf4_u_vp_g_wr1_u_w.wa_q\[1\]\[2\]$_DFF_P_}
  {u_bound.u_u_lf4_u_vp_g_wr1_u_w.wdo_q\[0\]\[114\]$_DFF_P_}
  {u_bound.u_u_lf4_u_vp_g_wr1_u_w.wdo_q\[1\]\[114\]$_DFF_P_}
  {u_bound.u_u_lf4_u_vp_g_wr1_u_w.wv_q\[1\]$_DFF_P_}
} {
  mkbox fb$n 0 0 0 0
  mkinst f$n $name dff fb$n PLACED
  lappend ::insts f$n; incr n
}
mkrows 0 480000
"""


def _sites(tmp_path):
    return {ln.split("\t")[0]: ln.split("\t") for ln in (tmp_path / "vpw_bank_sites.tsv").read_text().splitlines()[1:]}


def test_bank_affinity_sites_each_bank_ff_at_its_own_bank(tmp_path):
    """BANK-AFF (OPUS-FIX-S81-LEAF-R10 11-22): bank-1 FFs (g_b[1], wa_q[1], wdo_q[1]) at u_b1 (y >= 420 - 100), bank-0
    FFs at u_b0 (y <= 110); the shared wv_q keeps nearest-either."""
    r = _run(tmp_path, AFF, {"OT_S81_VPW_BANK_AFF": "1"})
    assert r.returncode == 0, r.stdout + r.stderr
    assert "OT_VPW_BANK_AFF 6 of 7" in r.stdout and "PLACED 7" in r.stdout, r.stdout
    rows = _sites(tmp_path)
    for name, row in rows.items():
        y = float(row[2])
        if "g_b[1]" in name or "g_b\\[1\\]" in name or "_q\\[1\\]\\[" in name or "_q[1][" in name:
            assert y >= 320, (name, row)
        elif "wv_q" not in name:
            assert y <= 110, (name, row)
        assert float(row[3]) <= 100.0
    assert len({(r_[1], r_[2]) for r_ in rows.values()}) == 7


def test_bank_affinity_off_is_nearest_either(tmp_path):
    r = _run(tmp_path, AFF)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "OT_VPW_BANK_AFF" not in r.stdout and "PLACED 7" in r.stdout


def test_vpw_bank_aff_types_exports_only_listed_types():
    import gen_phys
    b = {"vpw_bank_aff_types": ["ot_s81sl_leaf__t31"]}
    assert gen_phys._vpw_bank_aff(b, "ot_s81sl_leaf__t31") == ["export OT_S81_VPW_BANK_AFF = 1"]
    assert gen_phys._vpw_bank_aff(b, "ot_s81sl_leaf__t3") == []
    assert gen_phys._vpw_bank_aff({}, "ot_s81sl_leaf__t31") == []


def _group(tmp_path, names):
    """the names that the written group rule puts on one tap, matched by Tcl itself as the CTS step does"""
    src = "set ::env(OT_TAP_GROUP_RE) {}\nsource vpw_bank_clock.tcl\nforeach n [split [read stdin] \\n] {if {$n ne {} && [regexp $::env(OT_TAP_GROUP_RE) $n]} {puts $n}}\n"
    (tmp_path / "match.tcl").write_text(src)
    r = subprocess.run(["tclsh", "match.tcl"], input="\n".join(names), text=True, capture_output=True, cwd=tmp_path)
    assert r.returncode == 0, r.stderr
    return r.stdout.splitlines()


@pytest.mark.parametrize("env, text", [({}, None), ({"OT_S81_VPW_XR_MID": "600:500"}, "SKIP vs_cores=0 xr_ffs=2")])
def test_the_per_bank_xr_copies_are_not_in_the_tap_group(tmp_path, env, text):
    """XRB on (S81-LEAF 12-25): 2 x 907 copies plus the 540 shared FFs would sit on one tap, limit 600.  With and without XR_MID; the copies keep their bank sites."""
    r = _run(tmp_path, AFF, {"OT_S81_VPW_BANK_AFF": "1", **env})
    assert r.returncode == 0, r.stdout + r.stderr
    names = list(_sites(tmp_path))
    assert len(names) == 7 and sum("g_xrb" in n for n in names) == 2
    got = _group(tmp_path, names)
    assert len(got) == 5 and not any("g_xrb" in n for n in got)
    assert "2 g_xrb FFs are not in the tap group" in r.stdout and "g_xrb" not in "".join(_group(tmp_path, [n.replace("\\", "") for n in names]))
    assert (text in r.stdout) if text else ("XR_MID" not in r.stdout)


def test_without_xrb_the_group_file_is_the_old_one(tmp_path):
    """byte for byte, in both forms"""
    head = ('if {[info exists ::env(OT_TAP_GROUP_RE)] && $::env(OT_TAP_GROUP_RE) ne "" && $::env(OT_TAP_GROUP_RE) ne {^(.*[._/]vp[._/]g_wr1[._/]u_w)[._/]}} '
            '{error "OT_VPW_BANK conflicts with an existing clock group; combine groups explicitly"}\n')
    for env, tail in (({}, ""), ({"OT_S81_VPW_XR_MID": "600:500"}, "(?!g_xr[._/])")):
        d = tmp_path / ("m" if env else "p")
        d.mkdir()
        assert _run(d, XR_FAR, env).returncode == 0
        got = (d / "vpw_bank_clock.tcl").read_text().splitlines(True)
        assert "".join(got[:2]) == head + "set ::env(OT_TAP_GROUP_RE) {^(.*[._/]vp[._/]g_wr1[._/]u_w)[._/]" + tail + "}\n" and len(got) == 3


def test_a_real_leaf_stays_under_600_registers_on_the_tap(tmp_path):
    """the counts of a leaf with XRB: 540 shared FFs and 907 copies per bank; one tap takes at most 600"""
    assert _run(tmp_path, AFF).returncode == 0
    u = "u_bound.u_u_lf4_u_vp_g_wr1_u_w."
    names = [f"{u}wdo_q[{i // 270}][{i % 270}]$_DFF_P_" for i in range(540)] + [f"{u}g_xrb.g_b[{b}].sw_d_q[{i}]$_DFF_P_" for b in (0, 1) for i in range(907)]
    assert len(names) == 2354 and len(_group(tmp_path, names)) == 540 <= 600


# ---------------------------------------------------------------- XRB-MID 12-25: with XRB each copy goes half-way to ITS OWN bank
XRB = r"""
mkbox b0box 0 0 10000 10000
mkbox b1box 0 420000 10000 430000
mkbox vsbox 900000 0 950000 50000
mkinst b0 u_bound.u_u_lf4_u_vp_u_b0 sram b0box FIRM
mkinst b1 u_bound.u_u_lf4_u_vp_u_b1 sram b1box FIRM
mkinst vs u_bound.u_u_lf4_u_vs sram vsbox FIRM
lappend ::insts b1 b0 vs
for {set i 0} {$i < 6} {incr i} {
  mkbox xb$i 0 0 0 0
  mkinst x$i "u_bound.u_u_lf4_u_vp_g_wr1_u_w.g_xrb.g_b\\\[[expr {$i%2}]\\\].sw_d_q\\\[$i\\\]\$_DFF_P_" dff xb$i PLACED
  lappend ::insts x$i
}
for {set i 0} {$i < 2} {incr i} {
  mkbox fb$i 0 0 0 0
  mkinst f$i "u_bound.u_u_lf4_u_vp_g_wr1_u_w.wdo_q\\\[$i\\\]\\\[7\\\]\$_DFF_P_" dff fb$i PLACED
  lappend ::insts f$i
}
mkrows 0 480000
"""


def _mid(tmp_path):
    p = tmp_path / "vpw_xr_mid_sites.tsv"
    rows = [ln.split("\t") for ln in p.read_text().splitlines()[1:]] if p.exists() else []
    return {k: [(float(x[1]), float(x[2])) for x in rows if f"g_b\\[{k}\\]" in x[0]] for k in (0, 1)}


def _near(pts, x, y, n=3, tol=10):
    return len(pts) == n and all(abs(a - x) + abs(b - y) <= tol for a, b in pts)


@pytest.mark.parametrize("d, t0, t1", [
    (300, (925 - 920 * 300 / 940, 25 - 20 * 300 / 940), (925 - 920 * 300 / 1320, 25 + 400 * 300 / 1320)),      # d counts for both
    (600, (465, 15), (925 - 920 * 600 / 1320, 25 + 400 * 600 / 1320)),                                          # bank 0 is 940 um away: capped at 470
    (900, (465, 15), (465, 225))])                                                                              # both capped at half the way
def test_each_xrb_copy_goes_to_its_own_half_way_point(tmp_path, d, t0, t1):
    r = _run(tmp_path, XRB, {"OT_S81_VPW_XR_MID": f"600:{d}", "OT_S81_VPW_BANK_AFF": "1"})
    assert r.returncode == 0, r.stdout + r.stderr
    m = _mid(tmp_path)
    assert _near(m[0], *t0) and _near(m[1], *t1), (m, t0, t1)
    assert "XRB copy 0: placed 3 of 3" in r.stdout and "XRB copy 1: placed 3 of 3" in r.stdout and "PLACED 8 " in r.stdout
    assert len({p for v in m.values() for p in v}) == 6                                       # no site twice
    bank = _sites(tmp_path)
    assert len(bank) == 2 and not any("g_xrb" in n for n in bank)
    assert _group(tmp_path, list(bank) + ["u_bound.u_u_lf4_u_vp_g_wr1_u_w.g_xrb.g_b[0].sw_d_q[0]$_DFF_P_"]) == sorted(bank)


def test_a_near_bank_keeps_its_copy(tmp_path):
    """bank 0 is 940 um from the VS core, bank 1 is 1320 um: with MIN 1000 only copy 1 moves"""
    r = _run(tmp_path, XRB, {"OT_S81_VPW_XR_MID": "1000:300", "OT_S81_VPW_BANK_AFF": "1"})
    assert r.returncode == 0, r.stdout + r.stderr
    m, bank = _mid(tmp_path), _sites(tmp_path)
    assert not m[0] and len(m[1]) == 3 and "XRB copy 0: KEEP" in r.stdout
    at0 = [x for n, x in bank.items() if "g_xrb.g_b\\[0\\]" in n]
    assert len(at0) == 3 and all(float(x[2]) <= 110 for x in at0) and len(bank) == 5
    assert not any("g_xrb" in n for n in _group(tmp_path, list(bank)))


def test_xrb_without_xr_mid_stays_at_the_banks(tmp_path):
    r = _run(tmp_path, XRB, {"OT_S81_VPW_BANK_AFF": "1"})
    assert r.returncode == 0 and "XR_MID" not in r.stdout and not (tmp_path / "vpw_xr_mid_sites.tsv").exists() and len(_sites(tmp_path)) == 8


def test_two_copies_that_want_the_same_place_do_not_overlap(tmp_path):
    """banks close together: both targets are almost the same point"""
    body = XRB.replace("0 420000 10000 430000", "0 12000 10000 22000")
    r = _run(tmp_path, body, {"OT_S81_VPW_XR_MID": "600:300"})
    assert r.returncode == 0, r.stdout + r.stderr
    m = _mid(tmp_path)
    pts = m[0] + m[1]
    assert len(pts) == 6 and all(abs(a[0] - b[0]) >= 1 or abs(a[1] - b[1]) >= 2.69 for i, a in enumerate(pts) for b in pts[:i])
