#!/usr/bin/env python3
"""Parent trial: strips bound as hard macros in a parent, on the kv_leaf t1 ft5/ft6/ft7 hop (70 b, W face -> N face).

The parent is the window x[0,900] y[1000,1278.72] of the leaf outline (1442.88 x 1278.72), pins at the plan's face
windows (plan t30kv9b).  Each bus has three strips: two H strips eastward and one reversed V strip northward.
  parent_trial.py gen STRIPROOT DIR   write parent netlist, build.tcl, models
  parent_trial.py check DIR           connectivity of the routed netlist, bench (planted mutant), DRC
STRIPROOT holds ot_regstrip_h70_p240/ and ot_regstrip_v70_p192r/ already built and checked by flow.sh."""
import json, os, re, subprocess, sys
import check

N = 70
HN, VN = "ot_regstrip_h70_p240", "ot_regstrip_v70_p192r"
BUSES = ("ft5", "ft6", "ft7")
WIN_W = {"ft5": 167.168, "ft6": 185.408, "ft7": 203.648}      # W face y window start, parent frame (plan y - 1000)
WIN_N = {"ft5": 767.616, "ft6": 785.856, "ft7": 804.288}      # N face x window start
ROWS_AT = {"ft5": 77, "ft6": 86, "ft7": 95}                    # H strip origin y = n * 2.16 (row and M4 track phase)
W, H = 900.072, 278.64


def layout(root):
    h = json.load(open(os.path.join(root, HN, "strip.json")))
    v = json.load(open(os.path.join(root, VN, "strip.json")))
    insts, pins = {}, {"clk": ("M4", 0.0, 100.02)}
    for b in BUSES:
        oy = round(ROWS_AT[b] * 2.16, 4)
        ox = round(int((WIN_N[b] - v["x0_um"]) / 0.432) * 0.432, 4)
        insts["u_%s_s1" % b] = (HN, 259.2, oy)
        insts["u_%s_s2" % b] = (HN, 518.4, oy)
        insts["u_%s_s3" % b] = (VN, ox, 233.28)
        for i in range(N):
            y = round(0.012 + round((WIN_W[b] + i * 0.24 - 0.012) / 0.048) * 0.048, 4)
            x = round(ox + v["x0_um"] + (N - 1 - i) * v["pitch_um"], 4)      # south-most bit turns outermost (east)
            pins["d_%s[%d]" % (b, i)] = ("M4", 0.0, y)
            pins["q_%s[%d]" % (b, i)] = ("M5", x, H)
    return h, v, insts, pins


def verilog():
    ports = ["clk"] + ["d_" + b for b in BUSES] + ["q_" + b for b in BUSES]
    out = ["module strip_parent_trial (%s);" % ", ".join(ports), "  input clk;"]
    out += ["  input [%d:0] d_%s;" % (N - 1, b) for b in BUSES] + ["  output [%d:0] q_%s;" % (N - 1, b) for b in BUSES]
    for b in BUSES:
        out += ["  wire [%d:0] %s_a, %s_b;" % (N - 1, b, b)]
        out += ["  %s u_%s_s1 (.clk(clk), .d(d_%s), .q(%s_a));" % (HN, b, b, b),
                "  %s u_%s_s2 (.clk(clk), .d(%s_a), .q(%s_b));" % (HN, b, b, b),
                "  %s u_%s_s3 (.clk(clk), .d(%s_b), .q(q_%s));" % (VN, b, b, b)]
    return "\n".join(out + ["endmodule", ""])


def behav():
    ports = ["clk"] + ["d_" + b for b in BUSES] + ["q_" + b for b in BUSES]
    out = ["module ref_parent (%s);" % ", ".join(ports), "  input clk;"]
    for b in BUSES:
        out += ["  input [69:0] d_%s; output reg [69:0] q_%s; reg [69:0] a_%s, b_%s;" % (b, b, b, b),
                "  always @(posedge clk) begin a_%s <= d_%s; b_%s <= a_%s; q_%s <= b_%s; end" % (b, b, b, b, b, b)]
    return "\n".join(out + ["endmodule", ""])


