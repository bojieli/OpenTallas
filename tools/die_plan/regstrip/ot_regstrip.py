#!/usr/bin/env python3
"""Hardened register-strip tile generator (station pile-up fix, by construction).

One flop stage q <= d for N bits.  axis H: d on the W face, q on the E face, M4 pins, bit i at y0 + i*pitch on both
faces (ascending from the south).  axis V: d on S, q on N, M5 pins, ascending from the west.  Every cell is placed FIRM
by this script (no placer): FFs fold into the columns beside their own pin, a fixed buffer tree distributes the clock.
The script writes the gate netlist, the OpenROAD build script and strip.json; flow.sh routes and checks them.
"""
import argparse, json, math, os

V = "_ASAP7_75t_R"
WIDTH = {"DFFHQNx1": 1.080, "INVx2": 0.216, "AND2x2": 0.324, "BUFx4": 0.378, "BUFx8": 0.648, "TAPCELL": 0.108}
SITE, ROW, MARGIN = 0.054, 0.270, 0.270
GAP = 0.216                       # free space between neighbouring columns (pin access, routing)
CLKW = 1.512                      # clock column: two buffer sub-columns
VROWS = 22                        # axis V height floor (6.48 um): a parent M6 pair at 5.4 um pitch always crosses it
VMARGIN = 0.800                   # axis V: the supply stripe pairs live west and east of the pins
LEAF, MID = 16, 8                 # flops per leaf buffer, leaf buffers per mid buffer
MAXBITS = 512
TRACK_OFF, TRACK = 0.012, 0.048   # M4 y tracks and M5 x tracks


def snap(v, grid=SITE):
    return round(math.ceil(v / grid - 1e-6) * grid, 4)


