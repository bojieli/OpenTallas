#!/usr/bin/env python3
"""FLEET 12-08: hold the databases STACK-TOOLS lists in lanes/evidence/LAYERS2/cfg7clk/BAD.tsv (open CFG7 macro clock).  Re-reads
until sweep.log says CFG7SWEEP complete.  A hold is by database hash: a replacement database counts when it passes."""
import re, subprocess, sys, time
from pathlib import Path

L = Path.home() / "coord/lanes"
D = L / "evidence/LAYERS2/cfg7clk"
WHY = "open CFG7 macro clock: the column's clock never reaches the macro clk and ends on its VDD strap (ot_s81_cfg7_seq_bfp abstract, STACK-TOOLS)"


def once():
    dnc = (L / "COUNT-DO-NOT-COUNT.tsv").read_text()
    scan = (L / "SHORT-SCAN.tsv").read_text()
    new = []
    for line in (D / "BAD.tsv").read_text().split("\n"):
        f = line.split("\t")
        sha = next((x for x in f if re.fullmatch(r"[0-9a-f]{64}", x)), "")
        if line.startswith("#") or not sha or ("ODB " + sha) in dnc:
            continue
        unit = " ".join(x for x in f if x != sha)[:90]
        dnc += "db:%s/\tHOLD\tKNOWN-DEFECT[C-ROUTE-DRC-REAL]: CFG7-CLOCK-OPEN: %s: ODB %s %s; held until a replacement database passes\t%s\n" % (
            sha[:12], unit, sha, WHY, time.strftime("%F"))
        scan += "%s\t1\tcfg7clk:%s\n" % (sha, unit)
        new.append(sha[:12])
    if new:
        (L / "COUNT-DO-NOT-COUNT.tsv").write_text(dnc)
        (L / "SHORT-SCAN.tsv").write_text(scan)
        subprocess.run(["bash", str(Path.home() / "coord/bin/coord-commit.sh"), "count: hold %d databases with an open CFG7 macro clock (STACK-TOOLS BAD.tsv)" % len(new),
                        "lanes/COUNT-DO-NOT-COUNT.tsv", "lanes/SHORT-SCAN.tsv"], cwd=str(Path.home() / "coord"), timeout=120)
    print(time.strftime("%F %T"), "held new", len(new), "total", (L / "COUNT-DO-NOT-COUNT.tsv").read_text().count("open CFG7 macro clock"), flush=True)


def done():
    try:
        return "CFG7SWEEP complete" in (D / "sweep.log").read_text()
    except OSError:
        return False


if __name__ == "__main__":
    for i in range(2000):
        finished = done()
        once()
        if finished or "--once" in sys.argv:
            print("CFG7 holds final" if finished else "once", flush=True)
            break
        time.sleep(180)
