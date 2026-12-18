"""STAGE2-FREEZE 12-17: eco_freeze_unrelated.tcl against REAL odb (in-memory database, no routing, seconds).  Runs when OT_FZ_OPENROAD names an
openroad command (a binary, or a wrapper script that runs it in the ORFS image with the current directory mounted) or `openroad` is on PATH;
skipped otherwise.  Mutants of the guards must make a scenario fail."""
import os
import shlex
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

DP = Path(__file__).resolve().parent
FZ = DP / "post_route_drv" / "eco_freeze_unrelated.tcl"
CMD = os.environ.get("OT_FZ_OPENROAD") or shutil.which("openroad")
pytestmark = pytest.mark.skipif(not CMD, reason="no openroad (set OT_FZ_OPENROAD)")


def scenario(sc, fz_text=None):
    """run one scenario in a private dir; fz_text replaces the sourced freeze file (mutants); -> (ok, output)"""
    d = Path(tempfile.mkdtemp(prefix="fzodb"))
    try:
        dp = d / "dp"
        shutil.copytree(DP, dp, ignore=shutil.ignore_patterns("__pycache__", "*.py"))
        if fz_text is not None:
            (dp / "post_route_drv" / "eco_freeze_unrelated.tcl").write_text(fz_text)
        env = dict(os.environ, FZ_DP=str(dp), SC=sc)
        r = subprocess.run(shlex.split(CMD) + ["-no_init", "-exit", str(dp / "post_route_drv" / "test_eco_freeze_unrelated_odb.tcl")],
                           capture_output=True, text=True, env=env, cwd=d, timeout=600)
        out = r.stdout + r.stderr
        return ("ODB-DONE %s" % sc) in out and "ODB-FAIL" not in out and "Error" not in out, out
    finally:
        shutil.rmtree(d, ignore_errors=True)


def mutate(src, old, new):
    assert src.count(old) == 1, old
    return src.replace(old, new)


@pytest.mark.parametrize("sc", ["happy", "release"])
def test_real_odb_scenarios(sc):
    ok, out = scenario(sc)
    assert ok, out[-1500:]


REAL_MUTANTS = {
    "integer-sorted-types (F1)": ("[lsort -unique $wt]", "[lsort -unique -integer $wt]"),
    "glob-unset (F2)": ("unset -nocomplain ::${a}($nm)", "array unset ::$a $nm"),
    "old-opcodes": ("if {$c in {0 1 2 13}}", "if {$c in {0 1 2 3}}"),
    "thaw-keeps-fixed": ("set ops [ot_fz_subst_types [ot_clk_wire_ops $n] $want]", "set ops [ot_clk_wire_ops $n]"),
    "no-restore-after-grt": ("      ot_clk_encode_wire $n $::fz_ops($nm) $::fz_tok($nm)\n      if {[ot_fz_crc", "      if {[ot_fz_crc"),
}


@pytest.mark.parametrize("name", sorted(REAL_MUTANTS))
def test_real_odb_mutant_goes_red(name):
    old, new = REAL_MUTANTS[name]
    src = mutate(FZ.read_text(), old, new)
    assert not all(scenario(sc, src)[0] for sc in ("happy", "release")), "mutant %s stayed green" % name
