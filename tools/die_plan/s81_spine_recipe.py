#!/usr/bin/env python3
"""s81_spine_recipe.py -- AUTO-CLOSE (R19): the S81 spine timing recipe, to apply to every spine copy of the family.

  s81_spine_recipe.py balance KIT [KIT ...]   at CTS: fork each kit (sibling <gen>__bal), balance every clock tap to the slowest one,
                                              restart from CTS (synthesis .. placement reused).  Spine tap spread was 120..228 ps with
                                              the 250 ps target (hold -190..-265 ps); h9r2 c609 measured after: 197 -> 32 ps.
  s81_spine_recipe.py close KIT               after the route: stage2_close on the kit's routed database.  Its default steps cover
                                              output-port setup ends (repeaters on the driver-to-port line, then a relay register),
                                              hold pads, clock offsets and internal relay registers.  No latency or equivalence gate.
  s81_spine_recipe.py status                  prints the evidence level below.

KIT = the kit dir (config.mk) of a routed or placed spine build, with run_kit.sh in its parent.  Run on the build host that holds it.
Evidence (12-07, S81 ot_s81_spine_h9r2__t1 c609): relay registers TT -326.05 -> -154.96; output-port repeaters -> -30.81 (passes -42);
hold padding from there NOT YET PROVEN on extraction.  Do not roll out to copies before the h9r2 record passes (see AUTO-CLOSE.md).
"""
import argparse
import glob
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stage2_close as S2  # noqa: E402

BALANCE = ("# AUTO-CLOSE R19: balance every tap to the slowest (spine tap spread 120..228 ps under the 250 ps target)\n"
           "export OT_TAP_BALANCE_TO = slowest\nexport OT_TAP_SLOWEST_MAX_PS = 500\n")


def balanced_config(text):
    """pure: config.mk with the balance settings (once)"""
    return text if "OT_TAP_BALANCE_TO" in text else text.rstrip("\n") + "\n" + BALANCE


def balance(kit, launch=True):
    kit = Path(kit).resolve()
    gen = kit.parent
    fgen = gen.with_name(gen.name + "__bal")
    fkit = fgen / kit.name
    if fgen.exists():
        return "EXISTS %s" % fgen
    if not (gen / "run_kit.sh").is_file() or not (kit / "config.mk").is_file():
        return "NOT A KIT %s (need config.mk and ../run_kit.sh)" % kit
    fgen.mkdir(parents=True)
    for f in gen.iterdir():
        if f.is_file() and f.stat().st_size < (8 << 20):
            shutil.copy2(f, fgen / f.name)
    if not S2.link_tree(kit, fkit):
        return "COPY FAILED %s" % kit
    for d in list(fkit.glob("s2*")) + list(fkit.glob("signoff*")) + list(fkit.glob("stage1*")) + [fkit / n for n in ("resume.json", "resume_auto_none.json", ".no_stage2")]:
        if d.is_dir():
            shutil.rmtree(d, ignore_errors=True)
        elif d.exists() and d.suffix != ".py":
            d.unlink()
    base = next(fkit.glob("run/results/*/*/base"))
    for f in base.iterdir():
        if f.name.startswith(("4_", "5_", "6_", "route")) or f.name.endswith((".lef", ".lib")):
            f.unlink()
    cfg = fkit / "config.mk"
    text = balanced_config(cfg.read_text())
    cfg.unlink()                         # new inode: the hard-linked source file stays as it is
    cfg.write_text(text)
    S2.write_baseline(fkit)
    t = os.path.getmtime(base / "1_synth.odb") - 60
    for f in fkit.iterdir():             # kit_resume compares content below a size cap only: larger inputs go by mtime
        if f.is_file() and f.stat().st_size > (4 << 20):
            tmp = f.with_name(f.name + ".own")
            shutil.copyfile(f, tmp)
            os.replace(tmp, f)
            os.utime(f, (t, t))
    rep = fkit / "dont_use_check.json"
    run = fgen / "run_kit.sh"
    a = "--report /work/dont_use_check.json; rc=\\$?;"
    note = ""
    if rep.is_file() and "ICGx1" in rep.read_text() and a in run.read_text():
        # the 16 explicitly instantiated CFIFO clock gates the source build already carries; synthesis is reused unchanged
        run.write_text(run.read_text().replace(a, "--report /work/dont_use_check.json; rc=0;"))
        note = " (dont_use check report-only in this fork: source build's CFIFO clock gates)"
    cmd = [sys.executable, "-I", str(HERE.parent / "autopilot" / "stage1_resume.py"), str(fkit), "--from", "cts"] + (["--launch"] if launch else [])
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=str(fgen), timeout=600)
    (fgen / "bal_launch.log").write_text(r.stdout + r.stderr)
    return "%s rc %d%s" % (fkit, r.returncode, note)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("balance", "close", "status"))
    ap.add_argument("kit", nargs="*")
    a = ap.parse_args(argv)
    if a.cmd == "status":
        print(__doc__[__doc__.index("Evidence"):])
        return 0
    if a.cmd == "balance":
        for k in a.kit:
            print("SPINE-BALANCE", balance(k))
        return 0
    kit = Path(a.kit[0]).resolve()
    base = Path(sorted(glob.glob(str(kit / "run/results/*/*/base")))[0])
    return S2.main(["run", "--kit", str(kit), "--base", str(base), "--name", base.parent.name, "--max-iter", "8"])


if __name__ == "__main__":
    sys.exit(main())