def control_tcl(tcl):
    """The same parent without strips: their gates are linked flat and placed by the tool (same pins, supply, route)."""
    out = []
    for line in tcl.split("\n"):
        if "read_lef /s/" in line or "read_liberty /s/" in line or line.startswith("set i [$blk findInst"):
            continue
        if line.startswith(("define_pdn_grid -name strips", "add_pdn_connect -grid strips")):
            continue
        if line.startswith("read_verilog"):
            out.append("read_verilog /w/control.v")
            continue
        out.append(line)
        if line == "set_dont_use {*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*}":
            out += ["set_wire_rc -signal -layer M4", "global_placement -density 0.6", "detailed_placement"]
    return "\n".join(out)


def control_verilog(root):
    mods = []
    for s in (HN, VN):
        text = open(os.path.join(root, s, s + "_gate.v")).read()
        mods.append(re.sub(r"(?m)^\s*TAPCELL_\w+ \w+ \(\);\n", "", text))
    return verilog() + "".join(mods)


def build_tcl(insts, pins):
    t = ["set P /OpenROAD-flow-scripts/flow/platforms/asap7", "set ::env(PLATFORM_DIR) $P",
         "read_lef $P/lef/asap7_tech_1x_201209.lef", "read_lef $P/lef/asap7sc7p5t_28_R_1x_220121a.lef",
         "read_lef /s/%s/out/%s.lef" % (HN, HN), "read_lef /s/%s/out/%s.lef" % (VN, VN),
         "source /w/libs_TT.tcl",
         "read_liberty /s/%s/out/%s_tt.lib" % (HN, HN), "read_liberty /s/%s/out/%s_tt.lib" % (VN, VN),
         "read_verilog /w/parent.v", "link_design strip_parent_trial",
         "initialize_floorplan -die_area {0 0 %s %s} -core_area {1.08 1.08 %.3f %.3f} -site asap7sc7p5t" % (W, H, W - 1.08, H - 1.08),
         "source $P/openRoad/make_tracks.tcl",
         "set blk [ord::get_db_block]", "set u [$blk getDbUnitsPerMicron]", "set tech [ord::get_db_tech]",
         "proc um {v} { global u; return [expr {round($v * $u)}] }",
         "proc pin {name layer xa ya xb yb} { global blk tech",
         "  set bp [odb::dbBPin_create [$blk findBTerm $name]]",
         "  odb::dbBox_create $bp [$tech findLayer $layer] [um $xa] [um $ya] [um $xb] [um $yb]",
         "  $bp setPlacementStatus FIRM }"]
    for name, (layer, x, y) in pins.items():
        if layer == "M4":
            t.append("pin {%s} M4 0 %.4f 0.2 %.4f" % (name, y - 0.012, y + 0.012))
        else:
            t.append("pin {%s} M5 %.4f %.4f %.4f %s" % (name, x - 0.012, H - 0.2, x + 0.012, H))
    for name, (master, x, y) in insts.items():
        t.append("set i [$blk findInst %s]; $i setOrient R0; $i setLocation [um %s] [um %s]; $i setPlacementStatus FIRM" % (name, x, y))
    t += ["cut_rows -halo_width_x 0.54 -halo_width_y 0.27",
          "tapcell -distance 25 -tapcell_master TAPCELL_ASAP7_75t_R -endcap_master TAPCELL_ASAP7_75t_R",
          "add_global_connection -net VDD -inst_pattern {.*} -pin_pattern {^VDD$} -power",
          "add_global_connection -net VSS -inst_pattern {.*} -pin_pattern {^VSS$} -ground",
          "global_connect", "set_voltage_domain -name CORE -power VDD -ground VSS",
          "define_pdn_grid -name top -voltage_domains CORE -pins {M6}",
          "add_pdn_stripe -grid top -layer M1 -width 0.018 -pitch 0.54 -offset 0 -followpins",
          "add_pdn_stripe -grid top -layer M2 -width 0.018 -pitch 0.54 -offset 0 -followpins",
          "add_pdn_stripe -grid top -layer M5 -width 0.12 -spacing 0.072 -pitch 21.6 -offset 0.300",
          "add_pdn_stripe -grid top -layer M6 -width 0.288 -spacing 0.096 -pitch 5.4 -offset 0.513",
          "add_pdn_connect -grid top -layers {M1 M2}", "add_pdn_connect -grid top -layers {M2 M5}",
          "add_pdn_connect -grid top -layers {M5 M6}",
          "define_pdn_grid -name strips -voltage_domains CORE -macro -default -halo {0.54 0.27 0.54 0.27}",
          "add_pdn_connect -grid strips -layers {M5 M6}",
          "pdngen",
          "source $P/setRC.tcl",
          "create_clock -name clk -period 833 [get_ports clk]",
          "set_clock_uncertainty -setup 60 [get_clocks clk]", "set_clock_uncertainty -hold 25 [get_clocks clk]",
          "set_dont_use {*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*}",
          "set_wire_rc -signal -layer M4", "set_wire_rc -clock -layer M5",
          "clock_tree_synthesis -buf_list {BUFx2_ASAP7_75t_R BUFx4_ASAP7_75t_R BUFx8_ASAP7_75t_R} -root_buf BUFx8_ASAP7_75t_R",
          "set_propagated_clock [get_clocks clk]",
          "estimate_parasitics -placement",
          "repair_design",
          "detailed_placement",
          "estimate_parasitics -placement",
          "repair_timing -hold -hold_margin 5",
          "detailed_placement",
          "check_placement -verbose",
          "filler_placement {FILLERxp5_ASAP7_75t_R FILLER_ASAP7_75t_R}",
          "set_routing_layers -signal M2-M7 -clock M2-M7", "set_thread_count 16",
          "global_route", "source /w/m1v1_route_rules.tcl",
          "detailed_route -output_drc /w/out/route_drc.rpt -droute_end_iter 40",
          "check_power_grid -net VDD", "check_power_grid -net VSS",
          "write_db /w/out/parent.odb", "write_def /w/out/parent.def", "write_verilog /w/out/parent_final.v",
          "extract_parasitics -ext_model_file $P/rcx_patterns.rules", "write_spef /w/out/parent.spef",
          "puts STRIP-BUILD-DONE", "exit"]
    return "\n".join(t) + "\n"


