from pathlib import Path
import runpy, sys, os
d=Path(__file__).resolve().parent.parent
inputs=Path(os.environ["QCSEAM_INPUTS"])
sys.path[:0]=[str(d/"integrate"),str(inputs),str(inputs/"tools/die_plan")]
import die_sta, parent_hold
import parallel_corners
if os.environ.get("QCSEAM_FAST_READOUT") == "1":
    sys.path.insert(0, str(d/"skew/readout"))
    import driver
    driver.install(die_sta)
else:
    import bit_dump
    bit_dump.instrument(die_sta)
os.environ.pop("QCSEAM_BITS",None)
libs={c:die_sta.corner_libs(c,inputs/"libs/std",parent_hold.lib_args(inputs)) for c in ["FF","TT"]}
parallel_corners.install(die_sta,libs["FF"],libs["TT"])
runpy.run_path(str(d/"fast/portable_sta.py"),run_name="__main__")
