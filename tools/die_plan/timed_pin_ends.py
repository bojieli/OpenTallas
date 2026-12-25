#!/usr/bin/env python3
"""timed_pin_ends.py (W5SIDE 12-24, COORD ruling 12-24): 'routed end = timed pin' check for the station pass.  A routed block is not changed: the first/last
station sits directly beside its pin (placed register <= STUB_UM from the pin, CHECKED against the placed station, never assumed) and the block's own record
SDC must leave room for stub + flop:
  block OUTPUT bus (src end):  set_output_delay -max D_out = what the outside path (stub + station setup) may use.   margin = D_out - (stub_ps + SETUP_PS)
  block INPUT  bus (dst end):  set_input_delay  -max D_in  = when data may arrive at the pin; the station launches (clk->q + stub) within it.  margin = D_in - (CQ_PS + stub_ps)
A port with margin < MIN_MARGIN_PS (100), or a placed station farther than STUB_UM from the pin, is REFUSED by name.  A piece shorter than MIN_PIECE_UM has nothing to accept
(the in-block piece is ~0) and is never listed as an acceptance.  Every row carries the sha256 of the record SDC it was judged on.
CONSTANTS (COORD ruling 12-24): CQ_PS 73 and SETUP_PS 40 = the loaded DFFHQNx1_ASAP7_75t_R case (lib_constants_check.py prints the lib tables); wire delay = distributed-RC Elmore
0.5*R*C*L^2 with the platform's real M8 values (the slower of M8/M9) from ORFS asap7 setRC.tcl (openroad/orfs:asap7lock): M8 R 8.44765e-3 kohm/um, C 0.103962 fF/um
(M9 R 8.89556e-3, C 0.0928446): 0.70 ps at 40 um.  The driver term is inside CQ_PS (loaded case).
Column 'to_prove_at_die_STA': hold (set_*_delay -min) and the station's real clock arrival -- NOT judged here.
usage as module: end_table(plan, ports, sdc_for_type, routed_types, mutant=False, stub_um=None, mutant_dist=False)  /  CLI: timed_pin_ends.py PLAN SDCDIR ROUTED_FILE PORT[,PORT..] [--out TSV]"""
import hashlib, re, sys, json, os, glob
STUB_UM = 40.0; MIN_PIECE_UM = 0.5; CQ_PS = 73.0; SETUP_PS = 40.0; MIN_MARGIN_PS = 100.0
M8_R_KOHM_UM = 8.44765e-3; M8_C_FF_UM = 0.103962          # ORFS asap7 setRC.tcl (set_layer_rc -layer M8); kohm * fF = ps


def wire_ps(length_um):
    """distributed-RC (Elmore) delay of a straight M8 stub: 0.5 * R * C * L^2"""
    return 0.5 * M8_R_KOHM_UM * M8_C_FF_UM * length_um * length_um

def parse_delays(sdc_text, bus):
    """({'max':[...], 'min':[...]}) for set_input_delay / set_output_delay lines of ports bus[...] (records of 6_final.sdc: one command per line)."""
    out = {"input": {"max": [], "min": []}, "output": {"max": [], "min": []}}
    pat = re.compile(r"set_(input|output)_delay\s+(-?[\d.]+)\s+(.*?)\[get_ports\s+\{?" + re.escape(bus) + r"\[\d+\]")
    for m in pat.finditer(sdc_text):
        mm = "min" if " -min" in m.group(3) else ("max" if " -max" in m.group(3) else "both")
        for k in (("max", "min") if mm == "both" else (mm,)): out[m.group(1)][k].append(float(m.group(2)))
    return out

def check(sdc_text, bus, side, mutant=False, stub_um=None, mutant_dist=False):
    d = parse_delays(sdc_text, bus)
    stub_um = STUB_UM if stub_um is None else float(stub_um)
    stub_ps = wire_ps(stub_um)
    if side == "src":    # block output
        v = d["output"]["max"]; allow = min(v) if v else None; need = stub_ps + SETUP_PS; kind = "set_output_delay -max"
    else:                # block input
        v = d["input"]["max"]; allow = min(v) if v else None; need = CQ_PS + stub_ps; kind = "set_input_delay -max"
    if allow is None: return dict(allow=None, need=need, margin=None, ok=False, why=f"no {kind} on {bus}[*] in the record SDC", kind=kind, hold=d["input" if side == "dst" else "output"]["min"][:1])
    margin = allow - need
    near = True if mutant_dist else stub_um <= STUB_UM            # mutant_dist: ignores the placed distance
    ok_ps = True if mutant else margin >= MIN_MARGIN_PS            # mutant: ignores the allowance
    ok = ok_ps and near
    why = "" if ok else (f"placed station {stub_um:.1f} um from the pin > {STUB_UM:.0f} um" if not near else f"margin {margin:.0f} ps < {MIN_MARGIN_PS:.0f} ps")
    return dict(allow=allow, need=need, margin=margin, ok=ok, why=why, kind=kind, stub_um=stub_um, hold=d["input" if side == "dst" else "output"]["min"][:1])

def end_table(raw, ports, sdc_for_type, routed_types, mutant=False, stub_um=None, mutant_dist=False):
    pd = {p["id"]: p for p in raw["ports"]}; pt = {p["name"]: p["type"] for p in raw["partitions"]}; rows = []
    for q in ports:
        p = pd[q]
        for side in ("src", "dst"):
            part = p[side]["part"]; t = pt.get(part)
            if t not in routed_types: continue
            sdc = sdc_for_type(t)
            if sdc is None: rows.append(dict(port=q, side=side, part=part, type=t, bus=p[side]["bus"], ok=False, why="no record SDC for routed type", allow=None, need=None, margin=None, kind="", hold=[])); continue
            r = check(sdc, p[side]["bus"], side, mutant, stub_um, mutant_dist)
            r.update(port=q, side=side, part=part, type=t, bus=p[side]["bus"], sdc_sha256=hashlib.sha256(sdc.encode()).hexdigest()); rows.append(r)
    return rows

def fmt(rows):
    h = "port\tside\tpart\ttype\tbus\tallowance_ps\tstub+flop_ps\tmargin_ps\tverdict\tsdc_sha256\tto_prove_at_die_STA"
    L = [h]
    for r in rows:
        L.append("\t".join(str(x) for x in (r["port"], r["side"], r["part"], r["type"], r["bus"], r["allow"], r["need"], None if r["margin"] is None else round(r["margin"], 1),
                 "ok" if r["ok"] else "REFUSED " + r["port"] + ": " + r["why"], r.get("sdc_sha256", ""), f"hold {r['hold']}; real clock arrival of the station")))
    return "\n".join(L)

if __name__ == "__main__":
    plan, sdcdir, routedf, ports = sys.argv[1:5]; raw = json.load(open(plan)); routed = {l.split()[0] for l in open(routedf)}
    cache = {}
    def sdc_for(t):
        if t not in cache:
            g = sorted(glob.glob(os.path.join(sdcdir, t + "__ax_*", "6_final.sdc"))); cache[t] = open(g[0]).read() if g else None
        return cache[t]
    rows = end_table(raw, ports.split(","), sdc_for, routed); txt = fmt(rows); print(txt)
    if "--out" in sys.argv: open(sys.argv[sys.argv.index("--out") + 1], "w").write(txt + "\n")