def model_tcl(corner):
    c = corner.lower()
    return "\n".join([
        "source /w/libs_%s.tcl" % corner,
        "read_liberty /s/%s/out/%s_%s.lib" % (HN, HN, c), "read_liberty /s/%s/out/%s_%s.lib" % (VN, VN, c),
        "read_db /w/out/parent.odb",
        "create_clock -name clk -period 833 [get_ports clk]", "set_propagated_clock [get_clocks clk]",
        "set_clock_uncertainty -setup 60 [get_clocks clk]", "set_clock_uncertainty -hold 25 [get_clocks clk]",
        "read_spef /w/out/parent.spef",
        "puts REG2REG", "report_worst_slack -max", "report_worst_slack -min",
        "report_checks -path_delay max -format summary -path_group clk",
        "report_clock_skew -setup", "report_clock_skew -hold", "report_check_types -max_slew -max_capacitance -violators",
        "exit"]) + "\n"


def gen(root, d, control=False):
    _, _, insts, pins = layout(root)
    os.makedirs(os.path.join(d, "out", "cells"), exist_ok=True)

    def put(f, text):
        open(os.path.join(d, f), "w").write(text)

    put("parent.v", verilog())
    put("build.tcl", control_tcl(build_tcl(insts, pins)) if control else build_tcl(insts, pins))
    if control:
        put("control.v", control_verilog(root))
    put("out/ref.v", behav())
    for c in ("TT", "FF"):
        put("libs_%s.tcl" % c, open(os.path.join(root, HN, "libs_%s.tcl" % c)).read())
        put("model_%s.tcl" % c, model_tcl(c))
    put("parent.json", json.dumps(dict(die_um=[W, H], macros=insts), indent=1))


