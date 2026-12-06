"""Run both corner scripts concurrently in a single admitted job on a shared stitch.

The ordinary die_sta driver still parses the two measured reports and generates
its own canonical TT script. Require that script and its included seam tables
to match the version actually executed before accepting the concurrent result.
"""
import hashlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def install(sta, ff_libs, tt_libs):
    generate, launch = sta.sta_tcl, sta.run_sta
    pending = {}
    pool = ThreadPoolExecutor(max_workers=1)

    def checksum(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    def script(*args, **kwargs):
        corner, libs, txt = args[4:7]
        if corner == "TT" and "future" in pending:
            pending["result"] = pending["future"].result()
        tcl = generate(*args, **kwargs)
        if corner == "FF":
            if list(libs) != list(ff_libs):
                raise ValueError("unexpected FF Liberty files")
            tt = txt.with_name("sta_ilm_TT.txt")
            tt_args = list(args)
            tt_args[4:7] = ["TT", tt_libs, tt]
            text = generate(*tt_args, **kwargs)
            early = tt.with_name("parallel_TT.tcl")
            with early.open("x") as stream:
                stream.write(text)
            pending["script"] = early
            pending["includes"] = checksum(tt.with_name("sta_ilm_TT_seams.tcl"))
            pending["log"] = tt.with_suffix(".log")
        if corner == "TT":
            if list(libs) != list(tt_libs) or tcl != pending["script"].read_text():
                raise ValueError("TT script or library mismatch against standard generation")
            if checksum(txt.with_name("sta_ilm_TT_seams.tcl")) != pending["includes"]:
                raise ValueError("TT seam include mismatch against standard generation")
        return tcl

    def run(tcl, log):
        if tcl.name == "sta_ilm_FF.tcl":
            pending["future"] = pool.submit(launch, pending["script"], pending["log"])
            return launch(tcl, log)
        if tcl.name == "sta_ilm_TT.tcl":
            pool.shutdown()
            return pending["result"]
        return launch(tcl, log)

    sta.sta_tcl, sta.run_sta = script, run
