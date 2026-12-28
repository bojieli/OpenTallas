#!/usr/bin/env python3
"""Checks of a built strip: netlist connectivity, LEF pin alignment, iverilog bench with planted mutants, DRC reports,
and the per-layer used-track fraction from the DEF (written back into strip.json)."""
import json, os, re, subprocess, sys

PLAT = "/OpenROAD-flow-scripts/flow/platforms/asap7"


def parse(path):
    text = re.sub(r"//[^\n]*", "", open(path).read())
    cells = {}
    for typ, inst, body in re.findall(r"(?m)^\s*(\w+_ASAP7_75t_R)\s+(\\\S+\s|\w+)\s*\((.*?)\);", text, re.S):
        cells[inst.strip()] = (typ.split("_")[0],
                               {p: w.strip() for p, w in re.findall(r"\.(\w+)\(([^)]*)\)", body)})
    return cells


def connectivity(info, cells):
    drv = {pins[o]: inst for inst, (t, pins) in cells.items() for o in ("Y", "QN") if o in pins}
    bad = []

    def root(net):
        while net in drv and cells[drv[net]][0].startswith("BUF"):
            net = cells[drv[net]][1]["A"]
        return net

    used_ff = set()
    for i in range(info["bits"]):
        inv = drv.get("q[%d]" % i)
        if not inv or not cells[inv][0].startswith("INV"):
            bad.append("q[%d] is not driven by an inverter" % i)
            continue
        ff = drv.get(cells[inv][1]["A"])
        if not ff or not cells[ff][0].startswith("DFF") or ff in used_ff:
            bad.append("q[%d] has no flop of its own" % i)
            continue
        used_ff.add(ff)
        d = cells[ff][1]["D"]
        if i in info["reset_bits"]:
            a = drv.get(d)
            if not a or not cells[a][0].startswith("AND2") or cells[a][1]["A"] != "d[%d]" % i \
                    or root(cells[a][1]["B"]) != "rst_n":
                bad.append("bit %d reset gate wrong" % i)
        elif d != "d[%d]" % i:
            bad.append("q[%d] captures %s" % (i, d))
        if root(cells[ff][1]["CLK"]) != "clk":
            bad.append("bit %d clock does not come from clk" % i)
    nff = sum(1 for t, _ in cells.values() if t.startswith("DFF"))
    if nff != info["bits"]:
        bad.append("%d flops for %d bits" % (nff, info["bits"]))
    return bad


def lef_pins(path):
    out = {}
    for name, body in re.findall(r"(?ms)^\s*PIN (\S+)\n(.*?)^\s*END \1\s*$", open(path).read()):
        r = re.search(r"LAYER (\w+) ;\s*RECT ([\d. -]+) ;", body)
        if r:
            out[name.replace("\\", "")] = (r.group(1), [float(v) for v in r.group(2).split()])
    return out


def alignment(info, pins):
    """d and q of a bit opposite each other on the two faces, on the pin layer, in bit order at the pitch."""
    bad, prev = [], None
    h = info["axis"] == "H"
    layer, along, across, extent = ("M4", 1, 0, info["width_um"]) if h else ("M5", 0, 1, info["height_um"])
    for i in range(info["bits"]):
        d, q = pins.get("d[%d]" % i), pins.get("q[%d]" % i)
        if not d or not q:
            bad.append("bit %d pin missing in LEF" % i)
            continue
        vd, vq = ((p[1][along] + p[1][along + 2]) / 2 for p in (d, q))
        if d[0] != layer or q[0] != layer or abs(vd - vq) > 1e-4 or d[1][across] > 1e-4 \
                or abs(q[1][across + 2] - extent) > 1e-4:
            bad.append("bit %d pins not opposite: %s %s" % (i, d, q))
        step = -info["pitch_um"] if info["reverse"] else info["pitch_um"]
        if prev is not None and abs(vd - prev - step) > 1e-4:
            bad.append("bit %d out of order/pitch" % i)
        prev = vd
    return bad