def connectivity(netlist):
    """Every bit: port -> (buffers) -> s1.d ; s1.q -> s2.d ; s2.q -> s3.d ; s3.q -> port; every strip clk from clk."""
    text = open(netlist).read()
    drv, macro = {}, {}
    for typ, inst, body in re.findall(r"(?m)^\s*(\w+)\s+(\\\S+\s|\w+)\s*\((.*?)\);", text, re.S):
        if typ == "module":
            continue
        inst = inst.strip()
        conns = {p: w.strip() for p, w in re.findall(r"\.(\w+)\(((?:[^()]|\([^()]*\))*)\)", body)}
        if typ in (HN, VN):
            macro[inst] = conns
        elif "Y" in conns:
            drv[conns["Y"]] = (typ, conns.get("A"))
    assigns = dict((a.strip(), b.strip()) for a, b in re.findall(r"(?m)^\s*assign ([^=]+)=([^;]+);", text))

    def bits(expr):
        expr = expr.strip()
        if expr.startswith("{"):                       # MSB first
            return [b for part in expr[1:-1].split(",") for b in bits(part)]
        if "[" in expr or expr.startswith("\\"):
            return [expr]
        return ["%s[%d]" % (expr, i) for i in range(N - 1, -1, -1)]

    def root(net):
        while True:
            if net in assigns:
                net = assigns[net]
            elif net in drv and drv[net][0].startswith(("BUF", "HB")):
                net = drv[net][1]
            else:
                return net

    qnet = {}
    for inst, c in macro.items():
        for k, net in enumerate(bits(c["q"])):
            qnet[net] = (inst, N - 1 - k)
    bad = []
    for b in BUSES:
        for s in (1, 2, 3):
            c = macro["u_%s_s%d" % (b, s)]
            if root(c["clk"]) != "clk":
                bad.append("%s s%d clock" % (b, s))
            for k, net in enumerate(bits(c["d"])):
                i, r = N - 1 - k, root(net)
                ok = r == "d_%s[%d]" % (b, i) if s == 1 else qnet.get(r) == ("u_%s_s%d" % (b, s - 1), i)
                if not ok:
                    bad.append("%s s%d d[%d] from %s" % (b, s, i, r))
        for i in range(N):
            if qnet.get(root("q_%s[%d]" % (b, i))) != ("u_%s_s3" % b, i):
                bad.append("q_%s[%d]" % (b, i))
    return bad