def plan(bits, pitch, axis="H", reset_bits=(), reverse=False, name=None, y0=None):
    if not 1 <= bits <= MAXBITS:
        raise ValueError("bits must be 1..%d; split a wider bus into several tiles" % MAXBITS)
    n = round(pitch / TRACK)
    if n < 2 or abs(n * TRACK - pitch) > 1e-9:
        raise ValueError("pitch must be a multiple of 0.048 um and at least 0.096")
    if axis not in ("H", "V"):
        raise ValueError("axis is H (W->E) or V (S->N)")
    reset = sorted(set(reset_bits))
    if reset and not 0 <= reset[0] <= reset[-1] < bits:
        raise ValueError("reset bit out of range")
    name = name or "ot_regstrip_%s%d_p%d" % (axis.lower(), bits, round(pitch * 1000))
    if axis == "V":
        return plan_v(bits, pitch, reset, reverse, name, y0)
    y0 = y0 if y0 is not None else 0.300
    k0 = (y0 - TRACK_OFF) / TRACK
    if abs(k0 - round(k0)) > 1e-6 or y0 < MARGIN:
        raise ValueError("y0 must be on an M4 track (0.012 + n*0.048) and >= 0.270")
    ypin = [round(y0 + (bits - 1 - i if reverse else i) * pitch, 4) for i in range(bits)]
    row = [int((y - MARGIN + 1e-6) / ROW) for y in ypin]
    nrows = max(row) + 1
    seen, col = {}, [0] * bits
    for i in sorted(range(bits), key=lambda i: ypin[i]):
        col[i] = seen.get(row[i], 0)
        seen[row[i]] = col[i] + 1
    ncol = max(seen.values())
    andw = WIDTH["AND2x2"] + SITE if reset else 0.0
    slot = snap(andw + WIDTH["DFFHQNx1"] + WIDTH["INVx2"] + GAP)
    left = (ncol + 1) // 2
    x = MARGIN + WIDTH["TAPCELL"] + 2 * SITE      # first slot
    colx = []
    for c in range(ncol):
        if c == left:
            clkx = x
            x = snap(x + CLKW)
        colx.append(x)
        x = snap(x + slot)
    if left >= ncol:
        clkx = x
        x = snap(x + CLKW)
    rtap = snap(x + 2 * SITE)
    core_x1 = snap(rtap + WIDTH["TAPCELL"])
    width = round(core_x1 + MARGIN, 4)
    height = round(2 * MARGIN + nrows * ROW, 4)

    cells, nets = [], {}          # cells: (inst, type, {pin: net}, x, row)
    order = sorted(range(bits), key=lambda i: ypin[i])
    occupied = {}

    def clock_cell(inst, typ, pins, sub, want):
        for d in range(nrows):
            for r in (want + d, want - d):
                if 0 <= r < nrows and (sub, r) not in occupied:
                    occupied[(sub, r)] = inst
                    cells.append((inst, typ, pins, snap(clkx + sub * 0.756 + SITE), r))
                    return r
        raise RuntimeError("clock column full")

    def tree(port, pre, members, sub_leaf):
        """Fixed two-level buffer tree from `port`; returns {bit: leaf net}."""
        leaf_of, leaves = {}, []
        for g in range(0, len(members), LEAF):
            grp = members[g:g + LEAF]
            leaves.append((len(leaves), row[grp[len(grp) // 2]]))
            for i in grp:
                leaf_of[i] = "%s_l%d" % (pre, len(leaves) - 1)
        mids = []
        if len(leaves) > 1:
            for g in range(0, len(leaves), MID):
                grp = leaves[g:g + MID]
                mids.append((len(mids), grp[len(grp) // 2][1]))
        src = port
        if len(mids) > 1:
            src = pre + "_root"
            clock_cell("u_%s_root" % pre, "BUFx8", {"A": port, "Y": src}, 1, mids[len(mids) // 2][1])
        for m, r in mids:
            clock_cell("u_%s_mid%d" % (pre, m), "BUFx8", {"A": src, "Y": "%s_m%d" % (pre, m)}, 1, r)
        for l, r in leaves:
            clock_cell("u_%s_leaf%d" % (pre, l), "BUFx4",
                       {"A": "%s_m%d" % (pre, l // MID) if mids else port, "Y": "%s_l%d" % (pre, l)}, sub_leaf, r)
        return leaf_of

    ck = tree("clk", "ck", order, 0)
    rs = tree("rst_n", "rn", [i for i in order if i in set(reset)], 0) if reset else {}
    for i in range(bits):
        x, r = colx[col[i]], row[i]
        d = "d[%d]" % i
        if reset:
            if i in rs:
                cells.append(("u_and%d" % i, "AND2x2", {"A": d, "B": rs[i], "Y": "g%d" % i}, x, r))
                d = "g%d" % i
            x = snap(x + andw)
        cells.append(("u_ff%d" % i, "DFFHQNx1", {"D": d, "CLK": ck[i], "QN": "qn%d" % i}, x, r))
        cells.append(("u_inv%d" % i, "INVx2", {"A": "qn%d" % i, "Y": "q[%d]" % i}, snap(x + WIDTH["DFFHQNx1"]), r))
    for r in range(nrows):
        cells.append(("u_tapl%d" % r, "TAPCELL", {}, MARGIN, r))
        cells.append(("u_tapr%d" % r, "TAPCELL", {}, rtap, r))

    ckx = round(TRACK_OFF + round((clkx + CLKW / 2 - TRACK_OFF) / TRACK) * TRACK, 4)
    pins = [("d[%d]" % i, "INPUT", "M4", 0.0, ypin[i]) for i in range(bits)]
    pins += [("q[%d]" % i, "OUTPUT", "M4", width, ypin[i]) for i in range(bits)]
    pins.append(("clk", "INPUT", "M5", ckx, 0.0))
    if reset:
        pins.append(("rst_n", "INPUT", "M5", round(ckx + 4 * TRACK, 4), 0.0))
    info = dict(name=name, bits=bits, axis=axis, pitch_um=pitch, bit_pitch_um=pitch, reverse=reverse,
                reset_bits=reset, width_um=width, height_um=height, rows=nrows, ff_columns=ncol, pin_layer="M4",
                pin_width_um=0.024, bit0_offset_um=ypin[0], y0_um=y0, d_face="W", q_face="E",
                clk_pin=dict(layer="M5", face="S", x_um=ckx, y_um=0.0),
                clock_levels=1 + len({c[0][:7] for c in cells if c[0].startswith(("u_ck_mid", "u_ck_root"))}),
                core_x_um=[MARGIN, core_x1], clk_column_x_um=clkx, cells=len(cells))
    return info, cells, pins


def plan_v(bits, pitch, reset, reverse, name, x0):
    """Flow S->N.  Bit i has its d pin (S) and q pin (N) at x0 + i*pitch; its flop sits in the slot under that x, one bit
    per row.  Two rows in the middle carry the clock (and reset) buffers; the clock pin is on the W face (M4)."""
    x0 = x0 if x0 is not None else 0.828            # first M5 track that clears the west supply stripes
    k0 = (x0 - TRACK_OFF) / TRACK
    if abs(k0 - round(k0)) > 1e-6 or x0 < VMARGIN:
        raise ValueError("x0 must be on an M5 track (0.012 + n*0.048) and >= %.3f" % VMARGIN)
    xpin = [round(x0 + (bits - 1 - i if reverse else i) * pitch, 4) for i in range(bits)]
    andw = WIDTH["AND2x2"] + SITE if reset else 0.0
    slot = snap(andw + WIDTH["DFFHQNx1"] + WIDTH["INVx2"] + GAP)
    xs = snap(MARGIN + WIDTH["TAPCELL"] + 2 * SITE)
    order = sorted(range(bits), key=lambda i: xpin[i])
    slots = {}
    for i in order:
        slots.setdefault(int((xpin[i] - xs) / slot), []).append(i)
    k = max(len(m) for m in slots.values())
    half = (k + 1) // 2
    nrows = max(k + 2, VROWS)
    frow = lambda n: n if n < half else n + 2       # flop rows skip the two clock rows
    rtap = snap(max(xs + (max(slots) + 1) * slot, max(xpin) + VMARGIN - MARGIN - WIDTH["TAPCELL"]))
    core_x1 = snap(rtap + WIDTH["TAPCELL"])
    width, height = round(core_x1 + MARGIN, 4), round(2 * MARGIN + nrows * ROW, 4)
    sx = {s: round(xs + s * slot, 4) for s in slots}
    names = sorted(slots)
    cells = []

    def tree(port, pre, members):
        leaf_of, leaves = {}, []
        for s in names:
            grp = [i for i in slots[s] if i in members]
            if grp:
                leaves.append((len(leaves), s))
                for i in grp:
                    leaf_of[i] = "%s_l%d" % (pre, len(leaves) - 1)
        mids = [leaves[g:g + MID] for g in range(0, len(leaves), MID)] if len(leaves) > 1 else []
        src = port
        base = 0.0 if pre == "ck" else 0.756       # reset tree beside the clock tree
        if len(mids) > 1:
            src = pre + "_root"
            # the first slot holds no mid buffer when there are two or more (mids sit mid-group)
            cells.append(("u_%s_root" % pre, "BUFx8", {"A": port, "Y": src}, snap(sx[names[0]] + base), half + 1))
        for m, grp in enumerate(mids):
            cells.append(("u_%s_mid%d" % (pre, m), "BUFx8", {"A": src, "Y": "%s_m%d" % (pre, m)},
                          snap(sx[grp[len(grp) // 2][1]] + base), half + 1))
        for l, s in leaves:
            cells.append(("u_%s_leaf%d" % (pre, l), "BUFx4",
                          {"A": "%s_m%d" % (pre, l // MID) if mids else port, "Y": "%s_l%d" % (pre, l)},
                          snap(sx[s] + base), half))
        return leaf_of

    ck = tree("clk", "ck", set(range(bits)))
    rs = tree("rst_n", "rn", set(reset)) if reset else {}
    for s in names:
        for n, i in enumerate(slots[s]):
            x, r, d = sx[s], frow(n), "d[%d]" % i
            if reset:
                if i in rs:
                    cells.append(("u_and%d" % i, "AND2x2", {"A": d, "B": rs[i], "Y": "g%d" % i}, x, r))
                    d = "g%d" % i
                x = snap(x + andw)
            cells.append(("u_ff%d" % i, "DFFHQNx1", {"D": d, "CLK": ck[i], "QN": "qn%d" % i}, x, r))
            cells.append(("u_inv%d" % i, "INVx2", {"A": "qn%d" % i, "Y": "q[%d]" % i}, snap(x + WIDTH["DFFHQNx1"]), r))
    for r in range(nrows):
        cells.append(("u_tapl%d" % r, "TAPCELL", {}, MARGIN, r))
        cells.append(("u_tapr%d" % r, "TAPCELL", {}, rtap, r))
        for n, s in enumerate(names[12::12]):       # tap spacing under 25 um: in the free space after a slot
            cells.append(("u_tapm%d_%d" % (n, r), "TAPCELL", {}, snap(sx[s] - 2 * SITE), r))
    cky = round(TRACK_OFF + round((MARGIN + (half + 0.5) * ROW - TRACK_OFF) / TRACK) * TRACK, 4)
    pins = [("d[%d]" % i, "INPUT", "M5", xpin[i], 0.0) for i in range(bits)]
    pins += [("q[%d]" % i, "OUTPUT", "M5", xpin[i], height) for i in range(bits)]
    pins.append(("clk", "INPUT", "M4", 0.0, cky))
    if reset:
        pins.append(("rst_n", "INPUT", "M4", 0.0, round(cky + 4 * TRACK, 4)))
    info = dict(name=name, bits=bits, axis="V", pitch_um=pitch, bit_pitch_um=pitch, reverse=reverse,
                reset_bits=reset, width_um=width, height_um=height, rows=nrows, ff_columns=len(slots),
                pin_layer="M5", pin_width_um=0.024, bit0_offset_um=xpin[0], x0_um=x0, d_face="S", q_face="N",
                clk_pin=dict(layer="M4", face="W", x_um=0.0, y_um=cky), core_x_um=[MARGIN, core_x1], cells=len(cells))
    return info, cells, pins


def gate_verilog(info, cells):
    n, name = info["bits"], info["name"]
    ports = ["clk"] + (["rst_n"] if info["reset_bits"] else []) + ["d", "q"]
    out = ["module %s (%s);" % (name, ", ".join(ports)), "  input clk;"]
    if info["reset_bits"]:
        out.append("  input rst_n;")
    out += ["  input [%d:0] d;" % (n - 1), "  output [%d:0] q;" % (n - 1)]
    wires = sorted({w for c in cells for w in c[2].values() if not (w in ("clk", "rst_n") or "[" in w)})
    out += ["  wire %s;" % w for w in wires]
    for inst, typ, pins, _, _ in cells:
        out.append("  %s%s %s (%s);" % (typ, V if typ != "TAPCELL" else V, inst,
                                        ", ".join(".%s(%s)" % p for p in pins.items())))
    return "\n".join(out + ["endmodule", ""])


def behav_verilog(info):
    n, name, rst = info["bits"], info["name"], info["reset_bits"]
    mask = sum(1 << i for i in rst)
    ports = "clk, " + ("rst_n, " if rst else "") + "d, q"
    body = ("    q <= rst_n ? d : (d & ~%d'h%x);" % (n, mask)) if rst else "    q <= d;"
    return "\n".join(["module %s (%s);" % (name, ports), "  input clk;"] + (["  input rst_n;"] if rst else []) +
                     ["  input [%d:0] d;" % (n - 1), "  output reg [%d:0] q;" % (n - 1),
                      "  always @(posedge clk)", body, "endmodule", ""])


def obstructions(info, pins):
    """Signal wires only on every other (or the pin) track: then no two wires lie on adjacent 48 nm tracks, a rule
    family (M4.S.3/4/5) the router does not check.  H: M4 pin tracks only.  V: M5 pin tracks only, M4 even tracks."""
    W, H = info["width_um"], info["height_um"]
    out = []
    pin_layer = info["pin_layer"]
    on = {round(1000 * (p[4] if pin_layer == "M4" else p[3])) for p in pins if p[2] == pin_layer and p[1] != "CLOCK"
          and p[0].startswith(("d[", "q["))}
    n, v = 0, TRACK_OFF
    while v < (H if pin_layer == "M4" else W):
        if round(1000 * v) not in on:
            if pin_layer == "M4":
                out.append("block M4 0 %.4f %s %.4f" % (v - 0.004, W, v + 0.004))
            else:
                out.append("block M5 %.4f 0 %.4f %s" % (v - 0.004, v + 0.004, H))
        n += 1
        v = round(TRACK_OFF + n * TRACK, 4)
    if pin_layer == "M5":
        clk_y = [p[4] for p in pins if p[2] == "M4"]
        n, v = 0, TRACK_OFF
        while v < H:
            if n % 2 and all(abs(v - c) > 1e-4 for c in clk_y):
                out.append("block M4 0 %.4f %s %.4f" % (v - 0.004, W, v + 0.004))
            n += 1
            v = round(TRACK_OFF + n * TRACK, 4)
    return out


def build_tcl(info, cells, pins):
    W, H, x0, x1 = info["width_um"], info["height_um"], *info["core_x_um"]
    y1 = round(H - MARGIN, 4)
    t = ["set P /OpenROAD-flow-scripts/flow/platforms/asap7",
         "set ::env(PLATFORM_DIR) $P",
         "read_lef $P/lef/asap7_tech_1x_201209.lef",
         "read_lef $P/lef/asap7sc7p5t_28_R_1x_220121a.lef",
         "source /w/libs_TT.tcl",
         "read_verilog /w/%s_gate.v" % info["name"],
         "link_design %s" % info["name"],
         "initialize_floorplan -die_area {0 0 %s %s} -core_area {%s %s %s %s} -site asap7sc7p5t" % (W, H, x0, MARGIN, x1, y1),
         "source $P/openRoad/make_tracks.tcl",
         "set blk [ord::get_db_block]",
         "set u [$blk getDbUnitsPerMicron]",
         "proc um {v} { global u; return [expr {round($v * $u)}] }",
         "set orient {}",
         "foreach r [$blk getRows] { dict set orient [lindex [$r getOrigin] 1] [$r getOrient] }",
         "proc place {name x row} { global blk orient; set i [$blk findInst $name]; set y [um [expr {%s + $row * %s}]]" % (MARGIN, ROW),
         "  $i setOrient [dict get $orient $y]; $i setLocation [um $x] $y; $i setPlacementStatus FIRM }"]
    t += ["place {%s} %s %d" % (c[0], c[3], c[4]) for c in cells]
    t += ["set tech [ord::get_db_tech]",
          "proc pin {name layer xa ya xb yb} { global blk tech; set bt [$blk findBTerm $name]",
          "  set bp [odb::dbBPin_create $bt]",
          "  odb::dbBox_create $bp [$tech findLayer $layer] [um $xa] [um $ya] [um $xb] [um $yb]",
          "  $bp setPlacementStatus FIRM }"]
    for name, _, layer, px, py in pins:
        if layer == "M5" and info["axis"] == "V":
            ya, yb = (0.0, 0.2) if py == 0 else (round(H - 0.2, 4), H)
            t.append("pin {%s} M5 %s %s %s %s" % (name, round(px - 0.012, 4), ya, round(px + 0.012, 4), yb))
        elif layer == "M4":
            xa, xb = (0.0, 0.2) if px == 0 else (round(W - 0.2, 4), W)
            t.append("pin {%s} M4 %s %s %s %s" % (name, xa, round(py - 0.012, 4), xb, round(py + 0.012, 4)))
        else:
            t.append("pin {%s} M5 %s 0 %s 0.2" % (name, round(px - 0.012, 4), round(px + 0.012, 4)))
    core_w = x1 - x0
    t += ["add_global_connection -net VDD -inst_pattern {.*} -pin_pattern {^VDD$} -power",
          "add_global_connection -net VSS -inst_pattern {.*} -pin_pattern {^VSS$} -ground",
          "global_connect",
          "set_voltage_domain -name CORE -power VDD -ground VSS",
          "define_pdn_grid -name top -voltage_domains CORE -pins {M5}",
          "add_pdn_stripe -grid top -layer M1 -width 0.018 -pitch 0.54 -offset 0 -followpins",
          "add_pdn_stripe -grid top -layer M2 -width 0.018 -pitch 0.54 -offset 0 -followpins",
          # one VSS/VDD pair inside the clock column, where no signal wire ends (the M4 pads of the via stacks would
          # otherwise sit 33 nm from a wire tip next to a face pin: M4.S.3/4)
          "add_pdn_stripe -grid top -layer M5 -width 0.12 -spacing 0.072 -pitch %.3f -offset %.3f" % ((core_w, info["clk_column_x_um"] + 1.0 - x0) if info["axis"] == "H"
                                                     else (W - 0.920, 0.400 - x0)),
          "add_pdn_connect -grid top -layers {M1 M2}",
          "add_pdn_connect -grid top -layers {M2 M5} -ongrid {M4}",
          "pdngen",
          "source $P/setRC.tcl",
          "set_routing_layers -signal M2-M5 -clock M2-M5",
          "set_thread_count 8",
          "filler_placement {FILLERxp5_ASAP7_75t_R FILLER_ASAP7_75t_R}",
          # M4 is usable on the pin tracks only: two M4 wires then never lie on adjacent (48 nm) tracks, which the
          # router does not check (M4.S.3/4/5 of the KLayout deck).  Removed again before the abstract is written.
          "set obs {}",
          "proc block {layer xa ya xb yb} { global blk tech obs; lappend obs [odb::dbObstruction_create $blk"
          " [$tech findLayer $layer] [um $xa] [um $ya] [um $xb] [um $yb]] }",
          *obstructions(info, pins),
          "global_route",
          "source /w/m1v1_route_rules.tcl",
          "detailed_route -output_drc /w/out/route_drc.rpt -droute_end_iter 40",
          "foreach o $obs { odb::dbObstruction_destroy $o }",
          "check_placement -verbose",
          "check_power_grid -net VDD",
          "check_power_grid -net VSS",
          "write_db /w/out/%s.odb" % info["name"],
          "write_def /w/out/%s.def" % info["name"],
          "write_verilog /w/out/%s_final.v" % info["name"],
          "write_abstract_lef -bloat_factor 0 /w/out/%s.lef" % info["name"],
          "extract_parasitics -ext_model_file $P/rcx_patterns.rules",
          "write_spef /w/out/%s.spef" % info["name"],
          "puts STRIP-BUILD-DONE",
          "exit"]
    return "\n".join(t) + "\n"


def model_tcl(info, corner):
    n = info["name"]
    return "\n".join([
        "set P /OpenROAD-flow-scripts/flow/platforms/asap7",
        "source /w/libs_%s.tcl" % corner,
        "read_db /w/out/%s.odb" % n,
        "create_clock -name clk -period 833 [get_ports clk]",
        "set_propagated_clock [get_clocks clk]",
        "set_clock_uncertainty -setup 60 [get_clocks clk]",
        "set_clock_uncertainty -hold 25 [get_clocks clk]",
        "set_input_delay 0 -clock clk [get_ports {d[*]%s}]" % (" rst_n" if info["reset_bits"] else ""),
        "set_output_delay 0 -clock clk [get_ports {q[*]}]",
        "set_load 5.0 [get_ports {q[*]}]",
        "read_spef /w/out/%s.spef" % n,
        "report_worst_slack -max",
        "report_worst_slack -min",
        "report_clock_skew -setup",
        "report_checks -path_delay max -format summary",
        "write_timing_model -library_name %s /w/out/%s_%s.lib" % (n, n, corner.lower()),
        "exit"]) + "\n"


def libs_tcl(corner):
    p = "/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/asap7sc7p5t_"
    files = ["AO_RVT_%s_nldm_211120.lib.gz", "INVBUF_RVT_%s_nldm_220122.lib.gz", "OA_RVT_%s_nldm_211120.lib.gz",
             "SIMPLE_RVT_%s_nldm_211120.lib.gz", "SEQ_RVT_%s_nldm_220123.lib"]
    return "".join("read_liberty %s%s\n" % (p, f % corner) for f in files)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--bits", type=int, required=True)
    ap.add_argument("--pitch-um", type=float, required=True)
    ap.add_argument("--axis", choices=["H", "V"], default="H")
    ap.add_argument("--reset-bits", default="", help="list such as 0,5,8-11: synchronous reset to 0")
    ap.add_argument("--reverse", action="store_true", help="bit 0 at the north end")
    ap.add_argument("--y0-um", "--x0-um", dest="y0_um", type=float, help="bit 0 position along the face")
    ap.add_argument("--name")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    rst = []
    for part in filter(None, a.reset_bits.split(",")):
        lo, _, hi = part.partition("-")
        rst += range(int(lo), int(hi or lo) + 1)
    info, cells, pins = plan(a.bits, a.pitch_um, a.axis, rst, a.reverse, a.name, a.y0_um)
    os.makedirs(os.path.join(a.out, "out"), exist_ok=True)

    def put(f, text):
        with open(os.path.join(a.out, f), "w") as fh:
            fh.write(text)

    put(info["name"] + "_gate.v", gate_verilog(info, cells))
    put(info["name"] + ".v", behav_verilog(info))
    put("build.tcl", build_tcl(info, cells, pins))
    for c in ("TT", "FF", "SS"):
        put("libs_%s.tcl" % c, libs_tcl(c))
        put("model_%s.tcl" % c, model_tcl(info, c))
    put("strip.json", json.dumps(info, indent=1) + "\n")
    print(json.dumps(info))


if __name__ == "__main__":
    main()
