#!/usr/bin/env python3
"""REP-KV2 construct 3: per-port min input delay of the head-column tiles from the neighbouring tiles' own CTS (FF).
    seam.py ARR_O.tsv ARR_EA.tsv ARR_EC.tsv OUTDIR      (arr_ff.tsv of ctsm.tcl: tag port arrival startpoint)
in_min(port) = min over the bits of every possible neighbour tile of the earliest data arrival at the abutting output
port (clock edge at the co-timed tap pins) minus this kit's FF virtual-clock latency 202.5 ps.  Neighbours: odd fk_* <-
even fk_*; even kp_* <- odd kp_*; a_*/b_* feed-throughs <- the other column kind (A|B|C|D alternate even/odd)."""
import hashlib, json, re, sys
from pathlib import Path

VFF = 202.5


VTT, IO_MAX = 250.0, 166.6


def arr(path, want="min"):
    pick = min if want == "min" else max
    out = {}
    for line in Path(path).read_text().splitlines():
        tag, pin, t = line.split("\t")[:3]
        if tag != want:
            continue
        pin = pin.replace("\\", "")
        m = re.match(r"(\w+?)(?:\[(\d+)\])?$", pin)
        base = re.sub(r"^a_be[01]_o$", "a_be_o", m.group(1))
        out[base] = pick(float(t), out.get(base, float(t)))
    return out


o, ea, ec = map(arr, sys.argv[1:4])
# TT arrivals (latest), beside the FF files as <name>_tt.tsv
oM, eaM, ecM = (arr(p[:-4] + "_tt.tsv", "max") for p in sys.argv[1:4])
even = {k: min(ea.get(k, 1e9), ec.get(k, 1e9)) for k in set(ea) | set(ec)}
evenM = {k: max(eaM.get(k, 0), ecM.get(k, 0)) for k in set(eaM) | set(ecM)}
out = Path(sys.argv[4])
basis = {Path(p).name + ":" + str(i): hashlib.sha256(Path(p).read_bytes()).hexdigest() for i, p in enumerate(sys.argv[1:4])}


def emit(name, nbr, nbrM, ports):
    d, dM = {}, {}
    for p in ports:
        src = re.sub(r"_i$", "_o", re.sub(r"^a_be[01]_i$", "a_be_i", p))
        assert src in nbr, (name, p, src)
        d[p] = round(nbr[src] - VFF, 1)
        dM[p] = round(max(IO_MAX, nbrM[src] - VTT), 1)   # never below the kit's IO budget
    (out / f"seam_in_min_{name}.json").write_text(json.dumps(dict(
        schema="opentallas.kv.seam_in_min.v1", tile=name, vclk_ff_ps=VFF, corner="ff", basis_sha256=basis,
        in_min_ps=d, vclk_tt_ps=VTT, in_max_ps=dM), indent=1) + "\n")
    print(name, len(d), "ports; in_min", min(d.values()), "..", max(d.values()), "in_max", min(dM.values()), "..", max(dM.values()))


K = (1, 3, 5, 7)
FT = ["a_ft0", "a_ft2", "a_ft5", "a_bt", "a_be", "b_ft6", "b_r0", "b_r1"]
emit("o", even, evenM, [f"fk_e{k}_{j}_i" for k in K for j in (0, 1)] + [f"{n}_i" for n in FT])
for v in ("ea", "ec"):
    emit(v, o, oM, [f"kp_e{k}_{j}_i" for k in K for j in (0, 1)] + [f"{n}_i" for n in FT if n != "a_be"] + ["a_be0_i", "a_be1_i"])