def bench(info, work, netlist, tag):
    n, name, rst = info["bits"], info["name"], info["reset_bits"]
    ref = open(os.path.join(work, name + ".v")).read().replace("module %s (" % name, "module ref_strip (")
    open(os.path.join(work, "out", "ref.v"), "w").write(ref)
    rc = ", .rst_n(rst_n)" if rst else ""
    words = (n + 31) // 32
    rnd = "{%s}" % ", ".join(["$urandom"] * words)
    tb = """`timescale 1ps/1ps
module tb;
  reg clk = 0, rst_n = 1; reg [%d:0] d = 0; wire [%d:0] q, qr; integer c, err = 0;
  %s dut (.clk(clk)%s, .d(d), .q(q));
  ref_strip r0 (.clk(clk)%s, .d(d), .q(qr));
  initial begin
    for (c = 0; c < 2000; c = c + 1) begin
      d = c < %d ? (%d'h1 << c) : %s;
      rst_n = ($urandom %% 8) != 0;
      #400 clk = 1; #400;
      if (q !== qr) err = err + 1;
      clk = 0;
    end
    if (err == 0) $display("BENCH PASS 2000 cycles"); else $display("BENCH FAIL %%0d mismatching cycles", err);
    $finish;
  end
endmodule
""" % (n - 1, n - 1, name, rc, rc, n, n, rnd)
    have = open(os.path.join(work, "out", "cells", "liberty_cells.v")).read()
    for stub in sorted({t for t in re.findall(r"(?m)^\s*(\w+_ASAP7_75t_R)\s", open(netlist).read())
                        if re.match(r"(TAPCELL|FILLER)", t)}):
        if "module %s" % stub not in have:
            tb += "module %s;\nendmodule\n" % stub
    open(os.path.join(work, "out", "tb.v"), "w").write(tb)
    exe = os.path.join(work, "out", "tb_%s.vvp" % tag)
    models = [os.path.join(work, "out", "cells", f) for f in sorted(os.listdir(os.path.join(work, "out", "cells"))) if f == "liberty_cells.v"]
    c = subprocess.run(["iverilog", "-g2012", "-o", exe, os.path.join(work, "out", "tb.v"),
                        os.path.join(work, "out", "ref.v"), netlist] + models, capture_output=True, text=True)
    if c.returncode:
        return "COMPILE ERROR " + c.stderr[-500:]
    r = subprocess.run(["vvp", exe], capture_output=True, text=True).stdout
    return next((l for l in r.splitlines() if l.startswith("BENCH")), "NO VERDICT")


def mutants(info, final, work):
    t = open(final).read()
    out = {}
    if info["bits"] > 1:        # two output bits swapped
        a, b = "(q[0])", "(q[1])"
        out["swap_q0_q1"] = t.replace(a, "(__T)").replace(b, a).replace("(__T)", b)
    out["lost_inversion"] = t.replace("INVx2_ASAP7_75t_R", "BUFx2_ASAP7_75t_R", 1)
    paths = {}
    for k, v in out.items():
        assert v != t, "mutant %s changed nothing" % k
        paths[k] = os.path.join(work, "out", "mutant_%s.v" % k)
        open(paths[k], "w").write(v)
    return paths


def usage(info, deffile):
    """Routed + PG length per layer over (tracks x extent), the strip's own share of each layer."""
    text = open(deffile).read()
    dbu = int(re.search(r"UNITS DISTANCE MICRONS (\d+)", text).group(1))
    length = {}
    for sect in ("NETS", "SPECIALNETS"):
        m = re.search(r"(?ms)^%s \d+ ;(.*?)^END %s" % (sect, sect), text)
        for layer, rest in re.findall(r"(?:ROUTED|NEW) (M\d)([^\n;]*)", m.group(1) if m else ""):
            pts = re.findall(r"\( (\S+) (\S+)(?: \S+)? \)", rest)
            last = None
            for x, y in pts:
                p = (last[0] if x == "*" else int(x), last[1] if y == "*" else int(y))
                if last:
                    length[layer] = length.get(layer, 0) + abs(p[0] - last[0]) + abs(p[1] - last[1])
                last = p
    pitch = {"M1": .036, "M2": .036, "M3": .036, "M4": .048, "M5": .048}
    area = info["width_um"] * info["height_um"]
    return {l: round(v / dbu * pitch[l] / area, 4) for l, v in sorted(length.items()) if l in pitch}