def bench(root, d, netlist, tag):
    out = os.path.join(d, "out")
    tb = ["`timescale 1ps/1ps", "module tb;", "  reg clk = 0; integer c, err = 0;"]
    for b in BUSES:
        tb += ["  reg [69:0] d_%s = 0; wire [69:0] q_%s, r_%s;" % (b, b, b)]
    conns = lambda p: ".clk(clk), " + ", ".join(".d_%s(d_%s), .q_%s(%s_%s)" % (b, b, b, p, b) for b in BUSES)
    tb += ["  strip_parent_trial dut (%s);" % conns("q"), "  ref_parent r0 (%s);" % conns("r"), "  initial begin",
           "    for (c = 0; c < 500; c = c + 1) begin"]
    tb += ["      d_%s = c < 70 ? (70'h1 << c) : {$urandom, $urandom, $urandom};" % b for b in BUSES]
    tb += ["      #400 clk = 1; #400;"]
    tb += ["      if (c > 3 && q_%s !== r_%s) err = err + 1;" % (b, b) for b in BUSES]
    tb += ["      clk = 0;", "    end", '    if (err == 0) $display("BENCH PASS 500 cycles"); else $display("BENCH FAIL %0d", err);',
           "    $finish;", "  end", "endmodule"]
    used = {t for t in re.findall(r"(?m)^\s*((?:TAPCELL|FILLER)\w*)\s", open(netlist).read())}
    used |= {t for s in (HN, VN) for t in re.findall(r"(?m)^\s*((?:TAPCELL|FILLER)\w*)\s",
                                                     open(os.path.join(root, s, "out", s + "_final.v")).read())}
    tb += ["module %s;\nendmodule" % t for t in sorted(used)]
    open(os.path.join(out, "tb.v"), "w").write("\n".join(tb) + "\n")
    exe = os.path.join(out, "tb_%s.vvp" % tag)
    files = [netlist, os.path.join(out, "tb.v"), os.path.join(out, "ref.v"),
             os.path.join(root, HN, "out", "cells", "liberty_cells.v")]
    files += [os.path.join(root, s, "out", s + "_final.v") for s in (HN, VN)]
    c = subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", exe] + files, capture_output=True, text=True)
    if c.returncode:
        return "COMPILE ERROR " + c.stderr[-400:]
    r = subprocess.run(["vvp", exe], capture_output=True, text=True).stdout
    return next((l for l in r.splitlines() if l.startswith("BENCH")), "NO VERDICT")


def mutate(text):
    """Planted fault: two bits of one inter-stage bus crossed (routed netlists write the bus as a concatenation)."""
    mut, n = re.subn(r"(\.d\(\{\s*)(ft5_a\[\d+\])(\s*,\s*)(ft5_a\[\d+\])", r"\1\4\3\2", text, count=1)
    if n:
        return mut
    return text.replace(".d(ft5_a)", ".d({ft5_a[68], ft5_a[69], ft5_a[67:0]})", 1)


def run_check(root, d):
    out = os.path.join(d, "out")
    final = os.path.join(out, "parent_final.v")
    res = {"connectivity_errors": connectivity(final)[:12], "bench": bench(root, d, final, "good")}
    text = open(final).read()
    mut = mutate(text)
    if mut == text:
        res["mutant"] = "NOT APPLIED"
    else:
        p = os.path.join(out, "mutant.v")
        open(p, "w").write(mut)
        res["mutant"] = dict(bench=bench(root, d, p, "mutant"), connectivity_errors=len(connectivity(p)))
    rpt = os.path.join(out, "route_drc.rpt")
    res["route_drc"] = open(rpt).read().count("violation type") if os.path.exists(rpt) else None
    v = os.path.join(d, "mdrc", "verdict.json")
    v = json.load(open(v)) if os.path.exists(v) else {}
    res["merged_drc"] = {k: v.get(k) for k in ("verdict", "gating_categories", "new_parent")}
    res["klayout_m1v1_own"], res["klayout_m1v1_excused"] = check.drc_split(os.path.join(out, "drc_m1v1.lyrdb"))
    res["PASS"] = (not res["connectivity_errors"] and res["bench"].startswith("BENCH PASS") and isinstance(res["mutant"], dict)
                   and res["mutant"]["bench"].startswith("BENCH FAIL") and res["mutant"]["connectivity_errors"] > 0
                   and res["route_drc"] == 0 and res["merged_drc"]["verdict"] == "PASS" and res["klayout_m1v1_own"] == {})
    json.dump(res, open(os.path.join(out, "check.json"), "w"), indent=1)
    print(json.dumps(res))
    return 0 if res["PASS"] else 1


if __name__ == "__main__":
    if sys.argv[1] == "gen":
        gen(sys.argv[2], sys.argv[3], "--control" in sys.argv[4:])
    else:
        sys.exit(run_check(sys.argv[2], sys.argv[3]))
