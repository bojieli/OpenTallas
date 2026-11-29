"""RANK-BAND (C-RANK-SAME-LANE-PILEUP): a station rank seated ALONG its hop is laid ACROSS it, one band per chain (opt-in)."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import kit_istations as I  # noqa: E402

H = I.TCL_HEAD
KNEE = H[H.index("proc is_knee_site"):H.index("proc is_bits")]
BAND = H[H.index("set is_bands {}"):H.index("# D-QC-FE-REACH")]
MOCK = "set ff_dbu 1000; set ff_x0 0; set ff_y0 0; set ff_x1 2000000; set ff_y1 3000000\n"
pytestmark = pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh")


def call(body, band="1"):
    env = dict(os.environ)
    env.pop("OT_IST_RANK_BAND", None)
    if band is not None:
        env["OT_IST_RANK_BAND"] = band
    p = subprocess.run(["tclsh"], input=MOCK + KNEE + "\n" + BAND + "\n" + body, text=True, capture_output=True, env=env)
    assert p.returncode == 0, p.stderr
    return p.stdout


# chain helper: W-face out bus, N bits with pins at x 0, y y0 + b * pitch, leaf (lx, ly), n stations; prints the sites of
# station k after is_band_sites as "b x y" lines
CHAIN = r"""
proc chain {tag N y0 pitch lx ly n k} {
  set g [list 0 $y0 0 [expr {$y0 + ($N - 1) * $pitch}]]
  set sites {}; set nbs {}
  for {set b 0} {$b < $N} {incr b} {
    set py [expr {$y0 + $b * $pitch}]
    lassign [is_knee_site 0 $py $lx $ly W [expr {$k+1}] [expr {$n+1}] out $g] x y
    lappend nbs [concat [is_knee_site 0 $py $lx $ly W $k [expr {$n+1}] out $g] [is_knee_site 0 $py $lx $ly W [expr {$k+2}] [expr {$n+1}] out $g]]
    lappend sites [list I$b n$b $b $x $y]
  }
  if {[is_band_on]} { set sites [is_band_sites $sites $nbs $tag [expr {$N - 1}] $lx $ly $k] }
  foreach s $sites { lassign $s - - b x y; puts "S $tag $k $b $x $y" }
}
"""


def sites(out, tag=None, k=None):
    r = {}
    for ln in out.splitlines():
        f = ln.split()
        if f and f[0] == "S" and (tag is None or f[1] == tag) and (k is None or int(f[2]) == k):
            r[int(f[3])] = (float(f[4]), float(f[5]))
    return r


def test_along_rank_is_laid_across_in_a_band_sized_from_bits():
    # 767 bits over 1390..1696 um at the face; leaf (785, 1883): the out chain leaves the leaf on the shared x 785 column,
    # so stations 0..1 of 4 sit on it (along the hop), 2..3 on the face-normal rows (across)
    body = CHAIN + "chain A 767 1390 0.4 785 1883 4 0\n"
    off, on = sites(call(body, None)), sites(call(body))
    xs = [p[0] for p in off.values()]
    assert max(xs) - min(xs) < 1e-6                        # stock: every bit on one column, the pile-up
    w = 767 / (48.2 * 0.6)
    xs = [on[b][0] for b in sorted(on)]
    assert abs((max(xs) - min(xs)) - w * (766 / 767)) < 0.05
    assert xs == sorted(xs) and len(set(xs)) == 767        # one track per bit, bit order kept
    assert all(abs(on[b][1] - off[b][1]) < 1e-9 for b in on)  # along-hop coordinate unchanged: hop lengths stay
    assert abs(sum(xs) / len(xs) - 785) < 0.05             # centred on the leaf column


def test_across_rank_and_small_rank_unchanged():
    # station 3 is on the face-normal leg (x travel, bits spread in y = across); 16 bits are under OT_IST_BAND_MIN_BITS
    body = CHAIN + "chain A 767 1390 0.4 785 1883 4 3\nchain B 16 1390 0.4 785 1883 4 0\n"
    off, on = call(body, None), call(body)
    assert sites(off, "A") == sites(on, "A")
    assert sites(off, "B") == sites(on, "B")
    assert "OT_IST_BAND" not in on


def test_default_off_is_stock():
    body = CHAIN + "puts [is_band_on]\n"
    assert call(body, None).split()[-1] == "0"
    assert call(body, "0").split()[-1] == "0"


def test_two_chains_on_one_column_get_separate_bands_and_a_chain_keeps_its_offset():
    # sle_su_l1 lane6 / lane7 shape: two chains converge on columns 5 um apart with overlapping vertical legs
    body = CHAIN + ("chain L6 767 300 0.4 195 723 4 1\nchain L7 767 300 0.4 190 1057 4 1\n"
                    "chain L7 767 300 0.4 190 1057 4 2\n")
    out = call(body)
    a, b, b3 = sites(out, "L6", 1), sites(out, "L7", 1), sites(out, "L7", 2)
    ax = [p[0] for p in a.values()]
    bx = [p[0] for p in b.values()]
    assert max(ax) < min(bx) or max(bx) < min(ax)          # no shared track
    assert abs(sum(bx) / len(bx) - sum(p[0] for p in b3.values()) / len(b3)) < 1e-6  # same band on the next station
    assert out.count("offset 0.0)") >= 1 and "no free band" not in out


def test_chan_variant_has_no_band_call():
    assert "is_band_sites" not in I.TCL_CHAN and "lappend is_nb" not in I.TCL_CHAN
    assert I.TCL_HEAD.count("if {[is_band_on]}") == 1