def excused(category, cell):
    """Markers that are not the strip's own: inside the bare library flop (same on the cell alone, see README), or a
    supply-grid via array of pdngen (owner 12-25: supply-grid vias are deck-only).  Everything else counts."""
    if category in ("LIG.S.4-5", "V1.S.4"):
        return cell.startswith("DFFHQNx1_")
    return category in ("V2.M3.AUX.2", "V4.M5.AUX.2") and re.match(r"VIA_VIA\d\d_\d+_\d+", cell) is not None


def drc_split(path):
    if not os.path.exists(path):
        return None, None
    own, lib = {}, {}
    for it in re.findall(r"<item>(.*?)</item>", open(path).read(), re.S):
        cat = re.search(r"<category>'?([^<']*)'?</category>", it).group(1)
        cell = re.search(r"<cell>([^<]*)</cell>", it).group(1)
        d = lib if excused(cat, cell) else own
        d[cat] = d.get(cat, 0) + 1
    return own, lib


def main(work):
    info = json.load(open(os.path.join(work, "strip.json")))
    name, o = info["name"], os.path.join(work, "out")
    final = os.path.join(o, name + "_final.v")
    cells = parse(final)
    res = {"connectivity_errors": connectivity(info, cells)[:20],
           "pin_alignment_errors": alignment(info, lef_pins(os.path.join(o, name + ".lef")))[:20],
           "bench": bench(info, work, final, "good")}
    res["mutants"] = {k: {"bench": bench(info, work, p, k), "connectivity_errors": len(connectivity(info, parse(p)))}
                      for k, p in mutants(info, final, work).items()}
    rpt = os.path.join(o, "route_drc.rpt")
    res["route_drc"] = open(rpt).read().count("violation type") if os.path.exists(rpt) else None
    for k in ("asap7", "m1v1"):
        res["klayout_%s_own" % k], res["klayout_%s_excused" % k] = drc_split(os.path.join(o, "drc_%s.lyrdb" % k))
    libs = [c for c in ("tt", "ff", "ss") if os.path.exists(os.path.join(o, "%s_%s.lib" % (name, c)))]
    res["libs"] = libs
    lib_tt = os.path.join(o, name + "_tt.lib")
    if os.path.exists(lib_tt):
        ins = re.search(r"max_clock_tree_path.*?values\s*\(\s*\"?([\d.]+)", open(lib_tt).read(), re.S)
        info["clock_insertion_ps_tt"] = float(ins.group(1)) if ins else None
    ok = (not res["connectivity_errors"] and not res["pin_alignment_errors"] and res["bench"].startswith("BENCH PASS")
          and all(m["bench"].startswith("BENCH FAIL") and m["connectivity_errors"] for m in res["mutants"].values())
          and res["route_drc"] == 0 and res["klayout_asap7_own"] == {} and res["klayout_m1v1_own"] == {}
          and libs == ["tt", "ff", "ss"])
    res["PASS"] = ok
    info["used_track_fraction"] = usage(info, os.path.join(o, name + ".def"))
    info["obstruction_layers"] = sorted(info["used_track_fraction"])
    json.dump(info, open(os.path.join(work, "strip.json"), "w"), indent=1)
    json.dump(res, open(os.path.join(o, "check.json"), "w"), indent=1)
    print(json.dumps(res))
    print(json.dumps(info["used_track_fraction"]))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
