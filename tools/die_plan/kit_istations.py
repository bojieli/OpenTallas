#!/usr/bin/env python3
"""KV-G3 10-24: realise a plan type's FIRM internal_stations[] (R3-INTERNAL) and FIRM plan-cell sites in a BOUND G3 kit.

The bind (bind.py) lands a lane's fixed_cycles as pad stages at the partition face (u_bin_<bus>_pad<j>) or not at all
(a bind older than the plan), and GPL places plan cells (contents[] without a hard view, e.g. qkd_hp_or2 fault ORs)
anywhere.  The plan however FIXES where those stages sit (internal_stations[].regs_um) and where plan cells sit
(contents[].origin_um).  This tool, run on a kit-rtl directory (after kit_rsync.py, before gen.py phys --kit-rtl):
  1. for every internal_stations entry with conn 'bus:<name>' it makes sure the bound module has exactly
     len(regs_um) stages on that bus between the face register and the leaf:
       * in bus : stations u_ist_<bus>_<j> (ot_dp_st, data + epoch) after u_bin_<bus>; the leaf readers of
                  <bus>_q / <bus>_eq read the last station.  Existing u_bin_<bus>_pad<j> stages (bind-landed
                  fixed_cycles) are COUNTED first and only renamed in the placement table, never duplicated;
       * out bus: stations before u_bout_<bus> (its .d / .ea come from the last station).
     A bound module that already carries more stages than regs_um is an error (the plan and the bind disagree).
  2. writes istations.tcl (sourced from face_flops.tcl before reset_taps.tcl, PRE_GLOBAL_PLACE): every station's
     flops FIRM at its regs_um site, every plan cell with origin_um (contents[], no lef) FIRM at its site, all
     appended to ot_face_flops.txt so face_flops_release.tcl hands them to DPL like the face flops.
Cycle effect: +len(regs_um) - (existing pads) register stages on that bus = the plan lane's fixed_cycles; the plan's
latency table (gen.py latency) carries it.  Report the bind delta when the bound RTL had none (kit RTL then differs
from the bind by exactly these stages: re-bind on the plan to make it authoritative).
S81-PLAN R3 (10-25): core<->core entries (conn 'core:<launch pin>|core:<capture>') are no longer skipped.  Each is
mapped to a link class of the leaf RTL's station chains (CORE_CLASSES: ot_s81sl_leaf CS_* depths, see
rtl/dsrom_sys/s81_dv/slice/ot_s81sl_slice.sv).  Fail closed when an entry matches no class, when the entries of one class
(per lane for the h trees) carry unequal stage counts, when a class has no RTL stations (vn_a -> vn_b c_s: vn_b's
fixed chain timeline), or when the RTL depth of the class (the CS_* override on the bound module's leaf instance, 0 when
absent) differs from the plan's count.  --apply writes the plan's depths onto the leaf instance first (h trees:
--h-tree G,GS_IN,GS_OUT, default 4,0,0).  Stage j of a chain is FIRM at the bits-weighted centroid of its entries'
regs_um[j] (ordered from the RTL launch side; regs_um is reversed where the plan's launch pin is the RTL's capture side).
usage: kit_istations.py PLAN.json TYPE KIT_RTL_DIR [--apply] [--h-tree G,GSI,GSO]
       ->  KIT_RTL_DIR/istations.tcl + edited bound module"""
import math
import os
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_rtl  # noqa: E402
import kit_bus_bitgroups as BG  # noqa: E402
import ist_rows as IR  # noqa: E402  S81-COL-ROWS: ordered station rows for a wide rank (opt-in OT_IST_ROWS=1)


def bound_bus_width(tn, bus, txt, manifest):
    """Size stations to the real face register; narrow inputs need the bind proof, narrow outputs the spare-out tie."""
    name, planned = bus['name'], bus['width']
    widths = re.findall(rf'\bot_dp_ste?\s+#\(\.W\((\d+)\)\)\s+'
                        rf'u_b(?:in|out)_{re.escape(gen_rtl.sv_id(name))}\s*\(', txt)
    if len(widths) != 1:
        raise SystemExit(f'kit_istations: {tn} {name}: expected one actual face register, got {len(widths)}')
    actual = int(widths[0])
    if actual == planned:
        return actual
    narrow = dict(port=name, plan=planned, bound=actual)
    if bus['dir'] == 'out':
        # DIE-HBM-90-TSTRAP 11-07: a narrow OUTPUT is the bind's declared spare-out form (DIE-S81-46, COORD 10-30
        # 14:0x (2)(b)): the kit-rtl wrapper ties plan bits [plan-1:bound] to 0 (kit_rtl.json spare_out_bits, the
        # same bits gen_phys.kit_spare_out_bits hands face_guard), so stations carry the real face register only.
        # Exact: the narrow mapping AND a spare_out_bits row of exactly plan-bound bits, else fail as before.
        spare = [e for e in manifest.get('spare_out_bits', []) if e.get('port') == name]
        if (0 < actual < planned and narrow in manifest.get('narrow_buses', [])
                and len(spare) == 1 and int(spare[0].get('bits', -1)) == planned - actual):
            return actual
        raise SystemExit(f'kit_istations: {tn} {name}: plan width {planned} != face width {actual}; '
                         'matching narrow-output mapping and spare_out_bits (tied plan bits) required')
    dead = manifest.get('dead_inputs', {})
    omitted = {f'{name}[{bit}]' for bit in range(actual, planned)}
    if (bus['dir'] != 'in' or not 0 < actual < planned
            or narrow not in manifest.get('narrow_buses', [])
            or dead.get('proof', {}).get('verdict') != 'PASS'
            or not omitted.issubset(set(dead.get('bits', [])))):
        raise SystemExit(f'kit_istations: {tn} {name}: plan width {planned} != face width {actual}; '
                         'matching narrow-input mapping and complete dead-input proof required')
    return actual


def _trace_relay_d(tn, name, code, d):
    """S81-LPAD-DK-ISTATION-PACKED-C085: kit_relay_depth (KIT-RD-1) rewrites the D input of the packed receiver delay to
    rdk_<sid>_<port>_k<k>_out; follow it back through the relay (every driver of _out is a stage output or a pass-through of
    _in, _in is one plain assign) to the expression the plain RTL had.  The caller still compares that expression with
    the exact face {eq,q} pair, so the check is not widened.  -> (traced d, [relay wire names]); d unchanged when no relay."""
    chain = []
    while True:
        m = re.fullmatch(r'(rdk_\w+)_out', d)
        if not m:
            return d, chain
        base, out = m.group(1), d
        if len(chain) >= 8:
            raise ValueError(f'{tn}.{name}: relay chain {chain} does not terminate')
        ins = re.findall(r'\bassign\s+' + re.escape(base) + r'_in\s*=\s*([^;]+);', code)
        if len(ins) != 1:
            raise ValueError(f'{tn}.{name}: relay input {base}_in has {len(ins)} drivers, exactly one assign required')
        drv = re.findall(r'\bassign\s+' + re.escape(out) + r'\s*(?:\[[^\]]*\])?\s*=\s*([^;]+);', code)
        stage = re.compile(r'u_y_xd_\w+_s\d+_q|' + re.escape(base) + r'_in(?:\[[^\]]*\])?')
        if not drv or any(not stage.fullmatch(re.sub(r'\s+', '', x)) for x in drv):
            raise ValueError(f'{tn}.{name}: relay output {out} is driven by something other than relay stages / its input')
        chain.append(out)
        d = re.sub(r'\s+', '', ins[0])


def packed_input_delay(tn,bus,txt,width,stages):
    """Recognize the canonical already-priced packed receiver delay, including epoch."""
    name=gen_rtl.sv_id(bus['name']);inst='u_lpad_'+name
    if inst not in txt:return None
    from kit_assembly import _masked_rtl
    code=_masked_rtl(txt)
    if not re.search(r'\b'+re.escape(inst)+r'\s*\(',code):return None
    if bus['dir']!='in':raise ValueError(f'{tn}.{name}: packed receiver delay on non-input bus')
    hits=list(re.finditer(r'\bot_dp_dly\s*#\(\s*\.W\((\d+)\)\s*,\s*\.D\((\d+)\)\s*\)\s+'
                         +re.escape(inst)+r'\s*\(([^;]*)\);',code,re.S))
    counted = []
    if "ot_dp_dly_cnt" in code:
        from r8_strap_lec import banks_of

        counted = [bank for bank in banks_of(code) if bank["inst"] == inst]
    if len(hits) + len(counted) != 1:
        raise ValueError(f'{tn}.{name}: unsupported or duplicate packed receiver delay')
    if counted:
        bank, = counted
        master = 'ot_dp_dly_cnt'
        w, d = bank["W"], bank["DMAX"]
        alias = f"assign {{{name}_eq, {name}_q}} = {bank['q']};"
        if bank["site"] != f"strap_r8pad_lane_{name}" or code.count(alias) != 1:
            raise ValueError(f'{tn}.{name}: counted delay does not drive the expected payload and epoch')
        pins = dict(clk='clk', d=bank["d"], q=bank["q"])
    else:
        master = 'ot_dp_dly'
        w, d = map(int, hits[0].group(1, 2))
        pins = dict(re.findall(r'\.(clk|d|q)\s*\(([^()]*)\)', hits[0].group(3)))
    # D above the planned site count is fine: the die latency table priced D cycles, the plan pins the first `stages`
    # registers and the placer keeps the rest (KW-FIX-27: QC v4 nb_i00 D9/7, nb_i22 D3/2).
    # DIE-HBM-91-KCLS 11-08 (class l, COORD default (A)): D BELOW the planned count is the bound, priced latency too
    # (HBM q_hub_ne/nw L12s_i D12 vs 34/32 planned, L96_i D6 vs 8): the D registers go to evenly spaced planned
    # sites of the bus path (packed_sites); the cycle count is unchanged and the longer hops are judged at sign-off.
    if w!=width+1 or d<=0:raise ValueError(f'{tn}.{name}: packed delay W{w}/D{d} != payload+epoch {width+1}/planned {stages}')
    if re.search(r'\b(?:u_ist_'+re.escape(name)+r'_\d+|u_b(?:in|out)_'+re.escape(name)+r'_pad\d+)\s*\(',code):
        raise ValueError(f'{tn}.{name}: mixed packed/individual station forms; regenerate native source')
    pins={k:re.sub(r'\s+','',v) for k,v in pins.items()}
    relay=None
    if not counted:
        pins['d'],relay=_trace_relay_d(tn,name,code,pins.get('d',''))
    face=re.search(r'\bot_dp_ste?\s*#\(\.W\('+str(width)+r'\)\)\s+u_bin_'+re.escape(name)+r'\s*\(([^;]*)\);',code,re.S)
    facepins=dict(re.findall(r'\.(q|eq)\s*\(([^()]*)\)',face.group(1))) if face else {}
    expected={'clk':'clk','d':'{'+facepins.get('eq','?')+','+facepins.get('q','?')+'}',
              'q': bank["q"] if counted else '{'+name+'_eq,'+name+'_q}'}
    if pins!=expected:raise ValueError(f'{tn}.{name}: packed delay does not preserve exact face epoch/data connection: {pins}')
    result = dict(instance=inst, master=master, width=w, depth=d, pins=pins,
                  stage_registers=[f'{inst}.r[{j}]' for j in range(d)])
    if counted:
        result["alias"] = alias
    if relay:
        result["relay_chain"] = relay
    return result


def deep_banks(entry, depth):
    """bit_sites_deep_um: one exact bank per BOUND stage, for a packed delay deeper than the plan's regs_um (the extra
    stages are the lane's cycles; regs_um and the latency contract stay as planned).  None unless it matches exactly."""
    deep, have = entry.get('bit_sites_deep_um'), entry.get('bit_sites_um') or []
    if not (deep and len(deep) == depth > len(entry.get('regs_um') or [])):
        return None
    # stale when another tool moved the planned banks: it does not know this key
    return deep if have and all(b in deep for b in have) else None


def packed_exact_geometry(tn, bus, txt, entry, packed, width, exact):
    """Complete per-bit sites for the existing packed data+epoch delay; never insert/change registers."""
    banks, cell, face = exact
    if face is not None:
        raise ValueError(f'{tn}.{bus}: packed exact banks do not also move face registers')
    deep = deep_banks(entry, packed['depth'])
    if deep:
        from ft_bit_sites import validate_slot
        banks = [bank[:width + 1] for bank in deep] if entry.get('bit_sites_trim') else deep
        validate_slot(dict(width=width, stations=len(banks) + 1, bit_sites_um=banks, bit_site_cell_um=cell))
        entry = dict(entry, regs_um=[None] * len(banks))
    if entry.get('bit_sites_trim') and packed['depth'] < len(banks) == len(entry['regs_um']):
        # STATION-STRIP-ROWS: a shallower bound delay takes the strips of the planned sites the point form would use
        use = [k for _, k in packed_sites(entry['regs_um'], packed['depth'])]
        banks = [banks[k] for k in use]
        entry = dict(entry, regs_um=[entry['regs_um'][k] for k in use])
    if packed['depth'] != len(banks) or packed['depth'] != len(entry['regs_um']):
        raise ValueError(f'{tn}.{bus}: exact packed banks require every actual stage (D{packed["depth"]})')
    # An absent epoch is allowed only when the actual bound output has no reader or exposed port.
    from kit_assembly import _masked_rtl
    code = _masked_rtl(txt)
    inst = re.escape(packed['instance'])
    code, count = re.subn(r'\b' + re.escape(packed["master"]) + r'\s*#\([^;]*?\)\s+' + inst + r'\s*\([^;]*\);', '', code)
    if packed.get("alias"):
        code = code.replace(packed["alias"], "")
    if count != 1:
        raise ValueError(f'{tn}.{bus}: cannot isolate the actual packed instance for epoch proof')
    epoch = gen_rtl.sv_id(bus) + '_eq'
    # Only internal declarations are discarded. Ports, aliases and every other use remain readers.
    code = re.sub(r'(?m)^\s*(?:wire|logic)\b[^;=]*;', '', code)
    unobserved = re.search(r'\b' + re.escape(epoch) + r'\b', code) is None
    fw, fh = cell
    # Reserve epoch sites too: source pruning never turns its slot into capacity for another stage.
    active = []
    for x, y, j, bit in sorted((xy[0], xy[1], j, bit)
                              for j, bank in enumerate(banks) for bit, xy in enumerate(bank)):
        active = [q for q in active if q[0] + fw > x + 1e-9]
        for ax, ay, aj, ab in active:
            if min(y + fh, ay + fh) > max(y, ay) + 1e-9:
                raise ValueError(f'{tn}.{bus}: overlapping packed sites {aj}/{ab} and {j}/{bit}')
        active.append((x, y, j, bit))
    table = ' '.join('{' + ' '.join('{%.9g %.9g}' % tuple(p) for p in bank) + '}' for bank in banks)
    call = (f'is_packed_exact_banks {{{packed["instance"]}}} {width} {packed["depth"]} '
            f'{{{table}}} {fw:.9g} {fh:.9g} ist:{bus} {int(unobserved)}')
    return call, dict(exact_packed=True, payload_bits=width, epoch_bit=width,
                      epoch_unobserved=unobserved, epoch_site_reserved=True,
                      actual_stage_count=packed['depth'], sites_per_stage=width+1,
                      source_instance=packed['instance'], footprint_um=cell,
                      bound_source_sha256=__import__('hashlib').sha256(txt.encode()).hexdigest())


PACKED_EXACT_BANK_TCL = r'''
# Packed native receiver pads: validate ALL payload/epoch inventory/sites before moving ANY flop.
proc is_packed_exact_banks {inst W D banks fw fh tag epoch_unobserved} {
  global ff_blk ff_dbu ff_orient ff_sw ff_x0 ff_y0 ff_x1 ff_y1 is_n is_fh
  if {[llength $banks] != $D} { error "exact packed bank $inst incomplete stage table" }
  for {set j 0} {$j < $D} {incr j} {
    if {[llength [lindex $banks $j]] != $W+1} { error "exact packed bank $inst stage $j missing epoch/site" }
  }
  if {![llength [info commands ff_hits_explicit]] || ![llength [info commands ff_reserve_explicit]]} {
    error "exact packed bank requires explicit-footprint occupancy API"
  }
  set blocks {}
  foreach i [$ff_blk getInsts] {
    if {![[$i getMaster] isBlock]} continue
    set box [$i getBBox]
    lappend blocks [list [$box xMin] [$box yMin] [$box xMax] [$box yMax] [$i getName]]
  }
  set reserve {}
  foreach bank $banks {
    foreach xy $bank {
      lassign $xy x y
      set cx [expr {round($x*$ff_dbu)}]; set cy [expr {round($y*$ff_dbu)}]
      set cw [expr {round($fw*$ff_dbu)}]; set ch [expr {round($fh*$ff_dbu)}]
      if {![dict exists $ff_orient $cy] || ($cx-$ff_x0)%$ff_sw != 0} {
        error "exact packed reserved site is not on row/site: $inst $x $y"
      }
      if {$cx < $ff_x0 || $cy < $ff_y0 || $cx+$cw > $ff_x1 || $cy+$ch > $ff_y1} {
        error "exact packed reserved footprint outside core: $inst $x $y"
      }
      set hits [expr {[llength [info commands ff_hits_plan]] ? "ff_hits_plan" : "ff_hits_explicit"}]
      if {[$hits $cx $cy $cw $ch]} {
        error "exact packed bank overlaps existing explicit reservation: $inst $x $y"
      }
      foreach box $blocks {
        lassign $box ax ay bx by name
        if {$cx < $bx && $ax < $cx+$cw && $cy < $by && $ay < $cy+$ch} {
          error "exact packed bank overlaps hard macro $name: $inst $x $y"
        }
      }
      lappend reserve [list $cx $cy $cw $ch]
    }
  }
  set seen [dict create]; set pending {}
  foreach i [$ff_blk getInsts] {
    set nm [string map {\\ {}} [$i getName]]
    if {![string match "*${inst}\[./\]*" $nm]} continue
    if {![string match "*DFF*" [[$i getMaster] getName]]} continue
    if {![regexp {[/.]r\[([0-9]+)\]\[([0-9]+)\]} $nm -> j bit]} {
      # GENBUG-1: Yosys names the last stage after the output port, <inst>.q[bit]
      if {![regexp {[/.]q\[([0-9]+)\]} $nm -> bit]} { error "unmapped flop in exact packed bank: $nm" }
      set j [expr {$D - 1}]
    }
    if {$j < 0 || $j >= $D || $bit < 0 || $bit > $W || [dict exists $seen $j $bit]} {
      error "duplicate/out-of-range exact packed bank bit: $nm"
    }
    lassign [lindex [lindex $banks $j] $bit] x y
    set cx [expr {round($x*$ff_dbu)}]; set cy [expr {round($y*$ff_dbu)}]
    if {![dict exists $ff_orient $cy] || ($cx-$ff_x0)%$ff_sw != 0} {
      error "exact packed bank site is not on row/site: $nm $x $y"
    }
    set m [$i getMaster]
    if {[$m getWidth] > $fw*$ff_dbu+1 || [$m getHeight] > $fh*$ff_dbu+1} {
      error "exact packed bank flop exceeds its footprint: $nm"
    }
    if {$cx < $ff_x0 || $cy < $ff_y0 || $cx+[$m getWidth] > $ff_x1 || $cy+[$m getHeight] > $ff_y1} {
      error "exact packed bank site outside core: $nm"
    }
    dict set seen $j $bit 1
    lappend pending [list $i $cx $cy $x $y]
  }
  for {set j 0} {$j < $D} {incr j} {
    for {set bit 0} {$bit < $W} {incr bit} {
      if {![dict exists $seen $j $bit]} { error "exact packed bank $inst stage $j missing payload bit $bit" }
    }
    if {![dict exists $seen $j $W] && !$epoch_unobserved} {
      error "exact packed bank $inst stage $j missing observed/unproved epoch"
    }
  }
  # Commit every reservation, including a pruned epoch, only after all atomic checks succeed.
  foreach rect $reserve { ff_reserve_explicit {*}$rect }
  foreach p $pending {
    lassign $p i cx cy x y
    $i setPlacementStatus PLACED
    $i setOrient [dict get $ff_orient $cy]
    $i setLocation $cx $cy
    $i setPlacementStatus FIRM
    puts $is_fh "[$i getName]\t$tag\t$x\t$y\t-"
    incr is_n
  }
  puts "OT_ISTATIONS exact packed bank $inst: $W payload bits x $D stages verified; epoch_unobserved=$epoch_unobserved"
}
'''


def packed_sites(regs, depth):
    """[(register j, planned site index)] of a packed receiver delay of `depth` registers on a bus with planned
    station sites regs (face -> leaf order).  depth >= len(regs): registers 0..len-1 on the sites in order, the rest
    float (KW-FIX-27).  depth < len(regs) (DIE-HBM-91-KCLS 11-08): register j on site round((j+1)(n+1)/(D+1)) - 1, so
    the D registers split the planned n+1 hops into D+1 near-equal groups, strictly increasing along the path."""
    n = len(regs)
    if depth >= n:
        return [(j, j) for j in range(n)]
    return [(j, round((j + 1) * (n + 1) / (depth + 1)) - 1) for j in range(depth)]


def exact_banks(entry, width):
    """Validate explicit geometry without changing the existing station RTL/depth."""
    from ft_bit_sites import validate_slot
    if 'bit_sites_um' not in entry and 'face_bit_sites_um' not in entry:
        return None
    if entry.get('bit_route'):
        raise ValueError('exact internal bank sites cannot also request bit_route')
    cell = entry.get('bit_site_cell_um')
    banks = entry.get('bit_sites_um')
    if banks is None:
        raise ValueError('exact face bank requires exact internal bit_sites_um')
    if entry.get('bit_sites_trim') and banks and len(banks[0]) > width + 1:
        # STATION-STRIP-ROWS: an ordered strip sized for the plan bus; a narrower bound bus takes its first width+1 sites
        banks = [bank[:width + 1] for bank in banks]
    validate_slot(dict(width=width, stations=len(entry['regs_um'])+1,
                       bit_sites_um=banks, bit_site_cell_um=cell))
    face = entry.get('face_bit_sites_um')
    if face is not None:
        validate_slot(dict(width=width, stations=2,
                           bit_sites_um=[face], bit_site_cell_um=cell))
    return banks, cell, face

def cross_row_site_overlaps(rows, limit=20):
    """FLOW-NOADV-R2 11-20 (FABLE-PD-QC-1600, QC st_a rs_s0 / rs_s1): packed_exact_geometry checks overlap only among the sites of ONE
    row, so two rows (internal_stations entries) that claim the same sites passed gen and failed at global_place.  rows =
    [(label, banks, (fw, fh))] (banks = per stage [[x, y], ...], the cell footprint of each site); -> [(label_a, label_b, site_a, site_b)]
    for sites of DIFFERENT rows whose footprints overlap.  Touching edges are not an overlap."""
    rects = sorted((float(p[0]), float(p[1]), float(p[0]) + float(cell[0]), float(p[1]) + float(cell[1]), label, (p[0], p[1]))
                   for label, banks, cell in rows for bank in banks for p in bank)
    out, active = [], []
    for r in rects:
        active = [a for a in active if a[2] > r[0] + 1e-9]
        for a in active:
            if a[4] != r[4] and min(a[3], r[3]) > max(a[1], r[1]) + 1e-9:
                out.append((a[4], r[4], a[5], r[5]))
                if len(out) >= limit:
                    return out
        active.append(r)
    return out


RELAY_TCL = """# DIE-KV-59 10-31 plan relay_sites (opt-in partition_types[].relay_sites): FIRM sites for EXISTING RTL stage
# flops (0 added cycles).  Keys are the Yosys flop names below the bound instance, cell suffix dropped
# (u_kvs_hroot.u_rly.fan[13]); a plan key that matches no flop is reported as missing.
# RELAY-IDX (FABLE-FIX-S81-LEPE 11-20): a key NAME[k] (k > 0) that matches no flop names the flop one shift stage after
# NAME[k-1]: the only flip-flop that NAME[k-1]'s output reaches through <= 3 buffers / inverters, nothing else on the way.
# Yosys names the LAST stage of a register chain after the wire it aliases (S81 lep u_crg: `reg [1:0] r; assign q = r[1]`
# gives flops g_rl.r[0] and u_crg.q, so the key u_crg.g_rl.r[1] matched nothing), and which alias wins changes with the flow.
# Plan rows therefore address every stage by its RTL index.  A flop already placed by its own key is never re-sited.
proc rs_dff_succ {i} {
  set front {}
  foreach t [$i getITerms] { if {[$t isOutputSignal] && [$t getNet] ne "NULL"} { lappend front [$t getNet] } }
  set hits {}
  for {set d 0} {$d < 4 && [llength $front]} {incr d} {
    set nxt {}
    foreach w $front {
      foreach t [$w getITerms] {
        if {![$t isInputSignal]} continue
        set s [$t getInst]; set m [[$s getMaster] getName]
        if {[string match "*DFF*" $m]} { lappend hits $s; continue }
        if {$d == 3 || ![regexp {^(BUF|INV|HB)} $m]} { return "" }
        foreach o [$s getITerms] { if {[$o isOutputSignal] && [$o getNet] ne "NULL"} { lappend nxt [$o getNet] } }
      }
    }
    set front $nxt
  }
  set hits [lsort -unique $hits]
  if {[llength $hits] == 1} { return [lindex $hits 0] }
  return ""
}
proc rs_norm {n} {
  set n [string map {/ .} $n]
  regsub {^(u_(?:y|lk)_xd_.*)_k([0-9]+)_([0-9]+)([.]|$)} $n {\\1_\\2_\\3\\4} n
  regsub {^(u_u_)lf[0-9]+_u_} $n {\\1} n
  regsub -all {[.]g_[A-Za-z0-9_]*(\\[[0-9]+\\])?(?=[.])} $n {} n
  return $n
}
proc rs_place_all {sites} {
  global ff_blk ff_dbu is_fh is_miss
  set n 0; set hit [dict create]; set hit_i [dict create]; set used [dict create]; set al 0; set ni 0; set inst_k [dict create]; set nn 0
  # RELAY-SEP (FABLE-FIX-QC 11-18): Yosys writes `inst.q[3]` for a register of a flattened instance and `inst/q[3]` where the
  # hierarchy is kept, and which one a module gets changes with the flow.  A key that matches no flop as written is tried with
  # '/' and '.' taken as the same separator (QC su_c x3: 1,034 of 1,034 keys u_u_suvm_u_vm8q_u_twb/q[N] matched nothing, the
  # flops are u_u_suvm_u_vm8q_u_twb.q[N]).  Exact names win; a separator-blind name shared by two keys is not used.
  set sep [dict create]
  dict for {k v} $sites { set a [string map {/ .} $k]; if {[dict exists $sep $a]} { dict set sep $a "" } else { dict set sep $a $k } }
  # RELAY-NORM (FABLE-FIX-S81-COLROM-R5 11-21, the silent-miss class: 57 placed kits had unmatched keys): a key that still finds no
  # flop is compared with the flop name NORMALISED for the two naming forms the plan side cannot see:
  #   image-flat leaf prefix   key u_u_crr_rxsb/q            flop u_u_lf0_u_crr_rxsb/q   (S81 ot_s81sl_leaf: 25 of 25 keys unmatched)
  #   generate scope           key u_u_fab_u_x_2_2.u_st.run  flop u_u_fab_u_x_2_2.u_st.g_seg[0].run   (QC cbn_q11)
  # Only when exactly ONE flop normalises to the key (rs_norm_n): two flops of different generate scopes never share a seat.
  set nrm_n [dict create]
  foreach i [$ff_blk getInsts] {
    if {![string match "*DFF*" [[$i getMaster] getName]]} continue
    regsub {\\$_[A-Za-z0-9_]*$} [string map {\\\\ {}} [$i getName]] {} k0
    foreach c [lsort -unique [list [rs_norm $k0] [rs_norm [regsub {^[^./]*[./]} $k0 {}]]]] { if {[dict exists $sep $c]} { dict incr nrm_n $c } }
  }
  foreach i [$ff_blk getInsts] {
    if {![string match "*DFF*" [[$i getMaster] getName]]} continue
    set nm [string map {\\\\ {}} [$i getName]]
    regsub {\\$_[A-Za-z0-9_]*$} $nm {} k0
    set k $k0
    if {![dict exists $sites $k]} { regsub {^[^./]*[./]} $k {} k }
    if {![dict exists $sites $k]} {
      set k ""
      foreach c [list $k0 [regsub {^[^./]*[./]} $k0 {}]] {
        set a [string map {/ .} $c]
        if {[dict exists $sep $a] && [dict get $sep $a] ne ""} { set k [dict get $sep $a]; break }
      }
      if {$k eq ""} {
        foreach c [list $k0 [regsub {^[^./]*[./]} $k0 {}]] {
          set a [rs_norm $c]
          if {[dict exists $sep $a] && [dict get $sep $a] ne "" && [dict exists $nrm_n $a] && [dict get $nrm_n $a] == 1 && ![dict exists $hit [dict get $sep $a]]} {
            set k [dict get $sep $a]; incr nn; break
          }
        }
      }
      if {$k eq ""} {
        # RELAY-INST (FABLE-FIX-S81-COLROM-R5 11-21, S81 J7 col ROM stages): a key that is no flop name but the INSTANCE the flop
        # sits directly in (plan station rows u_y_xd_u_bn8_e_r0_0_0 against flops u_y_xd_u_bn8_e_r0_0_0.q[N]) seats every
        # register of that instance as one cluster at the site.  col_h10_r1 J7: 140 of 166 keys matched nothing, the stages
        # were left to GPL / relay_mid.tcl and 27 sat up to 409 um off the seat (ROM pval half-cycle hop 415 um instead of 5).
        # Flop-name keys (exact, separator-blind) win; only the last path component is dropped, never a deeper prefix.
        foreach c [list $k0 [regsub {^[^./]*[./]} $k0 {}]] {
          if {[regexp {^(.*)[./][^./]+$} $c -> p] && [dict exists $sites $p]} { set k $p; break }
        }
        if {$k eq ""} continue
        incr ni; dict set inst_k $k 1
      }
    }
    lassign [dict get $sites $k] x y
    set got [ff_put_near $i [expr {round($x * $ff_dbu)}] [expr {round($y * $ff_dbu)}]]
    if {$got eq ""} { lappend is_miss $nm; continue }
    # raw (escaped) inst name: face_flops_release.tcl findInst releases it to PLACED before DPL
    puts $is_fh "[$i getName]\\trelay\\t[expr {[lindex $got 0] / double($ff_dbu)}]\\t[expr {[lindex $got 1] / double($ff_dbu)}]\\t-"
    dict set hit $k 1; dict set hit_i $k $i; dict set used $i 1; incr n
  }
  set more 1
  while {$more} {
    set more 0
    dict for {k v} $sites {
      if {[dict exists $hit $k] || ![regexp {^(.*)\\[([0-9]+)\\]$} $k -> rb ri] || $ri == 0} continue
      set pk "$rb\\[[expr {$ri - 1}]\\]"
      if {![dict exists $hit_i $pk]} continue
      set i [rs_dff_succ [dict get $hit_i $pk]]
      if {$i eq "" || [dict exists $used $i]} continue
      lassign $v x y
      set got [ff_put_near $i [expr {round($x * $ff_dbu)}] [expr {round($y * $ff_dbu)}]]
      if {$got eq ""} { lappend is_miss [$i getName]; continue }
      puts $is_fh "[$i getName]\\trelay\\t[expr {[lindex $got 0] / double($ff_dbu)}]\\t[expr {[lindex $got 1] / double($ff_dbu)}]\\t-"
      dict set hit $k 1; dict set hit_i $k $i; dict set used $i 1; incr n; incr al; set more 1
    }
  }
  # SEAT-MATCH (SEAT-MATCH-AUDIT 11-24: 10 QC cb types 276 keys, sle_ctl su_l0 444): keys that still found no register, post-pass.
  #   RELAY-SEG  a station re-written as generate segments (qfd_c_stn ot_qfd_xcst_rep): P.cap[n] -> P.g_seg[n/S].cap[n%S] when the key
  #              family reaches past one segment (slices); P.cnt[m] / P.run held once per segment -> every copy at the key's site.
  #   RELAY-CNT  X.q[b] of a dly line the R8 strap pass turned into ot_dp_dly_cnt (kept registers r[j][b], a mux for q): the last stage
  #              r[max j][b].  Only when X has no q register at all (a single missing q bit of a live line is pruned, not renamed).
  set todo [dict create]
  dict for {k v} $sites { if {![dict exists $hit $k]} { set a [string map {/ .} $k]; if {[dict get $sep $a] ne ""} { dict set todo $a $k } } }
  set ng 0; set ngk 0; set nc 0
  if {[dict size $todo]} {
    set tb [dict create]; set cb [dict create]
    dict for {a k} $todo {
      if {[regexp {^(.*)\\[([0-9]+)\\]$} $a -> b ix]} { dict set tb $b 1; if {[regexp {^(.*)[.]q$} $b -> x]} { dict set cb $x 1 } } else { dict set tb $a 1 }
    }
    set nmax [dict create]
    dict for {k v} $sites {
      if {[regexp {^(.*)\\[([0-9]+)\\]$} [string map {/ .} $k] -> b ix] && [dict exists $tb $b]} {
        if {![dict exists $nmax $b] || $ix > [dict get $nmax $b]} { dict set nmax $b $ix }
      }
    }
    set segs [dict create]; set cnts [dict create]; set hasq [dict create]
    foreach i [$ff_blk getInsts] {
      if {![string match "*DFF*" [[$i getMaster] getName]]} continue
      regsub {\\$_[A-Za-z0-9_]*$} [string map {\\\\ {} / .} [$i getName]] {} k0
      foreach c [lsort -unique [list $k0 [regsub {^[^.]*[.]} $k0 {}]]] {
        if {[regexp {^(.*)[.]q\\[[0-9]+\\]$} $c -> x] && [dict exists $cb $x]} { dict set hasq $x 1 }
        if {[regexp {^(.*)[.]r\\[([0-9]+)\\]\\[([0-9]+)\\]$} $c -> x j b] && [dict exists $cb $x]} {
          if {![dict exists $cnts $x $b] || $j > [lindex [dict get $cnts $x $b] 0]} { dict set cnts $x $b [list $j $i] }
        }
        if {[regexp {^(.*)[.]g_[A-Za-z0-9_]*\\[([0-9]+)\\][.]([^.\\[]+)(\\[([0-9]+)\\])?$} $c -> pre g nm - m]} {
          set b "$pre.$nm"; if {$m eq ""} { set m s }
          if {[dict exists $tb $b] && ![dict exists $used $i]} { dict set segs $b $g $m $i }
        }
      }
    }
    dict for {a k} $todo {
      if {[regexp {^(.*)\\[([0-9]+)\\]$} $a -> b ix]} {} else { set b $a; set ix s }
      set pick {}; set kind ""
      if {[dict exists $segs $b]} {
        set gl [lsort -integer [dict keys [dict get $segs $b]]]
        if {$ix eq "s"} {
          foreach g $gl { if {[dict exists $segs $b $g s]} { lappend pick [dict get $segs $b $g s] } }; set kind seg
        } else {
          # segments contiguous from 0, every segment the same bits 0..S-1: else the form is not understood (left a miss)
          set S -1; set okf 1
          foreach g $gl {
            set ms [lsort -integer [lsearch -all -inline -not -exact [dict keys [dict get $segs $b $g]] s]]
            if {$S < 0} { set S [llength $ms] }
            if {[llength $ms] != $S || $S == 0 || [lindex $ms end] != $S - 1} { set okf 0; break }
          }
          if {$okf && [lindex $gl end] == [llength $gl] - 1} {
            if {[dict get $nmax $b] >= $S} {
              if {[dict get $nmax $b] < $S * [llength $gl]} { set pick [list [dict get $segs $b [expr {$ix / $S}] [expr {$ix % $S}]]]; set kind seg }
            } elseif {$ix < $S} { foreach g $gl { lappend pick [dict get $segs $b $g $ix] }; set kind seg }
          }
        }
      } elseif {[regexp {^(.*)[.]q$} $b -> x] && ![dict exists $hasq $x] && [dict exists $cnts $x $ix]} {
        set pick [list [lindex [dict get $cnts $x $ix] 1]]; set kind cnt
      }
      set got_k 0
      foreach i $pick {
        if {[dict exists $used $i]} continue
        lassign [dict get $sites $k] x y
        set got [ff_put_near $i [expr {round($x * $ff_dbu)}] [expr {round($y * $ff_dbu)}]]
        if {$got eq ""} { lappend is_miss [$i getName]; continue }
        puts $is_fh "[$i getName]\\trelay\\t[expr {[lindex $got 0] / double($ff_dbu)}]\\t[expr {[lindex $got 1] / double($ff_dbu)}]\\t-"
        dict set used $i 1; incr n; incr got_k
        if {$kind eq "seg"} { incr ng } else { incr nc }
      }
      if {$got_k} { dict set hit $k 1; if {$kind eq "seg"} { incr ngk } }
    }
  }
  # a key written twice (P/q and P.q) names ONE register: the same-site twin of a seated key is not a miss (QC st_a: 128 of 308)
  set nt 0
  set hsep [dict create]
  dict for {k v} $hit { dict set hsep [string map {/ .} $k] [dict get $sites $k] }
  dict for {k v} $sites {
    set a [string map {/ .} $k]
    if {![dict exists $hit $k] && [dict exists $hsep $a] && [dict get $hsep $a] eq $v} { dict set hit $k 1; incr nt }
  }
  if {$ng} { puts "OT_RELAY_SITES RELAY-SEG: $ng segment registers of $ngk keys sited (generate-segment station)" }
  if {$nc} { puts "OT_RELAY_SITES RELAY-CNT: $nc keys X.q\\[b\\] sited on the last kept stage of a strap-count delay bank" }
  if {$nt} { puts "OT_RELAY_SITES TWIN: $nt keys are the / or . spelling of a key already seated at the same site" }
  if {$nn} { puts "OT_RELAY_SITES RELAY-NORM: $nn keys matched on the normalised flop name (leaf lf prefix / generate scope)" }
  if {$ni} { puts "OT_RELAY_SITES RELAY-INST: $ni flops of [dict size $inst_k] instance keys sited as clusters at their plan sites" }
  if {$al} { puts "OT_RELAY_SITES RELAY-IDX: $al keys NAME\\[k\\] sited on the shift-stage successor of NAME\\[k-1\\]" }
  set miss [expr {[dict size $sites] - [dict size $hit]}]
  if {$miss} { lappend is_miss "relay_sites:$miss" }
  puts "OT_RELAY_SITES placed $n flops FIRM (plan keys unmatched: $miss of [dict size $sites])"
  # SEAT-MISS (COORD 11-21: silent misses are the bug class): every plan seat key that found no register is listed in
  # ot_relay_sites_unmatched.txt and counted in the kit log and in signoff.json (relay_sites_unmatched).  A WARNING by default
  # (COORD ruling 11-21: no new gate; QC cb / sle_ctl / st_a and S81 bk_sel plans still carry rows for registers their kits do not
  # have).  OT_RELAY_SITES_UNMATCHED_STOP=1 makes it a stop when more than OT_RELAY_SITES_UNMATCHED_MAX (default 0) keys miss.
  if {$miss} {
    set lim 0
    if {[info exists ::env(OT_RELAY_SITES_UNMATCHED_MAX)] && [string is integer -strict $::env(OT_RELAY_SITES_UNMATCHED_MAX)]} { set lim $::env(OT_RELAY_SITES_UNMATCHED_MAX) }
    set un {}
    dict for {k v} $sites { if {![dict exists $hit $k]} { lappend un $k } }
    if {[info exists ::env(RESULTS_DIR)] && [file isdirectory $::env(RESULTS_DIR)]} {
      set uf [open $::env(RESULTS_DIR)/ot_relay_sites_unmatched.txt a]; foreach k $un { puts $uf $k }; close $uf
    }
    set stop [expr {[info exists ::env(OT_RELAY_SITES_UNMATCHED_STOP)] && $::env(OT_RELAY_SITES_UNMATCHED_STOP) eq "1"}]
    puts "OT_RELAY_SITES SEAT-MISS WARNING $miss of [dict size $sites] plan seat keys match no register (stop [expr {$stop ? "on, limit $lim" : "off"}]): [join [lrange $un 0 5] { }][expr {$miss > 6 ? { ...} : {}}]"
    # SEAT-BANK (COORD 11-24, r703: report only, no stop): matched / unmatched per bank (key without bit index; u_pd<D>_<bus>_<bit> chains
    # fold to the bus), banks with a miss, most missed first, and one CLASS line
    set bh [dict create]; set bm [dict create]; set whole 0
    dict for {k v} $sites {
      set b [string map {/ .} $k]
      while {[regsub {\\[[0-9]+\\]$} $b {} b]} {}
      regsub {^(u_pd[0-9]+_.*)_[0-9]+([.][A-Za-z_]+)$} $b {\\1\\2} b
      if {[dict exists $hit $k]} { dict incr bh $b } else { dict incr bm $b }
    }
    # SEAT-BANK-STOP (COORD 12-25; QC glue: 111 seats of rec_q named ctx_x by synthesis, registers up to 640 um off, nothing stopped): a bank of
    # OT_RELAY_SITES_BANK_MIN (2) or more seats of which NONE finds a register stops the kit.  Single bits and partly seated banks stay a
    # warning.  OT_RELAY_SITES_BANK_OK = "bank bank" excepts banks by their name in the BANK lines; OT_RELAY_SITES_BANK_STOP=1 = stop; unset or 0 = report only (COORD, until the affected rows are corrected).
    set bmin 2; set bok {}; set bused {}; set wl {}
    if {[info exists ::env(OT_RELAY_SITES_BANK_MIN)] && [string is integer -strict $::env(OT_RELAY_SITES_BANK_MIN)] && $::env(OT_RELAY_SITES_BANK_MIN) > 0} { set bmin $::env(OT_RELAY_SITES_BANK_MIN) }
    if {[info exists ::env(OT_RELAY_SITES_BANK_OK)]} { set bok [regexp -all -inline {\\S+} $::env(OT_RELAY_SITES_BANK_OK)] }
    set rows {}
    dict for {b u} $bm { set m 0; if {[dict exists $bh $b]} { set m [dict get $bh $b] } else { incr whole; if {$u >= $bmin && $b ni $bok} { lappend wl "$b ($u)" } elseif {$b in $bok} { lappend bused $b } }; lappend rows [list $b $m $u] }
    set rows [lsort -integer -decreasing -index 2 [lsort -index 0 $rows]]
    foreach r [lrange $rows 0 39] { puts "OT_RELAY_SITES BANK [lindex $r 0] matched [lindex $r 1] unmatched [lindex $r 2]" }
    if {[llength $rows] > 40} { puts "OT_RELAY_SITES BANK ... [expr {[llength $rows] - 40}] more banks with unmatched keys" }
    puts "OT_RELAY_SITES CLASS SEAT-MISS: $miss of [dict size $sites] plan seats ([format %.1f [expr {100.0 * $miss / [dict size $sites]}]] %) seat NOTHING, [llength $rows] banks, $whole wholly unseated; worst [join [lindex $rows 0] { }] (bank matched unmatched); the registers of these banks are in free placement"
    foreach b $bok { if {$b ni $bused} { puts "OT_RELAY_SITES BANK-OK $b is excepted, but no bank of that name is wholly unseated" } }
    if {[llength $bused]} { puts "OT_RELAY_SITES BANK-OK excepted: [join $bused { }]" }
    set bstop [expr {[info exists ::env(OT_RELAY_SITES_BANK_STOP)] && $::env(OT_RELAY_SITES_BANK_STOP) eq "1"}]
    if {[llength $wl]} {
      set wt "OT_RELAY_SITES SEAT-BANK: [llength $wl] planned bank(s) find no register at all (seats): [join [lrange [lsort $wl] 0 9] {, }]"
      if {!$bstop} { puts "$wt; report only (OT_RELAY_SITES_BANK_STOP=1 stops)" } else {
        error "$wt; synthesis may have named the registers after the net they drive: correct the plan keys, or name a bank that is really gone in OT_RELAY_SITES_BANK_OK"
      }
    }
    if {$stop && $miss > $lim} {
      error "OT_RELAY_SITES SEAT-MISS: $miss of [dict size $sites] plan relay_sites keys match no register (first: [lindex $un 0]); fix the plan key or the matcher, or raise OT_RELAY_SITES_UNMATCHED_MAX to $miss (ot_relay_sites_unmatched.txt lists them)"
    }
  }
}
"""

RANK_TCL = r"""# RANK-SEAT (FABLE-FIX-S81-COL-RANKSEAT 11-22): every bit of a wide register rank FIRM on a LINE, in bit order, instead of the
# compact block that is_place packs round one point.  Why: S81 col kits ended GRT-0116 at 7-15 % total usage and the overflow
# sat at such blocks (col_h9_r0_p3 u_lpad_xo_i0.q: 1,104 flops in 21.6 x 29 um between the E edge and u_cf = 2,208 nets through
# 71 um of block edge; col_h10_r0_p4 u_ist_frame_int_o0_0 + u_lpad_x_i0.r[0] side by side).  On a line of length L a rank has
# n / L nets per um and nothing stacked behind it.
#   rs_rank_line RANKS x0 y0 x1 y1 order : RANKS = register names below the bound instance WITHOUT the last [bit] (a Tcl list
#   of alternatives, the first that has registers is used: ot_dp_dly names its last stage q, not r[D-1]); the bits sit evenly
#   from (x0, y0) to (x1, y1), bit 0 first (order asc) or last (desc), each on the free station-grid cell nearest its line
#   point (ff_put_near: never on a hard core; bits that share a cell stack beside it).  The cells the station hook gave these
#   flops are freed first.  A rank that matches no register is a SEAT-MISS (ot_relay_sites_unmatched.txt, is_miss), not silent.
proc rs_rank_line {ranks x0 y0 x1 y1 order} {
  global ff_dbu ff_gocc ff_x0 ff_y0 ff_x1 ff_y1 ff_rh ff_cpitch ff_ns_stride ff_ns_inset is_fh is_miss
  set want [dict create]
  foreach r $ranks { dict set want [string map {/ .} $r] 1 }
  set found [dict create]
  foreach e [is_dffs ""] {
    lassign $e i nm mnm
    regsub {\$_[A-Za-z0-9_]*$} [string map {/ .} $mnm] {} k
    if {![regexp {^(.*)\[([0-9]+)\]$} $k -> base b]} continue
    if {![dict exists $want $base]} {
      regsub {^[^.]*[.]} $base {} base
      if {![dict exists $want $base]} continue
    }
    dict lappend found $base [list $b $i $nm]
  }
  set bits {}; set rank [lindex $ranks 0]
  foreach r $ranks {
    set a [string map {/ .} $r]
    if {[dict exists $found $a]} { set bits [dict get $found $a]; set rank $r; break }
  }
  set n [llength $bits]
  if {!$n} {
    lappend is_miss "relay_rank_sites:$rank"
    if {[info exists ::env(RESULTS_DIR)] && [file isdirectory $::env(RESULTS_DIR)]} {
      set uf [open $::env(RESULTS_DIR)/ot_relay_sites_unmatched.txt a]; puts $uf "rank:$rank"; close $uf
    }
    puts "OT_RELAY_RANK SEAT-MISS WARNING rank $ranks matches no register"
    return 0
  }
  set bits [lsort -integer -index 0 $bits]
  if {$order eq "desc"} { set bits [lreverse $bits] }
  foreach e $bits {
    set i [lindex $e 1]
    if {[$i getPlacementStatus] ne "FIRM"} continue
    lassign [$i getLocation] ox oy
    dict unset ff_gocc "[expr {int(($ox - $ff_x0) / $ff_cpitch)}],[expr {int(($oy - $ff_y0) / $ff_rh)}]"
  }
  # the N / S face bank search of ff_put_near (row stride / inset kits) is for pin registers: a rank line stays clear of it
  set ylo $ff_y0; set yhi [expr {$ff_y1 - $ff_rh}]
  if {$ff_ns_stride > 1 || $ff_ns_inset > 0} { set ylo [expr {$ff_y0 + 11 * $ff_dbu}]; set yhi [expr {$ff_y1 - 11 * $ff_dbu}] }
  set X0 [expr {$x0 * $ff_dbu}]; set Y0 [expr {$y0 * $ff_dbu}]; set X1 [expr {$x1 * $ff_dbu}]; set Y1 [expr {$y1 * $ff_dbu}]
  set got_n 0; set k 0
  foreach e $bits {
    lassign $e b i nm
    set f [expr {$n > 1 ? double($k) / ($n - 1) : 0.5}]; incr k
    set px [expr {round($X0 + $f * ($X1 - $X0))}]; set py [expr {round($Y0 + $f * ($Y1 - $Y0))}]
    set px [expr {max($ff_x0, min($ff_x1 - $ff_cpitch, $px))}]; set py [expr {max($ylo, min($yhi, $py))}]
    set got [ff_put_near $i $px $py]
    if {$got eq ""} { lappend is_miss $nm; continue }
    puts $is_fh "$nm\trank\t[expr {[lindex $got 0] / double($ff_dbu)}]\t[expr {[lindex $got 1] / double($ff_dbu)}]\t-"
    incr got_n
  }
  puts "OT_RELAY_RANK $rank: $got_n of $n bits FIRM on the line ($x0, $y0) - ($x1, $y1), [format %.1f [expr {hypot($x1 - $x0, $y1 - $y0)}]] um, order $order"
  return $got_n
}
"""

RANK_ORDERS = ("asc", "desc")
RANK_LINE_MIN_BITS, RANK_LINE_SPAN_UM, RANK_LINE_MIN_UM, RANK_LINE_CLEAR_UM = 512, 180.0, 40.0, 2.0


def rank_line_call(ranks, seg, order):
    """one rs_rank_line Tcl call: ranks = alternative names of ONE rank, seg = (x0, y0, x1, y1) um"""
    return "rs_rank_line {" + " ".join(ranks) + "} " + " ".join(f"{v:.3f}" for v in seg) + f" {order}"


def rank_sites_lines(tn, t, head=True):
    """RANK-SEAT: plan partition_types[].relay_rank_sites -> istations.tcl lines (RANK_TCL when head, one rs_rank_line per
    rank); [] when absent.  {rank: {line_um: [[x0, y0], [x1, y1]][, order: asc | desc][, note]}}; rank = the register name
    below the bound instance without its last [bit] (u_lpad_xo_i0.q, u_lpad_x_i0.r[0], u_ist_frame_int_o0_2.q)."""
    rk = t.get("relay_rank_sites") or {}
    if not rk:
        return []
    out = [RANK_TCL] if head else []
    for k, v in sorted(rk.items()):
        ln = v.get("line_um") if isinstance(v, dict) else None
        if not (isinstance(v, dict) and set(v) <= {"line_um", "order", "note"} and isinstance(ln, list) and len(ln) == 2
                and all(isinstance(p, list) and len(p) == 2 and all(isinstance(a, (int, float)) and not isinstance(a, bool) for a in p) for p in ln)
                and v.get("order", "asc") in RANK_ORDERS):
            raise SystemExit(f"kit_istations: {tn}: relay_rank_sites[{k}] must be {{line_um: [[x0, y0], [x1, y1]][, order: asc|desc]}}")
        if not isinstance(k, str) or not k or re.search(r"[\s{}$;\\]", k):
            raise SystemExit(f"kit_istations: {tn}: relay_rank_sites key {k!r}: a register name without its last [bit] index")
        if RING_KEY.search(k):
            raise SystemExit(f"kit_istations: {tn}: relay_rank_sites[{k}]: clock-landing ring registers are packed by the landing hook, not on a rank line")
        out.append(rank_line_call([k], ln[0] + ln[1], v.get("order", "asc")))
    return out


def rank_line_cfg(budgets, tn):
    """RANK-SEAT auto form: plan budgets.rank_line_types {type-name regex: {min_bits, span_um, min_um}} -> the row of the longest
    matching regex with the defaults filled in, or None (no key, no match: the kit is byte-identical)."""
    per = (budgets or {}).get("rank_line_types") or {}
    hit = [k for k in per if re.search(k, tn)]
    if not hit:
        return None
    row = per[max(hit, key=lambda k: (len(k), k))] or {}
    cfg = dict(min_bits=int(row.get("min_bits", RANK_LINE_MIN_BITS)), span_um=float(row.get("span_um", RANK_LINE_SPAN_UM)),
               min_um=float(row.get("min_um", RANK_LINE_MIN_UM)))
    if row.get("inserted"):     # REVIEW-KV3-SYS 12-26: inserted u_ist_ stations on lines too (inserted_rank_lines); absent = unchanged
        cfg["inserted"] = True
    return cfg


def rank_line_blocks(t, halo=RANK_LINE_CLEAR_UM):
    """boxes a rank line must not enter: placed hard cores and the clock-landing bands (their rings are packed later), + halo"""
    out = []
    for hc in t.get("hard_cores") or []:
        if "origin_um" in hc and "outline_um" in hc:
            dx, dy = hc.get("track_offset_um", [0.0, 0.0])
            x, y = hc["origin_um"][0] + dx, hc["origin_um"][1] + dy
            out.append((x - halo, y - halo, x + hc["outline_um"][0] + halo, y + hc["outline_um"][1] + halo))
    for band in ((t.get("clock") or {}).get("landing_contract") or {}).get("bands", {}).values():
        r = band.get("rect_um") if isinstance(band, dict) else None
        if isinstance(r, list) and len(r) == 4:
            out.append((r[0] - halo, r[1] - halo, r[2] + halo, r[3] + halo))
    return out


def _rl_dom(a, b):
    """dominant axis direction a -> b as a unit vector, None for a zero move"""
    dx, dy = b[0] - a[0], b[1] - a[1]
    if abs(dx) < 1e-6 and abs(dy) < 1e-6:
        return None
    return ((1 if dx > 0 else -1), 0) if abs(dx) >= abs(dy) else (0, (1 if dy > 0 else -1))


def _rl_free(p, d, lim, outline, blocks, clear=RANK_LINE_CLEAR_UM, step=1.0):
    """free length from p along d (components -1 / 0 / 1 per axis; a diagonal counts per axis), at most lim"""
    s = 0.0
    while s + step <= lim + 1e-9:
        x, y = p[0] + d[0] * (s + step), p[1] + d[1] * (s + step)
        if not (clear <= x <= outline[0] - clear and clear <= y <= outline[1] - clear) or any(b[0] < x < b[2] and b[1] < y < b[3] for b in blocks):
            break
        s += step
    return s


# lsb on the LEFT of the travel direction at the face, for order lsb_low (pins run low -> high along the face):
# IN bus (travel into the type) / OUT bus (travel out of it)
_RL_LSB_LEFT = {("in", "E"): True, ("in", "N"): False, ("in", "W"): False, ("in", "S"): True,
                ("out", "N"): True, ("out", "E"): False, ("out", "W"): True, ("out", "S"): False}


def auto_rank_line(t, p, prev, nxt, bus, cfg):
    """RANK-SEAT auto geometry of one station rank at site p of a chain prev -> p -> nxt.  The bus is a ribbon: a rank is the
    ribbon's cross-section, LEFT edge to RIGHT edge of the travel direction, and the bit order of the face is kept on it.
      straight stage (same dominant direction in and out, or one end unknown): a line across the travel direction, span_um long,
        centred on p and slid along itself off the outline, the hard cores and the clock-landing bands;
      turn (in and out directions at right angles): a 45-degree line from p into the inside of the turn, so every bit has its
        own row AND its own column: the in wires and the out wires both leave the rank without bundling.
    Returns ((x0, y0, x1, y1), order) with (x0, y0) the LEFT end, or None when p is in a core or under min_um of line is free."""
    W, H = t["outline_um"][:2]
    c = RANK_LINE_CLEAR_UM
    p = (min(max(p[0], c), W - c), min(max(p[1], c), H - c))
    blocks = rank_line_blocks(t)
    if any(b[0] < p[0] < b[2] and b[1] < p[1] < b[3] for b in blocks):
        return None
    u_in = _rl_dom(prev, p) if prev is not None else None
    u_out = _rl_dom(p, nxt) if nxt is not None else None
    if u_in is None and u_out is None:
        return None
    left = lambda u: (-u[1], u[0])
    lsb_left = _RL_LSB_LEFT.get((bus.get("dir"), bus.get("face")), True) == (bus.get("order", "lsb_low") == "lsb_low")
    order = "asc" if lsb_left else "desc"
    span = cfg["span_um"]

    def across(u):
        l = left(u)
        a, b = _rl_free(p, l, span, (W, H), blocks), _rl_free(p, (-l[0], -l[1]), span, (W, H), blocks)
        if a + b > span:
            a, b = (span / 2, span / 2) if min(a, b) >= span / 2 else ((a, span - a) if a < b else (span - b, b))
        return (p[0] + l[0] * a, p[1] + l[1] * a, p[0] - l[0] * b, p[1] - l[1] * b), a + b

    cands = []
    if u_in is not None and u_out is not None and u_in[0] * u_out[0] + u_in[1] * u_out[1] == 0:
        d = (u_out[0] - u_in[0], u_out[1] - u_in[1])                    # into the inside of the turn
        s = _rl_free(p, d, span / math.sqrt(2.0), (W, H), blocks)
        far = (p[0] + d[0] * s, p[1] + d[1] * s)
        lturn = u_in[0] * u_out[1] - u_in[1] * u_out[0] > 0             # left turn: the inside is the LEFT edge
        cands.append(((far + p) if lturn else (p + far), s * math.sqrt(2.0)))
        cands += [across(u_out), across(u_in)]
    else:
        cands.append(across(u_in if u_in is not None else u_out))
    for seg, ln in cands:
        if ln >= cfg["min_um"]:
            return tuple(round(v, 3) for v in seg), order
    return None


def inserted_rank_lines(t, e, bus, width, regs, names, cfg, reversed_=False):
    """REVIEW-KV3-SYS 12-26 (RANK-SEAT for inserted stations, opt-in rank_line_types row key inserted: true): the plain is_place
    of an inserted station u_ist_<bus>_<j> packs all its bits round one point (station grid spiral: a ~100 x 15 um blob for 550
    bits), so every hop of a wide bus runs as a ribbon a few um high with more nets than all M2+M4 tracks (kv3_sys_c w7s
    pack_check 722 hot bins, detail route 113k markers on M2-M4).  Same auto line as the packed pad ranks (auto_rank_line):
    the station's q rank across the travel direction, centred on the planned point, bit order kept.  -> [(rs_rank_line call,
    kit_rank_lines row)]; [] when the row key is absent, the bus is narrower than min_bits, or no line fits (point block kept).
    regs/names in emission order; reversed_ = regs were reversed from the plan order (out bus launched at the face)."""
    if not cfg or not cfg.get("inserted") or width < cfg["min_bits"]:
        return []
    ends = (e.get("from_um"), e.get("to_um"))
    if reversed_:
        ends = ends[::-1]
    own = t.get("relay_rank_sites") or {}
    out = []
    for k, (p, nm) in enumerate(zip(regs, names)):
        if not nm.startswith("u_ist_") or f"{nm}.q" in own:
            continue
        prev = regs[k - 1] if k else ends[0]
        nxt = regs[k + 1] if k + 1 < len(regs) else ends[1]
        rl = auto_rank_line(t, p, prev, nxt, bus, cfg)
        if rl:
            out.append((rank_line_call([f"{nm}.q"], rl[0], rl[1]),
                        dict(rank=f"{nm}.q", line_um=[list(rl[0][:2]), list(rl[0][2:])], order=rl[1])))
    return out


def packed_rank_lines(t, e, bus, width, regs, sites, packed, cfg, floating=False):
    """RANK-SEAT auto lines of a packed receiver delay u_lpad_<bus> (ot_dp_dly / _cnt): register stage j at its packed site
    regs[k] (sites = packed_sites), on a line across the hop prev site -> next site (chain ends from_um / to_um).  The last
    stage of an ot_dp_dly is named q[b], so it is an alternative name.  floating = the chain is sites=float (no is_place):
    lines only when the rank_line_types row says inserted: true (REVIEW-SVC-LO 12-26, svc_lo float landing pads), so a
    float kit without that key is unchanged.  -> [(rs_rank_line call, kit_rank_lines row)]."""
    if not cfg or width < cfg["min_bits"] or (floating and not cfg.get("inserted")):
        return []
    own = t.get("relay_rank_sites") or {}
    out = []
    for sj, (j, k) in enumerate(sites):
        names = [packed["instance"] + f".r[{j}]"] + ([packed["instance"] + ".q"]
                                                    if j == packed["depth"] - 1 and packed["master"] == "ot_dp_dly" else [])
        if any(nm in own for nm in names):
            continue
        rl = auto_rank_line(t, regs[k], regs[sites[sj - 1][1]] if sj else e.get("from_um"),
                            regs[sites[sj + 1][1]] if sj + 1 < len(sites) else e.get("to_um"), bus, cfg)
        if rl:
            out.append((rank_line_call(names, rl[0], rl[1]),
                        dict(rank=names[-1], line_um=[list(rl[0][:2]), list(rl[0][2:])], order=rl[1])))
    return out


def _genbug_gate(text):
    """GENBUG-1: the is_place_alt / coverage block is part of a kit's istations.tcl only when the plan has a packed lane-pad
    station that uses it; a kit without one stays byte-equal to the generator before GENBUG-1 (KIT-CHAN identity)."""
    if "\nis_place_alt {" in text:
        return text.replace("#GB-BEGIN\n", "").replace("#GB-END\n", "")
    i, j = text.find("#GB-BEGIN\n"), text.find("#GB-END\n")
    if i >= 0 and j > i:
        text = text[:i] + text[j + len("#GB-END\n"):]
    return text.replace("\nis_coverage_gate", "")

# gen_phys.gen_knobs() scans this source for Tcl env-knob reads: the RANK-BAND knobs in TCL_HEAD are read through is_band_env
# by name, so they are listed here for it: ::env(OT_IST_BAND_MIN_BITS) ::env(OT_IST_BAND_TR_PER_UM) ::env(OT_IST_BAND_UTIL)
# ::env(OT_IST_BAND_STEPS) (and ::env(OT_IST_RANK_BAND), read directly in is_band_on).
TCL_HEAD = """# GENERATED by tools/die_plan/kit_istations.py: FIRM plan internal stations + plan-cell sites (R3-INTERNAL).
# Sourced inside face_flops.tcl (PRE_GLOBAL_PLACE) before reset_taps.tcl; uses its ff_put_near / ff_blk / ff_dbu.
set is_n 0; set is_miss {}
set is_fh [open $::env(RESULTS_DIR)/ot_face_flops.txt a]
# FACE-FLOPS-0130: is_place scanned every instance of the block for each of ~900 calls (quadratic, ~20 min on a leaf kit).
# The DFF list (getInsts order, name and name without escapes) is built once; a call only walks the DFFs whose name contains
# the literal run the glob requires (is_pat_lit), cached per literal.  Same cells in the same order as the full scan.
# is_dff_reset: call after creating a DFF so the next is_place sees it.
set is_dff_all_ok 0; set is_dff_lit [dict create]
proc is_dff_reset {} { global is_dff_all_ok is_dff_lit; set is_dff_all_ok 0; set is_dff_lit [dict create] }
proc is_pat_lit {pat} {
  if {[regexp {^\\**([^][*?\\\\]+)} $pat -> lit]} { return $lit }
  return ""
}
proc is_dffs {lit} {
  global ff_blk is_dff_all is_dff_all_ok is_dff_lit
  if {!$is_dff_all_ok} {
    set is_dff_all {}
    foreach i [$ff_blk getInsts] {
      if {![string match "*DFF*" [[$i getMaster] getName]]} continue
      set nm [$i getName]
      lappend is_dff_all [list $i $nm [string map {\\\\ {}} $nm]]
    }
    set is_dff_all_ok 1; set is_dff_lit [dict create]
  }
  if {$lit eq ""} { return $is_dff_all }
  if {![dict exists $is_dff_lit $lit]} {
    set sub {}
    foreach e $is_dff_all { if {[string first $lit [lindex $e 2]] >= 0} { lappend sub $e } }
    dict set is_dff_lit $lit $sub
  }
  return [dict get $is_dff_lit $lit]
}
proc is_place {pat x y tag} {
  global ff_blk ff_dbu is_n is_miss is_fh
  set hit 0
  foreach e [is_dffs [is_pat_lit $pat]] {
    lassign $e i nm mnm
    if {![string match $pat $mnm]} continue
    set got [ff_put_near $i [expr {round($x * $ff_dbu)}] [expr {round($y * $ff_dbu)}]]
    if {$got eq ""} { lappend is_miss $nm; continue }
    puts $is_fh "$nm\\t$tag\\t[expr {[lindex $got 0] / double($ff_dbu)}]\\t[expr {[lindex $got 1] / double($ff_dbu)}]\\t-"
    incr is_n; incr hit
  }
  if {!$hit} { lappend is_miss $pat }
}
#GB-BEGIN
# GENBUG-1 11-15: Yosys names the LAST register of an ot_dp_dly after its output port (<inst>.q[b]), never
# <inst>.r[D-1][b], so the r[D-1] glob of a packed receiver delay matched nothing and the last planned station of
# every lane pad was left to GPL (S81 297 of 343 wave kits; c1x_C__t1: 2,882 flops, q50 442-965 um off their site).
# is_place_alt tries the stage glob, then the output-port alias.  A packed station that matches neither is a
# generator/netlist disagreement (the generator proved the instance in the bound RTL): it is listed in is_hard and
# fails the hook (OT_HOOK_COVERAGE=warn only reports).  `any` is the glob of the whole pad instance.
set is_hard {}
proc is_place_alt {pat alt any x y tag} {
  global is_miss is_hard ff_blk
  set n0 [llength $is_miss]
  is_place $pat $x $y $tag
  if {[llength $is_miss] == $n0 || [lindex $is_miss end] ne $pat} return
  set is_miss [lrange $is_miss 0 end-1]
  is_place $alt $x $y $tag
  if {[llength $is_miss] > $n0 && [lindex $is_miss end] eq $alt} {
    set is_miss [lreplace $is_miss end end $pat]
    # a pad that synthesis removed whole (dead bus, e.g. KV kv3_sys_c i_host_die_rst_n) is a plain miss; a pad that
    # still has registers but none for this planned stage is the hard class
    foreach i [$ff_blk getInsts] {
      if {![string match "*DFF*" [[$i getMaster] getName]]} continue
      if {[string match $any [string map {\\\\ {}} [$i getName]]]} { lappend is_hard $pat; break }
    }
  }
}
proc is_unsited {} {
  # ISTATIONS-MISSING-FATAL-1123 (COORD 17:25, FABLE flow review; QC RSN -97.79 ps): a miss that names a REGISTER of the
  # netlist (the flop exists, but no station rule sited it: e.g. a 1-bit station q$_DFF_P_ under pre-c84f tools, no start,
  # no pin, no free site) is unsited, and GPL pulls it to the lane core.  A miss that names only a pattern (synthesis removed
  # the whole pad) is a plain miss and stays reported.
  global is_miss
  set regs [dict create]
  foreach e [is_dffs ""] { dict set regs [lindex $e 1] 1; dict set regs [lindex $e 2] 1 }
  set out {}
  foreach m $is_miss {
    set nm [regsub {:(nostart|nopin)$} $m ""]
    if {[dict exists $regs $nm]} { lappend out $m }
  }
  return $out
}
proc is_coverage_gate {} {
  global is_n is_miss is_hard
  set uns [is_unsited]
  puts "OT_HOOK_COVERAGE hook=istations touched=$is_n missing=[llength $is_miss] packed_stage_unmatched=[llength $is_hard] unsited_registers=[llength $uns]"
  if {[llength $uns]} {
    if {[info exists ::env(OT_HOOK_COVERAGE)] && $::env(OT_HOOK_COVERAGE) eq "warn"} {
      puts "OT_HOOK_COVERAGE WARN istations: [llength $uns] station registers exist but were not sited: [lrange $uns 0 19]"
    } else {
      error "OT_ISTATIONS_UNSITED [llength $uns] station registers exist but were not sited (ISTATIONS-MISSING-FATAL-1123; regenerate the kit on current tools): [lrange $uns 0 19]"
    }
  }
  if {![llength $is_hard]} return
  if {[info exists ::env(OT_HOOK_COVERAGE)] && $::env(OT_HOOK_COVERAGE) eq "warn"} {
    puts "OT_HOOK_COVERAGE WARN istations: packed stations without a register: $is_hard"; return
  }
  error "OT_HOOK_COVERAGE istations: [llength $is_hard] planned packed stations matched no register: $is_hard"
}
#GB-END
# HEAD-SPINE2 10-25 per-bit station sites (plan internal_stations[].bit_route = "per_bit"): bit b of station k sits on
# ITS OWN L route between the planned leaf point (leaf_um) and its face pin <bus>[b] (epoch flop eq -> pin [W]); the
# segment next to the pin runs perpendicular to the face at the pin row / column, so a station is a column (E/W) or
# row (N/S) parallel to the pin window and every hop of bit b is L_b / (n+1) (the ft_bit_sites rule for ft slots).
# Common bank legs: every payload/epoch bit uses the same stage-to-leg mapping.
# Unlike per-bit arclength fractions, a stage remains one straight column/row.
# order "along" (plan leg_order along_first, SUL0-PINFACE-1 11-11): the leg at the pin runs along the face, the corner
# is (px, ly) for an E/W face / (lx, py) for N/S, so a route can pass a macro column in a free strip; default unchanged.
proc is_knee_site {px py lx ly face edge edges dir geometry {order normal}} {
  lassign $geometry xmin ymin xmax ymax
  if {$face in {E W}} {
    set normal [expr {max(abs($xmin-$lx),abs($xmax-$lx))}]
    set along [expr {max(abs($ymin-$ly),abs($ymax-$ly))}]
    set cx $lx; set cy $py
  } else {
    set normal [expr {max(abs($ymin-$ly),abs($ymax-$ly))}]
    set along [expr {max(abs($xmin-$lx),abs($xmax-$lx))}]
    set cx $px; set cy $ly
  }
  set n1 $normal; set a1 $along
  if {$order eq "along"} {
    if {$face in {E W}} { set cx $px; set cy $ly } else { set cx $lx; set cy $py }
    set n1 $along; set a1 $normal
  } elseif {$order ne "normal"} { error "internal station knee order $order" }
  if {$dir eq "in"} {
    set first $n1; set second $a1
    set ax $px; set ay $py; set bx $lx; set by $ly
  } else {
    set first $a1; set second $n1
    set ax $lx; set ay $ly; set bx $px; set by $py
  }
  if {$first < 1e-8} { set split 0; set worst [expr {$second/double($edges)}]
  } elseif {$second < 1e-8} { set split $edges; set worst [expr {$first/double($edges)}]
  } else {
    set split -1; set worst 1e99
    for {set j 1} {$j < $edges} {incr j} {
      set w [expr {max($first/double($j),$second/double($edges-$j))}]
      if {$w < $worst} { set worst $w; set split $j }
    }
    if {$split < 0} { error "internal station chain has no stage for its Manhattan knee" }
  }
  if {$worst > 403.0} { error "internal station knee needs a plan depth change: worst ideal hop $worst >403um" }
  if {$edge <= $split} {
    set f [expr {$edge/double($split)}]
    return [list [expr {$ax+$f*($cx-$ax)}] [expr {$ay+$f*($cy-$ay)}]]
  }
  set f [expr {($edge-$split)/double($edges-$split)}]
  return [list [expr {$cx+$f*($bx-$cx)}] [expr {$cy+$f*($by-$cy)}]]
}

# SUL0-PINFACE-1 11-11: starts = {bit x y ...} (plan internal_stations[].start_core/start_port, e.g. the q pins of the
# clock-landing macro a landed bus really launches from) replaces the face BTerm as bit b's L-route start; empty =
# the BTerm (every other chain unchanged).
proc is_bits {inst bus face W lx ly k n dir tag {offset 0} {starts {}} {order normal}} {
  global ff_blk ff_dbu is_n is_miss is_fh
  set hit 0
  set xmin 1e99; set ymin 1e99; set xmax -1e99; set ymax -1e99
  set is_st [dict create]
  foreach {sb sx sy} $starts { dict set is_st $sb [list $sx $sy] }
  for {set bit 0} {$bit <= $W} {incr bit} {
    if {[llength $starts]} {
      if {![dict exists $is_st $bit]} { error "internal station start missing: ${bus} bit $bit" }
      lassign [dict get $is_st $bit] x y
    } else {
      set pin [$ff_blk findBTerm "${bus}\\[$bit\\]"]
      if {$pin eq "NULL"} { error "internal station pin missing: ${bus} bit $bit" }
      set box [$pin getBBox]
      set x [expr {([$box xMin]+[$box xMax])/2.0/$ff_dbu}]
      set y [expr {([$box yMin]+[$box yMax])/2.0/$ff_dbu}]
    }
    set xmin [expr {min($xmin,$x)}]; set xmax [expr {max($xmax,$x)}]
    set ymin [expr {min($ymin,$y)}]; set ymax [expr {max($ymax,$y)}]
  }
  set geometry [list $xmin $ymin $xmax $ymax]
  set is_sites {}; set is_nb {}
  # Separate opposite-face bank corridors inside the declared leaf box.
  if {$face eq "W"} {set lx [expr {$lx-$offset}]}
  if {$face eq "E"} {set lx [expr {$lx+$offset}]}
  if {$face eq "S"} {set ly [expr {$ly-$offset}]}
  if {$face eq "N"} {set ly [expr {$ly+$offset}]}
  foreach i [$ff_blk getInsts] {
    set nm [$i getName]
    if {![string match "*${inst}/*" $nm]} continue
    if {![string match "*DFF*" [[$i getMaster] getName]]} continue
    if {[regexp {/q\\\\?\\[([0-9]+)\\\\?\\]} $nm -> b]} {
    } elseif {[regexp {/eq\\$} $nm]} { set b $W
    } elseif {$W == 1 && [regexp {/q\\$} $nm]} { set b 0
    } else { lappend is_miss $nm; continue }
    if {[llength $starts]} {
      if {![dict exists $is_st $b]} { lappend is_miss "$nm:nostart"; continue }
      lassign [dict get $is_st $b] px py
    } else {
      set bt [$ff_blk findBTerm "${bus}\\[$b\\]"]
      if {$bt eq "NULL"} { lappend is_miss "$nm:nopin"; continue }
      set bb [$bt getBBox]
      set px [expr {([$bb xMin] + [$bb xMax]) / 2.0 / $ff_dbu}]; set py [expr {([$bb yMin] + [$bb yMax]) / 2.0 / $ff_dbu}]
    }
    lassign [is_knee_site $px $py $lx $ly $face [expr {$k+1}] [expr {$n+1}] $dir $geometry $order] x y
    lappend is_nb [concat [is_knee_site $px $py $lx $ly $face $k [expr {$n+1}] $dir $geometry $order] [is_knee_site $px $py $lx $ly $face [expr {$k+2}] [expr {$n+1}] $dir $geometry $order]]
    lappend is_sites [list $i $nm $b $x $y]
  }
  if {[is_band_on]} { set is_sites [is_band_sites $is_sites $is_nb $tag $W $lx $ly $k] }
  foreach s $is_sites {
    lassign $s i nm b x y
    set got [ff_put_near $i [expr {round($x * $ff_dbu)}] [expr {round($y * $ff_dbu)}]]
    if {$got eq ""} { lappend is_miss $nm; continue }
    puts $is_fh "$nm\t$tag\t[expr {[lindex $got 0] / double($ff_dbu)}]\t[expr {[lindex $got 1] / double($ff_dbu)}]\t-"
    incr is_n; incr hit
  }
  if {!$hit} { lappend is_miss $inst }
}
# RANK-BAND (C-RANK-SAME-LANE-PILEUP, FABLE-QC-CONGEST-1129 via TOOL-PROTO / COORD, TOOL-STAGEBAL 11-29): on the leg where every
# bit's own L route has turned onto the common leaf column / row, is_knee_site seats all bits of a station on ONE line
# ALONG the hop (sle_su_l1 ist_x_su_c_i lane6/7: 767 bits at x 190-195, GRT overflow 58 at street average 0.27-0.34).
# With OT_IST_RANK_BAND=1 such a rank is laid ACROSS the hop instead: each bit keeps its own along-hop coordinate, and bit
# b (by bit index) gets its own across-hop track in a band of width bits / (OT_IST_BAND_TR_PER_UM 48.2 x
# OT_IST_BAND_UTIL 0.6) um centred on the leaf column / row, so the hop runs as a ribbon, one track per bit.  Each chain
# (station tag) has its own band: the first converged rank of a chain slides its band sideways (steps of half its
# width, up to OT_IST_BAND_STEPS 8 per side) until it overlaps no band of another chain, and every later rank of the
# chain uses the same offset.  Ranks already across the hop (the first, face-normal leg) and ranks under
# OT_IST_BAND_MIN_BITS (32) are unchanged; unset / 0 = the stock seats (every kit's behaviour unchanged).
set is_bands {}; set is_band_off [dict create]
proc is_band_on {} { return [expr {[info exists ::env(OT_IST_RANK_BAND)] && $::env(OT_IST_RANK_BAND) eq "1"}] }
proc is_band_env {n d} { if {[info exists ::env($n)] && $::env($n) ne ""} { return $::env($n) }; return $d }
proc is_band_free {tag ax lo hi alo ahi} {
  global is_bands
  foreach r $is_bands {
    lassign $r t a l h al ah
    if {$t eq $tag || $a ne $ax} continue
    if {$l < $hi && $lo < $h && $al < $ahi && $alo < $ah} { return 0 }
  }
  return 1
}
proc is_band_sites {sites nbs tag W lx ly k} {
  global is_bands is_band_off ff_dbu ff_x0 ff_y0 ff_x1 ff_y1
  set N [llength $sites]
  if {$N < [is_band_env OT_IST_BAND_MIN_BITS 32] || [llength $nbs] != $N} { return $sites }
  set sx 0.0; set sy 0.0; set dx 0.0; set dy 0.0
  set xmn 1e99; set xmx -1e99; set ymn 1e99; set ymx -1e99
  foreach s $sites nb $nbs {
    lassign $s - - - x y
    lassign $nb x0 y0 x1 y1
    set sx [expr {$sx + $x}]; set sy [expr {$sy + $y}]
    set dx [expr {$dx + $x1 - $x0}]; set dy [expr {$dy + $y1 - $y0}]
    set xmn [expr {min($xmn, $x)}]; set xmx [expr {max($xmx, $x)}]; set ymn [expr {min($ymn, $y)}]; set ymx [expr {max($ymx, $y)}]
  }
  if {abs($dx) < 1e-6 && abs($dy) < 1e-6} { return $sites }
  # travel along y (vertical hop): the across axis is x, and the other way round
  set vert [expr {abs($dy) > abs($dx)}]
  set w [expr {$N / ([is_band_env OT_IST_BAND_TR_PER_UM 48.2] * [is_band_env OT_IST_BAND_UTIL 0.6])}]
  set across [expr {$vert ? $xmx - $xmn : $ymx - $ymn}]
  if {$across >= 0.8 * $w} { return $sites }
  set c0 [expr {$vert ? $sx / $N : $sy / $N}]
  set alo [expr {$vert ? min($ymn, $ly) : min($xmn, $lx)}]; set ahi [expr {$vert ? max($ymx, $ly) : max($xmx, $lx)}]
  set ax [expr {$vert ? "x" : "y"}]
  set clo [expr {($vert ? $ff_x0 : $ff_y0) / double($ff_dbu) + 1.0}]; set chi [expr {($vert ? $ff_x1 : $ff_y1) / double($ff_dbu) - 1.0}]
  if {[dict exists $is_band_off $tag]} {
    set off [dict get $is_band_off $tag]
  } else {
    set st [expr {max(2.0, $w / 2.0)}]; set off 0.0; set ok 0
    for {set j 0} {$j <= 2 * [is_band_env OT_IST_BAND_STEPS 8]} {incr j} {
      set o [expr {($j % 2 ? 1 : -1) * (($j + 1) / 2) * $st}]
      set lo [expr {$c0 + $o - $w / 2.0}]; set hi [expr {$c0 + $o + $w / 2.0}]
      if {$lo < $clo || $hi > $chi} continue
      if {[is_band_free $tag $ax $lo $hi $alo $ahi]} { set off $o; set ok 1; break }
    }
    if {!$ok} { puts "OT_IST_BAND $tag: no free band within [is_band_env OT_IST_BAND_STEPS 8] steps, offset 0 (shares a band)" }
    dict set is_band_off $tag $off
  }
  set c [expr {$c0 + $off}]
  set lo [expr {max($clo, $c - $w / 2.0)}]; set hi [expr {min($chi, $c + $w / 2.0)}]
  lappend is_bands [list $tag $ax $lo $hi $alo $ahi]
  set out {}; set r 0
  foreach s [lsort -integer -index 2 $sites] {
    lassign $s i nm b x y
    set a [expr {$lo + ($r + 0.5) * ($hi - $lo) / $N}]; incr r
    if {$vert} { set x $a } else { set y $a }
    lappend out [list $i $nm $b $x $y]
  }
  puts "OT_IST_BAND $tag station $k: $N bits ALONG the hop (across spread [format %.1f $across] um) -> across band [format %.1f [expr {$hi - $lo}]] um at $ax [format %.1f $c] (offset [format %.1f $off])"
  return $out
}
# D-QC-FE-REACH 10-26 (plan internal_stations[].bit_route = "chain"): bit b of an in bus with n stations follows ITS
# OWN L route (normal to the in face first, then along) from its in pin to the face pin register it lands on, traced
# through the netlist: a zero-logic forwarder, or a leaf interface register (name glob core_glob) that then sits FIRM
# at its own hop point.  edges = n + 1 (+1 with the register); station k at arclength L (k+1)/edges, the register at
# L (n+1)/edges, so every planned hop is L / edges (<= the plan reach by the generator's n rule).
set is_core_done {}
set is_chain_worst 0.0
proc is_fwd_ffs {inst} {
  set out {}; set seen {}; set todo [list $inst]; set cnt 0
  while {[llength $todo] && $cnt < 400} {
    set i [lindex $todo 0]; set todo [lrange $todo 1 end]; incr cnt
    foreach o [ff_sig_iterms $i out] {
      set n [$o getNet]
      if {$n eq "NULL" || $n eq ""} continue
      foreach it [$n getITerms] {
        if {[[$it getMTerm] getIoType] ne "INPUT"} continue
        set j [$it getInst]; set jn [$j getName]
        if {[dict exists $seen $jn]} continue
        dict set seen $jn 1
        if {[ff_is_ff $j]} { lappend out $j } else { lappend todo $j }
      }
    }
  }
  return $out
}
proc is_chain {bus W names face core_glob tag} {
  # names: the bus's station instances in chain order (bind pads u_bin_<bus>_pad<j> first, then u_ist_<bus>_<j>)
  global ff_blk ff_dbu is_n is_miss is_fh is_core_done is_chain_worst
  set n [llength $names]
  set alt [join $names |]
  set st {}
  foreach i [$ff_blk getInsts] {
    set nm [string map {\\\\ {}} [$i getName]]
    # data flop q[b] (q for W == 1, yosys "q$_DFF_P_"), epoch flop eq (absent when synthesis merged it)
    if {![regexp "(^|\\[./\\])($alt)\\[./\\](q\\\\\\[(\\[0-9\\]+)\\\\\\]|q\\\\\\$|q\\$|eq\\\\\\$|eq\\$)" $nm -> _ sn f b]} continue
    if {![ff_is_ff $i]} continue
    if {[string match eq* $f]} { set b $W } elseif {$b eq ""} { set b 0 }
    dict set st "[lsearch -exact $names $sn],$b" $i
  }
  set lastE ""; set placed 0
  for {set b 0} {$b <= $W} {incr b} {
    if {![dict exists $st "[expr {$n-1}],$b"]} { continue }
    set pin [$ff_blk findBTerm "${bus}\\[$b\\]"]
    if {$pin eq "NULL"} { lappend is_miss "${bus}\\[$b\\]:nopin"; continue }
    set bb [$pin getBBox]
    set px [expr {([$bb xMin] + [$bb xMax]) / 2.0}]; set py [expr {([$bb yMin] + [$bb yMax]) / 2.0}]
    set core ""; set ends {}
    foreach f [is_fwd_ffs [dict get $st "[expr {$n-1}],$b"]] {
      set fn [string map {\\\\ {}} [$f getName]]
      if {[string match "*u_bout_*" $fn]} { lappend ends $f } elseif {[string match "*${core_glob}*" $fn] && $core eq ""} { set core $f }
    }
    if {$core ne ""} {
      foreach f [is_fwd_ffs $core] { if {[string match "*u_bout_*" [string map {\\\\ {}} [$f getName]]]} { lappend ends $f } }
    }
    if {[llength $ends]} {
      set ex 0.0; set ey 0.0
      foreach f $ends { lassign [$f getLocation] fx fy; set ex [expr {$ex + $fx}]; set ey [expr {$ey + $fy}] }
      set E [list [expr {$ex / [llength $ends]}] [expr {$ey / [llength $ends]}]]
      set lastE [list $E [expr {$core ne ""}]]
    } elseif {$lastE ne ""} {
      lassign $lastE E hc
      if {$hc && $core eq ""} { set core "-" }
    } else { lappend is_miss "${bus}\\[$b\\]:noend"; continue }
    lassign $E ex ey
    if {$face in {E W}} { set pts [list $px $py $ex $py $ex $ey] } else { set pts [list $px $py $px $ey $ex $ey] }
    set L [expr {abs($px - $ex) + abs($py - $ey)}]
    set edges [expr {$n + 1 + ($core ne "" ? 1 : 0)}]
    set h [expr {$L / $edges / $ff_dbu}]
    if {$h > $is_chain_worst} { set is_chain_worst $h }
    for {set k 0} {$k < $n} {incr k} {
      if {![dict exists $st "$k,$b"]} { lappend is_miss "${bus}_${k}\\[$b\\]"; continue }
      set f [dict get $st "$k,$b"]
      lassign [ff_point_at $pts [expr {$L * ($k + 1) / $edges}]] x y
      set got [ff_put_near $f $x $y]
      if {$got eq ""} { lappend is_miss [$f getName]; continue }
      puts $is_fh "[$f getName]\\t$tag\\t[expr {[lindex $got 0] / double($ff_dbu)}]\\t[expr {[lindex $got 1] / double($ff_dbu)}]\\t-"
      incr is_n; incr placed
    }
    if {$core ne "" && $core ne "-" && ![dict exists $is_core_done [$core getName]]} {
      dict set is_core_done [$core getName] 1
      lassign [ff_point_at $pts [expr {$L * ($n + 1) / $edges}]] x y
      set got [ff_put_near $core $x $y]
      if {$got ne ""} {
        puts $is_fh "[$core getName]\\t${tag}:core\\t[expr {[lindex $got 0] / double($ff_dbu)}]\\t[expr {[lindex $got 1] / double($ff_dbu)}]\\t-"
        incr is_n
      } else { lappend is_miss [$core getName] }
    }
  }
  puts "OT_ISTATIONS chain $bus: $placed station flops FIRM, worst planned hop so far [format %.1f $is_chain_worst] um"
}
"""

EXACT_BANK_TCL = r'''
# BANK-SITE-WIDTH-1122 (COORD 21:0x; KV kv3_pv_v3 D28 1.188-um bank sites holding a 1.404-um DFFASRHQNx1 reset flop): the same rule as
# soft_cs_placement SOFTCS-EDGE-1122 (S81 leaf t31): a bank member wider than the site pitch takes a site of its bank with no other
# site of the same row under its actual width (swap within the bank); refused only when no such site is free.  -> {sites edges}
proc ot_bank_edge_sites {members sites fw dbu} {
  set edges {}; set used {}
  foreach mb $members {
    lassign $mb k w
    if {$w <= $fw*$dbu+1} continue
    set wum [expr {double($w)/$dbu}]; set best -1
    for {set j 0} {$j < [llength $sites]} {incr j} {
      if {[dict exists $used $j]} continue
      lassign [lindex $sites $j] x y; set clear 1
      foreach s2 $sites {lassign $s2 sx sy; if {abs($sy-$y)<1e-6 && $sx>$x+1e-6 && $sx<$x+$wum-1e-6} {set clear 0; break}}
      if {$clear} {set best $j; break}
    }
    if {$best < 0} { return -code error "no free edge site for bank member $k ($wum um)" }
    set a [lindex $sites $k]; set b [lindex $sites $best]; lset sites $k $b; lset sites $best $a
    dict set used $k 1; dict set edges $k 1
  }
  return [list $sites $edges]
}
# Generic exact internal/face FF banks: no spiral or post-measurement placement.
proc is_exact_bank {inst W sites fw fh tag {epoch_unobserved 0}} {
  global ff_blk ff_dbu ff_orient ff_sw ff_x0 ff_y0 ff_x1 ff_y1 is_n is_fh
  set seen {}; set mem {}
  foreach i [$ff_blk getInsts] {
    set nm [string map {\\ {}} [$i getName]]
    if {![string match "*${inst}\[./\]*" $nm]} continue
    if {![string match "*DFF*" [[$i getMaster] getName]]} continue
    if {[regexp {[/.]q\[([0-9]+)\]} $nm -> bit]} {
    } elseif {[regexp {[/.]eq(\$|$)} $nm]} { set bit $W
    } elseif {$W == 1 && [regexp {[/.]q\$} $nm]} { set bit 0
    } else { error "unmapped flop in exact internal bank: $nm" }
    if {$bit < 0 || $bit > $W || [dict exists $seen $bit]} {
      error "duplicate/out-of-range exact internal bank bit: $nm"
    }
    dict set seen $bit 1
    lappend mem [list $i $nm $bit]
  }
  set members {}
  foreach r $mem { lassign $r i nm bit; lappend members [list $bit [[$i getMaster] getWidth]] }
  if {[catch {ot_bank_edge_sites $members $sites $fw $ff_dbu} got]} {
    error "exact internal bank flop exceeds its footprint and no edge site is free: $inst ($got)"
  }
  lassign $got sites edges
  foreach r $mem {
    lassign $r i nm bit
    lassign [lindex $sites $bit] x y
    set cx [expr {round($x*$ff_dbu)}]; set cy [expr {round($y*$ff_dbu)}]
    if {![dict exists $ff_orient $cy] || ($cx-$ff_x0)%$ff_sw != 0} {
      error "exact internal bank site is not on row/site: $nm $x $y"
    }
    set m [$i getMaster]
    if {([$m getWidth] > $fw*$ff_dbu+1 && ![dict exists $edges $bit]) || [$m getHeight] > $fh*$ff_dbu+1} {
      error "exact internal bank flop exceeds its footprint: $nm"
    }
    if {$cx < $ff_x0 || $cy < $ff_y0 || $cx+[$m getWidth] > $ff_x1 || $cy+[$m getHeight] > $ff_y1} {
      error "exact internal bank site outside core: $nm"
    }
    $i setPlacementStatus PLACED
    $i setOrient [dict get $ff_orient $cy]
    $i setLocation $cx $cy
    $i setPlacementStatus FIRM
    if {[dict exists $edges $bit]} { puts "OT_ISTATIONS exact bank $inst: $nm ([expr {[$m getWidth]/double($ff_dbu)}] um) on free edge site $x $y (BANK-SITE-WIDTH)" }
    puts $is_fh "$nm\t$tag\t$x\t$y\t-"
    incr is_n
  }
  for {set bit 0} {$bit < $W} {incr bit} {
    if {![dict exists $seen $bit]} { error "exact internal bank $inst missing payload bit $bit" }
  }
  if {![dict exists $seen $W]} {
    if {!$epoch_unobserved} { error "exact internal bank $inst missing observed/unproved epoch" }
    puts "OT_ISTATIONS exact bank $inst: all $W payload flops; unobserved epoch absent, site reserved"
  }
}
'''


# (class, RTL launch side, regex on 'launch|capture' of the plan entry (inst paths relative to the leaf u_lf), plan
#  launch is the RTL launch side?) -- first match wins.  Classes: CS_<CLASS>_D on ot_s81sl_leaf.
_P = r"core:u_lf\."
CORE_CLASSES = [
    ("cs", rf"^{_P}u_vn\.u_a\.c_s\|u_lf\.u_vn\.u_b", True),
    ("hi", rf"^{_P}u_vn\.u_[ab]\.(hq_|hr_)\w+\|u_lf\.u_vp\.g_ln\[\d+\]\.u_l$", True),    # glue -> lane
    ("ho", rf"^{_P}u_vn\.u_[ab]\.hw_\w+\|u_lf\.u_vp\.g_ln\[\d+\]\.u_l$", False),          # lane -> glue -> vn
    ("vni", rf"^{_P}u_vn\.u_[ab]\.(n_go|n_pre|wl_\w+|hw_\w+|hr_\w+)\|u_lf\.u_vp\.u_b[01]$", False),
    ("vno", rf"^{_P}u_vn\.u_[ab]\.hq_\w+\|u_lf\.u_vp\.u_b[01]$", True),
    ("y", rf"^{_P}u_vn\.u_[ab]\.y\w*\|u_lf\.u_vq\.", True),
    ("y", rf"^{_P}u_vq\.y\w*\|u_lf\.u_vn\.", False),
    ("u", rf"^{_P}u_vq\.(u|um)\w*\|u_lf\.u_vs\.", False),
    ("u", rf"^{_P}u_vs\.(u|um)\w*\|u_lf\.u_vq\.", True),
    ("sw", rf"^{_P}u_vs\.sw_\w+\|u_lf\.u_vsw\.i_", True),
    ("swr", rf"^{_P}u_vs\.sw_\w+\|u_lf\.u_vsw\.o_", False),
    ("sw", rf"^{_P}u_vsw\.i_\w+\|u_lf\.u_vs\.", False),
    ("swr", rf"^{_P}u_vsw\.o_\w+\|u_lf\.u_vs\.", True),
    ("ra", rf"^{_P}u_vs\.ra_\w+\|u_lf\.u_rxsf\.", True),
    ("rar", rf"^{_P}u_vs\.ra_\w+\|u_lf\.u_rxsb\.", False),
    ("rar", rf"^{_P}u_rxsb\.o_\w+\|u_lf\.u_vs\.", True),
    ("ve", rf"^{_P}u_vs\.ve_(r|a)\w*\|u_lf\.u_ve\.", True),
    ("ver", rf"^{_P}u_vs\.ve_\w+\|u_lf\.u_ve\.", False),        # ve_p* / ve_o* / fault: ve -> vs
    ("ve", rf"^{_P}u_ve\.u_[ms]\.(r|a)_\w+\|u_lf\.u_vs\.", False),
    ("ver", rf"^{_P}u_ve\.u_[ms]\.\w+\|u_lf\.u_vs\.", True),
    ("pvs", rf"^{_P}u_vs\.x_q\w+\|u_lf\.u_vp\.u_b[01]$", False),
    ("vsp", rf"^{_P}u_vs\.x_\w+\|u_lf\.u_vp\.u_b[01]$", True),
]
CLASS_PARAM = {c: f"CS_{c.upper()}_D" for c, _, _ in CORE_CLASSES if c != "cs"}
H_CLASSES = ("hi", "ho")
LEAF_INST = "u_lf"


def core_class(e):
    launch = e.get("launch", e["conn"].split("|")[0])
    capture = e.get("capture", e["conn"].split("|")[-1]).removeprefix("core:")
    if launch.startswith("u_lf."):
        launch = "core:" + launch
    # Direct-link rows can name the receiving hard module, without a port
    # suffix.  Resolve the stream's role from the real slice RTL, not merely
    # from the direction in which the floorplan link was enumerated.
    if capture == "u_lf.u_vsw" and launch.startswith("core:u_lf.u_vs."):
        pin = launch.rsplit(".", 1)[-1]
        if pin in ("sw_v", "sw_d", "sw_w", "sw_lim"):
            return "sw", True, None
        if pin in ("sw_vi", "sw_ri", "sw_fi"):
            return "swr", False, None
    if capture == "u_lf.u_vs" and re.fullmatch(r"core:u_lf\.u_rxsf\.i_(v|x)", launch):
        return "ra", False, None
    if re.fullmatch(r"u_lf\.u_(vs|vq|vn|ve|vsw|rxsf|rxsb)", capture):
        capture += "."
    key = f"{launch}|{capture}"
    for c, rx, fwd in CORE_CLASSES:
        if re.match(rx, key):
            lane = re.search(r"g_ln\[(\d+)\]", key)
            return c, fwd, int(lane.group(1)) if lane and c in H_CLASSES else None
    return None, None, None


def _glob(path):
    """inst path -> Tcl glob: '.' or '/' separators, literal brackets (is_place strips name escapes)."""
    return "*" + path.replace(".", "?").replace("[", "\\[").replace("]", "\\]") + "[./]*"


# DIE-S81-70 11-06 (spec s81_istations_native_spec_1106, form A1): the S81 native binds are FLAT (ot_s81sl_leaf /
# ot_s81sl_vp / ot_s81sl_cst dissolved): the leaf's station chains are bound at the depths the slice instance sets
# (LF_CS_*), as registers named after the flattened path (u_lf.u_vp.g_ln[9].u_cst_hi.gd.s[0].u -> ..u_vp_g_ln_9_u_cst_hi_
# gd_s_0_u..).  Native mode: no re-parameterisation (the depths are bound), the bound depth per class is COUNTED from
# the stage registers and must equal the plan's (fail closed), and the sites use flat-name globs.
NATIVE_MARK = re.compile(r"\bw_(?:u_lf\d*_)?u_vp_g_ln_\d+_u_cst_h[io]_")  # KW-FIX-27: u_lf<k>_ of the image-flat leaf binds


def _flat(path):
    """leaf-relative inst path -> the bind's flattened name stem (u_lf. prefix dropped, [n] -> _n, . -> _)."""
    path = path[len(LEAF_INST) + 1:] if path.startswith(LEAF_INST + ".") else path
    return re.sub(r"\[(\d+)\]", r"_\1", path).replace(".", "_")


LF_PFX = r"(?:u_lf\d*_)?"   # S81-LEAF-FLOOR-2 11-12: image-flat leaf binds name their stage registers g_u_lf<k>_u_... (KW-FIX-27)


def native_params(txt):
    """bound CS_* of a flat native leaf bind, counted from the stage registers (d stages = s_0..s_{d-1}).
    S81-LEAF-FLOOR-2 11-12: the image-flat u_lf<k>_ prefix is allowed in the register names too (it was only allowed in
    NATIVE_MARK, so every lf-prefixed ordinary leaf bind counted 0 on every class: 61 of the 75 r12ng leaf types)."""
    def stages(rx):
        return len({int(j) for j in re.findall(rx + r"_gd_s_(\d+)_u_", txt)})
    have = {}
    for c in {c for c, _, _ in CORE_CLASSES if c != "cs"}:
        if c in H_CLASSES:
            shared = stages(rf"\bg_{LF_PFX}u_vp_g_{c[0]}{c[1]}g_\d+_u_cst")
            lane = max((stages(rf"\bg_{LF_PFX}u_vp_g_ln_{l}_u_cst_{c}") for l in range(16)), default=0)
            have[CLASS_PARAM[c]] = shared + lane
            have[f"CS_{c.upper()}_GS"] = shared
        else:
            have[CLASS_PARAM[c]] = stages(rf"\bg_{LF_PFX}u_cst_{c}")
    groups = {int(g) for g in re.findall(rf"\bg_{LF_PFX}u_vp_g_h[io]g_(\d+)_u_cst_gd_s_", txt)}
    have["CS_H_G"] = 16 // len(groups) if groups else 4
    return have


def leaf_params(txt):
    m = re.search(rf"\bot_s81sl_leaf\b\s*(#\((?P<p>(?:[^()]|\([^()]*\))*)\))?\s*{LEAF_INST}\s*\(", txt)
    if not m:
        raise SystemExit(f"kit_istations: core<->core stations planned but the bound module has no ot_s81sl_leaf {LEAF_INST}")
    return m, {k: int(v) for k, v in re.findall(r"\.(CS_\w+)\s*\(\s*(\d+)\s*\)", m.group("p") or "")}


# DIE-S81-71 11-06 (spec s81_istations_native_spec_1106 "col st -> t0", COORD 17:0x option A1): the col_h9/h10 r0 status
# hop u_r<i>.u_s<k>.st -> u_r<i>.u_t<k'> (core<->core, 657-856 um) is realised IN the col plan_kit RTL as a reset register
# chain cst_st_s0..s<D-1> in front of u_t0.c0 (rtl/dsrom_sys/s81_dv/frame_lp/plan/col_h*_l4_lp_plan_kit.sv).  The bound
# depth is COUNTED from the bound text and must equal the plan's (fail closed); stage j is FIRM at regs_um[j].
COL_ST = re.compile(r"^u_r\d+\.u_s\d+\.st\|u_r\d+\.u_t\d+(\.c[01])?$")


def _col_key(e):
    a, c = e["conn"].split("|")[0], e["conn"].split("|")[-1]
    return f"{e.get('launch', a.replace('core:', ''))}|{e.get('capture', c.replace('core:', ''))}"


def _col_chain(txt, launch, capture):
    """Find actual registers from capture pin back to the source instance's output expression.

    Bound native frame sources use flat concatenations as .st expressions. A source instance's geometric centre or
    another group's globally named cst_st_s* registers are not evidence for this chain.
    """
    launch = re.sub(r'(u_s\d+)_st$', r'\1.st', launch.removeprefix('core:'))
    capture = capture.removeprefix('core:')
    if re.search(r'\.c[01]$', capture):
        target, cport = capture.rsplit('.', 1)
    else:
        target, cport = capture, 'c0'
    if not launch.endswith('.st'):
        return None
    source, sport = launch.rsplit('.', 1)

    def instance_body(path):
        parts = path.split('.')
        for d in range(len(parts)):
            name = '_'.join(parts[d:])
            matches = list(re.finditer(r'\b(?P<name>\w*' + re.escape(name) + r')\s*\((?P<body>.*?)\);', txt, re.S))
            if matches:
                shortest = min(len(m.group('name')) for m in matches)
                matches = [m for m in matches if len(m.group('name')) == shortest]
                if len(matches) == 1:
                    return matches[0].group('body')
                return None
        return None

    tb, sb = instance_body(target), instance_body(source)
    if tb is None or sb is None:
        return None
    c = re.search(r'\.' + re.escape(cport) + r'\s*\(\s*([^()]*)\)', tb)
    s = re.search(r'\.' + re.escape(sport) + r'\s*\(\s*([^()]*)\)', sb)
    if c is None or s is None:
        return None
    norm = lambda x: re.sub(r'\s+', '', x)
    net, source_expr = c.group(1).strip(), norm(s.group(1))
    regs, seen = [], set()
    while norm(net) not in seen:
        if norm(net) == source_expr:
            return regs[::-1]
        seen.add(norm(net))
        # a full-width slice of a declared vector (w_Q[1:0] of 'wire [1:0] w_Q') is the vector itself
        full = re.fullmatch(r'([\w$]+)\s*\[\s*(\d+)\s*:\s*0\s*\]', net)
        if full and re.search(r'\b(?:wire|reg)\s*\[\s*' + full.group(2) + r'\s*:\s*0\s*\]\s*' + re.escape(full.group(1)) + r'\b', txt):
            net = full.group(1)
        if not re.fullmatch(r'[\w$]+', net):
            return []
        alias = re.search(r'\bassign\s+' + re.escape(net) + r'\s*=\s*([^;]+);', txt)
        if alias:
            net = alias.group(1).strip()
            continue
        dm = re.search(r'\belse\s+' + re.escape(net) + r'\s*<=\s*([^;]+);', txt)
        if dm is None:
            return []
        regs.append(net)
        net = dm.group(1).strip()
    return []



def col_st_stations(t, txt, tcl, rep):
    """Place each real native col status chain, grouped by its exact launch and capture pins."""
    groups, es = {}, []
    for e in t.get('internal_stations', []):
        if e.get('conn', '').startswith('bus:'):
            continue
        key = _col_key(e).removeprefix('core:')
        a, sep, c = key.partition('|')
        a, c = a.removeprefix('core:'), c.removeprefix('core:')
        if not sep or not COL_ST.match(a + '|' + c):
            continue
        c = c if re.search(r'\.c[01]$', c) else c + '.c0'
        groups.setdefault((a, c), []).append(e)
        es.append(e)
    if not groups:
        return []
    rows = []
    for (a, c), entries in sorted(groups.items()):
        ns = {len(e['regs_um']) for e in entries}
        sites = {tuple(tuple(p) for p in e['regs_um']) for e in entries}
        if len(ns) != 1 or len(sites) != 1:
            raise SystemExit(f'kit_istations: col st {a} -> {c}: entries disagree '
                             f'(depths {sorted(ns)}, {len(sites)} site lists; fail closed)')
        depth, points = next(iter(ns)), next(iter(sites))
        chain = _col_chain(txt, a, c)
        actual = chain if chain is not None else []
        for q, (x, y) in zip(actual, points):
            tcl.append(f'is_place {{*{q}*}} {x} {y} cst:st')
        row = dict(stages=depth, entries=len(entries), regs=actual, sites=[list(p) for p in points])
        if len(groups) > 1:
            row.update(launch=a, capture=c)
        if len(actual) != depth:
            row['bound_stages'] = len(actual)
        if chain is None:
            row['source_unresolved'] = True
        rows.append(row)
    # Preserve the single-chain receipt shape used by existing col kits.
    rep.append(dict(col_st=rows[0]) if len(rows) == 1 else dict(col_st_groups=rows))
    return es



def core_stations(t, txt, apply, htree, tcl, rep, source_sha=None, native_manifest=None, wrapper_sources=None):
    """Map core<->core entries onto the leaf's station chains; returns the (maybe re-parameterised) bound text.
    KW-FIX-27 (OWNER 11-03 only sign-off blocks): plan stations here are sites, the bound RTL holds the stages.  One
    interface is one chain, so its depth is the deepest entry, sited from its deepest entries.  What the bound text
    does not show (no class, a depth a flat bind cannot count) is reported in the receipt, and GPL places those flops."""
    groups = {}
    unmapped = []
    col = col_st_stations(t, txt, tcl, rep)
    for e in t.get("internal_stations", []):
        if e.get("conn", "").startswith("bus:") or any(e is c for c in col):
            continue
        c, fwd, lane = core_class(e)
        if c is None:
            unmapped.append(e["conn"])
            continue
        regs = [list(r) for r in e["regs_um"]]
        if not fwd:
            regs.reverse()
        groups.setdefault((c, lane), []).append((regs, int(e.get("bits", 1)), e["conn"]))
    if unmapped:
        rep.append(dict(core_unmapped=sorted(set(unmapped))))
    if not groups:
        if t.get("clock", {}).get("soft_reg_banks"):
            raise ValueError("soft CS banks require mapped native core station rows; refusing an unconsumed bank manifest")
        return txt
    native = not re.search(rf"\bot_s81sl_leaf\b[^;]*?\b{LEAF_INST}\s*\(", txt) and bool(NATIVE_MARK.search(txt))
    depth = {}
    merged = {}
    for key, es in list(groups.items()):
        c, lane = key
        deep = max(len(r) for r, _, _ in es)
        if len({len(r) for r, _, _ in es}) > 1:
            merged[f"{c}{'' if lane is None else lane}"] = sorted({len(r) for r, _, _ in es})
            groups[key] = es = [x for x in es if len(x[0]) == deep]
        if c == "cs" and deep and native:
            rep.append(dict(cs_stations_unrealized=deep))   # the flat bind's RTL holds no such stage; sign-off judges the hop
            continue
        if c == "cs" and deep:
            raise SystemExit("kit_istations: vn_a -> vn_b c_s stations planned, but vn_b's chain adders read c_s on a "
                             "fixed edge (hard cores): no RTL realises them; re-plan vn_a / vn_b within reach")
        depth[c] = max(depth.get(c, 0), deep)
    h_lanes = {}
    if "hi" in depth or "ho" in depth:
        # DIE-S81-69 11-06: the leaf RTL applies CS_HI_D / CS_HO_D to all 16 lanes (one depth per class: the static
        # schedule holds whatever lanes the plan sited).  The planner sites a lane's stations only where that lane's
        # hop exceeds reach, so hi and ho may be sited on different lanes (kv_leaf t1/t3/t4/t5).  A lane without a
        # sited entry for a class gets its stage(s) placed by GPL, exactly like the lanes sited in neither class;
        # the unequal-depth checks above still fail closed.  Reported (h_lanes), not failed.
        lanes = {lane for (c, lane) in groups if c in H_CLASSES}
        for c in H_CLASSES:
            if c in depth:
                sited = sorted(l for (cc, l) in groups if cc == c)
                h_lanes[c] = dict(sited=sited, unsited_of_planned=sorted(lanes - set(sited)))
    if native:
        m, have = None, native_params(txt)
    else:
        m, have = leaf_params(txt)
    want = {CLASS_PARAM[c]: d for c, d in depth.items() if c != "cs"}
    G, GSI, GSO = htree
    if apply and not native:
        want.update(CS_H_G=G, CS_HI_GS=min(GSI, want.get("CS_HI_D", 0)), CS_HO_GS=min(GSO, want.get("CS_HO_D", 0)))
        merged = dict(have)
        merged.update(want)
        ps = ", ".join(f".{k}({v})" for k, v in sorted(merged.items()))
        rest = [p.strip() for p in re.split(r",(?![^()]*\))", m.group("p") or "") if p.strip() and not p.strip().startswith(".CS_")]
        newp = ", ".join(rest + [ps])
        txt = txt[:m.start()] + f"ot_s81sl_leaf #({newp}) {LEAF_INST} (" + txt[m.end():]
        m, have = leaf_params(txt)
    counted = {}
    for k, v in sorted(want.items()):
        if k.endswith("_D") and have.get(k, 0) != v:
            if not native:
                raise SystemExit(f"kit_istations: leaf RTL {k} = {have.get(k, 0)} but the plan stations {v} stage(s) "
                                 "(--apply sets the plan's depths)")
            counted[k] = dict(plan=v, counted=have.get(k, 0))
    if native:
        counted.update({k: dict(plan=0, counted=v) for k, v in have.items() if k.endswith("_D") and v and k not in want})
    G, GSI, GSO = have.get("CS_H_G", 4), have.get("CS_HI_GS", 0), have.get("CS_HO_GS", 0)

    def centroid(es, j):
        es = [x for x in es if len(x[0]) > j]
        w = sum(b for _, b, _ in es)
        return (round(sum(r[j][0] * b for r, b, _ in es) / w, 3), round(sum(r[j][1] * b for r, b, _ in es) / w, 3))

    sites = []
    for c, d in sorted(depth.items()):
        if c in H_CLASSES:
            gs = GSI if c == "hi" else GSO
            for j in range(d):
                shared = j < gs if c == "hi" else j >= d - gs
                if shared:
                    for g in range(16 // G):
                        es = [x for l in range(G * g, G * g + G) for x in groups.get((c, l), []) if len(x[0]) > j]
                        if not es:
                            continue                # no sited lane in this group: GPL places the shared stage
                        jj = j if c == "hi" else j - (d - gs)
                        sites.append((f"{LEAF_INST}.u_vp.g_{c}g[{g}].u_cst.gd.s[{jj}].u", centroid(es, j), c))
                else:
                    jj = j - gs if c == "hi" else j
                    for l in sorted(l for (cc, l) in groups if cc == c):
                        if any(len(x[0]) > j for x in groups[(c, l)]):      # a shallower lane: GPL places this stage
                            sites.append((f"{LEAF_INST}.u_vp.g_ln[{l}].u_cst_{c}.gd.s[{jj}].u", centroid(groups[(c, l)], j), c))
        else:
            for j in range(d):
                sites.append((f"{LEAF_INST}.u_cst_{c}.gd.s[{j}].u", centroid(groups[(c, None)], j), c))
    exact_globs = set()
    exact_registers = []
    if t.get("clock", {}).get("soft_reg_banks"):
        if not native:
            raise ValueError("soft CS banks require actual native-flat RTL")
        import soft_cs_placement
        banks, exact_globs = soft_cs_placement.prepare(t, txt, source_sha, native_manifest, wrapper_sources)
        import fnmatch
        from core_station_inventory import native_banks
        exact_registers = [r["name"] for b in native_banks(txt) for r in b["registers"]
                           if any(fnmatch.fnmatchcase(r["name"], g) for g in exact_globs)]
        txt = soft_cs_placement.preserve_drivers(txt, banks)
        tcl.extend(soft_cs_placement.emit(banks))
        rep.append(dict(soft_reg_banks=[dict(id=b["id"], flops=len(b["bit_sites_um"]),
                                            cell_glob=b["cell_glob"]) for b in banks]))
    for nm, (x, y), c in sites:
        pat = "*" + _flat(nm) + "_*" if native else _glob(nm)
        if not any(fnmatch.fnmatchcase(r, pat) for r in exact_registers):
            tcl.append(f"is_place {{{pat}}} {x} {y} cst:{c}")
    rep.append(dict(core_classes={c: dict(param=CLASS_PARAM.get(c), stages=d,
                                          entries=sum(len(v) for (cc, _), v in groups.items() if cc == c))
                                  for c, d in sorted(depth.items())},
                    h_tree=dict(G=G, GS_IN=GSI, GS_OUT=GSO), h_lanes=h_lanes, placed_stages=len(sites),
                    **({"merged_depths": merged} if merged else {}), **({"native_depth_differs": counted} if counted else {}),
                    bind="native_flat" if native else "leaf_instance"))
    return txt


# CODEX-PICKUP-KV 11-01 (KV HHP joint event): a relay key below a clock-landing ring instance (u_cland_*) names an
# EXISTING ring flop that landing_placement.tcl packs into its ring band; that hook runs AFTER istations.tcl
# (face_flops.tcl tail), so such a key is placed by relay_sites_post_tcl(), sourced after the landing hook.
RING_KEY = re.compile(r"(^|[./])u_cland_")


RELAY_SPLIT_TCL = r"""# RESET-RELAY-GEN-1530 11-21 plan relay_split (opt-in partition_types[].relay_split, written by reset_leg_plan.py from the
# newest placed kit): a relay flop whose sinks no one site reaches is DUPLICATED, one copy per sink cluster: the copy takes
# the same D / clock / reset nets (register duplication, function and release cycle unchanged, 0 cycles) and the listed
# sink pins move from the flop's output net to the copy's.  The output net is the end of the flop's single-load BUF / INV
# chain (ASAP7 maps an active-low relay to DFFASRHQN + INV: the sinks hang on the INV output); the chain is copied with
# the flop.  Flop keys resolve over flip-flops only (as rs_place_all), sink keys over flops first, then any instance (a
# hard core).  Rows run in order (a row may list copies made by an earlier row as sinks).  The copy of flop key K is
# named K__rs<n>, so its plan relay_sites key seats it (rs_place_all, next).
proc rs_key {nm} {
  set k [string map {\\ {}} $nm]
  regsub {\$_[A-Za-z0-9_]*$} $k {} k
  regsub {^(u_(?:y|lk)_xd_.*)_k([0-9]+)_([0-9]+)([.]|$)} $k {\1_\2_\3\4} k
  return $k
}
# RS-KEY-PREFIX (S6 12-02): the dump names carry the bound prefix (u_bound.u_y_xd_x_d_k0_3.q), and rs_key's u_y_xd_ rename is
# anchored at the name start, so the renamed key was never built for them: every stage flop of a relay_depth row missed its
# relay_split row (t55 flop:u_y_xd_lpad_leafdn_i0_d_0_3.q missing, 5 clones never made, SEAT-MISS 10 of 67).  Candidate keys of
# one instance name: rs_key of the full name, its prefix-stripped form (as before), and rs_key of the prefix-stripped name.
proc rs_keys {nm} {
  set a [rs_key $nm]
  set b [rs_key [regsub {^[^./]*[./]} $nm {}]]
  return [lsort -unique [list $a [regsub {^[^./]*[./]} $a {}] $b]]
}
# S81-CLASSCOPY 11-24 (relay_split[].unbuffer, opt-in per row): the fan-out BUF tree synthesis put on the flop hides the sinks,
# so every non-inverting BUF load (not fixed / dont_touch, no port on its net) is dissolved first (its loads re-hung on the
# flop's net), and a listed sink behind an INV load gets a copy of that INV on the clone (same polarity; 0 cycles).
proc rs_unbuf {net} {
  set n 0; set again 1
  while {$again} {
    set again 0
    foreach it [$net getITerms] {
      if {[$it isOutputSignal]} continue
      set ci [$it getInst]
      if {![regexp {^BUF} [[$ci getMaster] getName]] || [$ci isFixed] || [$ci isDoNotTouch]} continue
      set on ""
      foreach o [$ci getITerms] { if {[$o isOutputSignal] && [$o getNet] ne "NULL" && [$o getNet] ne ""} { set on [$o getNet] } }
      if {$on eq "" || $on eq $net || [llength [$on getBTerms]] || [$on isDoNotTouch]} continue
      foreach l [$on getITerms] { if {![$l isOutputSignal]} { $l disconnect; $l connect $net } }
      odb::dbInst_destroy $ci; odb::dbNet_destroy $on
      incr n; set again 1; break
    }
  }
  return $n
}
# RELAY-SPLIT-STOP (S81-LEAF, COORD 12-25: ten of eleven T29 leaf rows named connections that do not exist; the misses were one word in a log line and
# reset hops up to 773 um stayed): an entry that is not found or not applied stops the kit, with the named source and the real driver of the sink.
# Only a name in the row's own absent_ok list may miss.
proc rs_real_driver {s} {
  set out {}
  foreach it [$s getITerms] {
    if {[$it isOutputSignal]} continue
    set mt [$it getMTerm]; set pin [$mt getName]
    if {[$mt getSigType] in {POWER GROUND CLOCK} || $pin eq "CLK"} continue
    set n [$it getNet]
    if {$n eq "NULL" || $n eq ""} { lappend out "$pin<-(no net)"; continue }
    set cells 0; set d ""
    while {$cells <= 20} {
      set d ""
      foreach o [$n getITerms] { if {[$o isOutputSignal]} { set d [$o getInst]; break } }
      if {$d eq "" || ![regexp {^(BUF|INV|HB|CKINV)} [[$d getMaster] getName]]} break
      set up ""
      foreach i [$d getITerms] { if {![$i isOutputSignal] && [[$i getMTerm] getSigType] ni {POWER GROUND}} { set up [$i getNet] } }
      if {$up eq "" || $up eq "NULL"} break
      set n $up; incr cells
    }
    if {$d ne ""} { set w [$d getName] } elseif {[llength [$n getBTerms]]} { set w "port [[lindex [$n getBTerms] 0] getName]" } else { set w "net [$n getName] without driver" }
    lappend out "$pin<-$w[expr {$cells ? " through $cells buffers" : {}}]"
  }
  set k [llength $out]
  return "[join [lrange $out 0 5] {, }][expr {$k > 6 ? " and [expr {$k - 6}] more pins" : {}}]"
}
proc rs_split_stop {bad} {
  global rs_split_ok
  if {![info exists rs_split_ok]} { set rs_split_ok [dict create] }
  set n 0
  foreach b $bad {
    lassign $b fk key why
    if {[dict exists $rs_split_ok $fk] && $key in [dict get $rs_split_ok $fk]} { puts "OT_RELAY_SPLIT_ABSENT_OK source $fk entry $key: $why"; continue }
    puts "OT_RELAY_SPLIT_MISS source $fk entry $key: $why"; incr n
  }
  if {$n} { error "OT_RELAY_SPLIT_STOP $n relay_split entries were not found or not applied (OT_RELAY_SPLIT_MISS lines above): correct the row, or name them in its absent_ok" }
}
proc rs_split_all {rows} {
  global ff_blk is_miss
  set bad {}
  set by [dict create]; set dup [dict create]; set byf [dict create]; set dupf [dict create]
  foreach i [$ff_blk getInsts] {
    set isff [string match "*DFF*" [[$i getMaster] getName]]
    foreach c [rs_keys [$i getName]] {
      set a [string map {/ .} $c]
      if {[dict exists $by $a]} { dict set dup $a 1 } else { dict set by $a $i }
      if {$isff} { if {[dict exists $byf $a]} { dict set dupf $a 1 } else { dict set byf $a $i } }
    }
  }
  set nc 0; set nm 0; set miss {}; set nub 0; set nic 0; set ub ""
  foreach row $rows {
    set ub ""; lassign $row fk clones ub
    set fa [string map {/ .} $fk]
    if {![dict exists $byf $fa] || [dict exists $dupf $fa]} { lappend miss "flop:$fk"; lappend bad [list $fk $fk "source register [expr {[dict exists $byf $fa] ? {is not unique} : {is not in the netlist}}]"]; continue }
    set f [dict get $byf $fa]
    set n0 ""; set qm ""
    foreach it [$f getITerms] {
      if {[$it isOutputSignal] && [$it getNet] ne "NULL" && [$it getNet] ne ""} { set n0 [$it getNet]; set qm [[$it getMTerm] getName]; break }
    }
    if {$n0 eq ""} { lappend miss "q:$fk"; lappend bad [list $fk $fk "source register drives no net"]; continue }
    # single-load BUF / INV chain after the flop (<= 4 cells): the sinks hang on its last net
    set chain {}; set qn $n0
    for {set h 0} {$h < 4} {incr h} {
      set ld {}
      foreach it [$qn getITerms] { if {![$it isOutputSignal]} { lappend ld $it } }
      if {[llength $ld] != 1 || [llength [$qn getBTerms]]} break
      set ci [[lindex $ld 0] getInst]
      if {![regexp {^(BUF|INV|HB)} [[$ci getMaster] getName]]} break
      set on ""
      foreach it [$ci getITerms] { if {[$it isOutputSignal] && [$it getNet] ne "NULL" && [$it getNet] ne ""} { set on [$it getNet] } }
      if {$on eq ""} break
      lappend chain [list $ci [[lindex $ld 0] getMTerm]]
      set qn $on
    }
    # unbuffer row: dissolve the BUF tree, then one INV level is transparent: net name -> {INV inst, its input MTerm, its output MTerm}
    set invn [dict create]
    if {$ub ne ""} {
      incr nub [rs_unbuf $qn]
      foreach it [$qn getITerms] {
        if {[$it isOutputSignal]} continue
        set ci [$it getInst]
        if {![regexp {^INV} [[$ci getMaster] getName]] || [$ci isDoNotTouch]} continue
        foreach o [$ci getITerms] { if {[$o isOutputSignal] && [$o getNet] ne "NULL" && [$o getNet] ne "" && ![llength [[$o getNet] getBTerms]]} {
          incr nub [rs_unbuf [$o getNet]]; dict set invn [[$o getNet] getName] [list $ci [$it getMTerm] [$o getMTerm]] } }
      }
    }
    set raw [$f getName]
    foreach cl $clones {
      lassign $cl ck sinks
      set suf [string range $ck [string length $fk] end]
      if {[regexp {^(.*?)(\$_[A-Za-z0-9_]*)$} $raw -> b t]} { set cn "$b$suf$t" } else { set cn "$raw$suf" }
      set cf [odb::dbInst_create $ff_blk [$f getMaster] $cn]
      is_dff_reset
      if {$cf eq "NULL" || $cf eq ""} { lappend miss "clone:$ck"; lappend bad [list $fk $ck "copy could not be made (name in use?)"]; continue }
      foreach it [$f getITerms] {
        if {[$it isOutputSignal]} continue
        set st [[$it getMTerm] getSigType]
        if {$st eq "POWER" || $st eq "GROUND"} continue
        set n2 [$it getNet]; if {$n2 eq "NULL" || $n2 eq ""} continue
        [$cf findITerm [[$it getMTerm] getName]] connect $n2
      }
      set cur [odb::dbNet_create $ff_blk [format "ot_rss_%05d_q" $nc]]
      [$cf findITerm $qm] connect $cur
      set loc [$f getLocation]
      foreach ce [list $cf] { $ce setLocation [lindex $loc 0] [lindex $loc 1]; $ce setPlacementStatus PLACED }
      set j 0
      foreach lk $chain {
        lassign $lk ci imt
        set cc [odb::dbInst_create $ff_blk [$ci getMaster] [format "ot_rss_%05d_c%d" $nc $j]]
        [$cc findITerm [$imt getName]] connect $cur
        set cur [odb::dbNet_create $ff_blk [format "ot_rss_%05d_n%d" $nc $j]]
        foreach it [$ci getITerms] { if {[$it isOutputSignal]} { [$cc findITerm [[$it getMTerm] getName]] connect $cur } }
        $cc setLocation [lindex $loc 0] [lindex $loc 1]; $cc setPlacementStatus PLACED
        incr j
      }
      set ckeys [list [string map {/ .} $ck]]
      foreach x [rs_keys $cn] { lappend ckeys [string map {/ .} [regsub {^[^./]*[./]} $x {}]] [string map {/ .} $x] }
      foreach c [lsort -unique $ckeys] {
        dict set by $c $cf; dict set byf $c $cf
      }
      incr nc; set icp [dict create]
      foreach sk $sinks {
        set sa [string map {/ .} $sk]
        if {[dict exists $byf $sa] && ![dict exists $dupf $sa]} { set s [dict get $byf $sa] } elseif {[dict exists $by $sa] && ![dict exists $dup $sa]} { set s [dict get $by $sa] } else { lappend miss "sink:$sk"; lappend bad [list $fk $sk "sink (copy $ck) is not in the netlist or not unique"]; continue }
        set hit 0
        foreach it [$s getITerms] {
          if {[$it isOutputSignal]} continue
          set sn [$it getNet]
          if {$sn eq "NULL" || $sn eq ""} continue
          if {$sn eq $qn} { $it disconnect; $it connect $cur; set hit 1; continue }
          if {$ub eq "" || ![dict exists $invn [$sn getName]]} continue
          set nk [$sn getName]
          if {![dict exists $icp $nk]} {
            lassign [dict get $invn $nk] iv im om
            set ic [odb::dbInst_create $ff_blk [$iv getMaster] [format "ot_rss_%05d_i%d" $nc [dict size $icp]]]
            [$ic findITerm [$im getName]] connect $cur
            set inn [odb::dbNet_create $ff_blk [format "ot_rss_%05d_in%d" $nc [dict size $icp]]]
            [$ic findITerm [$om getName]] connect $inn
            $ic setLocation [lindex $loc 0] [lindex $loc 1]; $ic setPlacementStatus PLACED
            dict set icp $nk $inn; incr nic
          }
          $it disconnect; $it connect [dict get $icp $nk]; set hit 1
        }
        if {$hit} { incr nm } else { lappend miss "pin:$sk"; lappend bad [list $fk $sk "source does not drive the sink (copy $ck); real driver: [rs_real_driver $s]"] }
      }
    }
  }
  if {$nub} { puts "OT_RELAY_SPLIT_UNBUF $nub fan-out BUF cells dissolved, $nic INV copies" }
  puts "OT_RELAY_SPLIT [llength $rows] flops, $nc copies, $nm sink pins moved (missing: [llength $miss] [lrange $miss 0 7])"
  if {[llength $miss]} { lappend is_miss "relay_split:[llength $miss]" }
  rs_split_stop $bad
}
"""


def _split_call(rows):
    def b(x):
        return "{" + x + "}"
    ok = " ".join(b(r["flop"]) + " " + b(" ".join(b(x) for x in r["absent_ok"])) for r in rows if r.get("absent_ok"))
    ok = "set rs_split_ok [dict create " + ok + "]\n" if ok else ""
    return ok + "rs_split_all [list " + " ".join(
        b(b(r["flop"]) + " " + b(" ".join(b(b(c["name"]) + " " + b(" ".join(b(s) for s in c["sinks"]))) for c in r["clones"])) + (" 1" if r.get("unbuffer") else ""))
        for r in rows) + "]"


def _check_split(tn, rows):
    bad = re.compile(r"[{}\\\s]")
    if not isinstance(rows, list):
        raise SystemExit(f"kit_istations: {tn}: relay_split must be a list")
    for r in rows:
        f = r.get("flop") if isinstance(r, dict) else None
        if not isinstance(f, str) or not f or bad.search(f) or not isinstance(r.get("clones"), list) or not r["clones"]:
            raise SystemExit(f"kit_istations: {tn}: relay_split row {r!r}: needs flop and clones")
        ok = r.get("absent_ok", [])
        named = {f} | {x for c in r["clones"] if isinstance(c, dict) for x in [c.get("name"), *(c.get("sinks") or [])]}
        if not isinstance(ok, list) or not all(isinstance(x, str) and x in named for x in ok) or (ok and not str(r.get("note") or "").strip()):
            raise SystemExit(f"kit_istations: {tn}: relay_split[{f}] absent_ok {ok!r}: a list of names of this row, with a note that says why")
        for c in r["clones"]:
            n, ss = c.get("name"), c.get("sinks")
            if not (isinstance(n, str) and re.fullmatch(re.escape(f) + r"__rs\d+", n)) or not ss or \
                    not all(isinstance(x, str) and x and not bad.search(x) for x in ss):
                raise SystemExit(f"kit_istations: {tn}: relay_split[{f}] clone {c!r}: name {f}__rs<n> and sink keys")


def _relay_dict(rs):
    return "rs_place_all [dict create " + " ".join(f"{{{k}}} {{{v[0]:g} {v[1]:g}}}" for k, v in sorted(rs.items())) + "]"


MACRO_CROSS_TCL = r"""# DIE-HEAD-79 11-07 plan macro_cross (opt-in partition_types[].macro_cross): a registered hop that must cross a hard core.
# Repair buffers cannot sit over the core, so legalisation dropped them in the channels beside it: the net detoured on low
# metal (hd_tile R 9.8 kohm, slew up to 645 ps) where the straight M6/M7 crossing measured R 3.6 kohm, C 28 fF.  One strong
# driver at the launch side, then the net stays untouched by every repair step.  A buffer only: function and cycles unchanged.
proc mc_drive_all {sink_glob sink_pin cell} {
  global ff_blk ff_dbu is_fh is_miss
  set m [[ord::get_db] findMaster $cell]
  if {$m eq "NULL"} { error "OT_MACRO_CROSS: no master $cell" }
  set n 0
  foreach i [$ff_blk getInsts] {
    set nm [string map {\\ {}} [$i getName]]
    if {![string match $sink_glob $nm]} continue
    set d [$i findITerm $sink_pin]
    set src [$d getNet]
    if {$src eq "NULL"} { lappend is_miss "macro_cross:$nm"; continue }
    set drv ""
    foreach t [$src getITerms] { if {[$t isOutputSignal]} { set drv [$t getInst] } }
    if {$drv eq ""} { lappend is_miss "macro_cross:$nm:nodrv"; continue }
    # the logic cell behind a Q inverter is not placed yet: the launch site is the flop that feeds it
    set at $drv
    if {![string match "*DFF*" [[$at getMaster] getName]]} {
      foreach t [$at getITerms] { if {[$t isInputSignal] && [$t getNet] ne "NULL"} {
        foreach u [[$t getNet] getITerms] { if {[$u isOutputSignal] && [string match "*DFF*" [[[$u getInst] getMaster] getName]]} { set at [$u getInst] } } } }
    }
    set b [odb::dbInst_create $ff_blk $m "ot_mc_drv_$n"]
    set w [odb::dbNet_create $ff_blk "ot_mc_x_$n"]
    $w setSigType SIGNAL
    $d disconnect; $d connect $w
    foreach t [$b getITerms] {
      if {[$t isInputSignal]} { $t connect $src } elseif {[$t isOutputSignal]} { $t connect $w }
    }
    lassign [$at getLocation] ax ay
    set got [ff_put_near $b $ax $ay]
    if {$got eq ""} { lappend is_miss "macro_cross:$nm:noplace"; continue }
    puts $is_fh "[$b getName]\trelay\t[expr {[lindex $got 0] / double($ff_dbu)}]\t[expr {[lindex $got 1] / double($ff_dbu)}]\t-"
    $w setDoNotTouch 1; $b setDoNotTouch 1
    incr n
  }
  puts "OT_MACRO_CROSS $sink_glob: $n drivers $cell, nets dont_touch"
  if {!$n} { error "OT_MACRO_CROSS: no sink matched $sink_glob" }
}
"""


def macro_cross_lines(tn, t):
    """plan macro_cross -> istations.tcl lines; [] when absent.  Entries: {sink_glob, sink_pin, cell}"""
    mc = t.get("macro_cross") or []
    for e in mc:
        if set(e) != {"sink_glob", "sink_pin", "cell"}:
            raise SystemExit(f"kit_istations: {tn}: macro_cross entry {e}")
    if not mc:
        return []
    return [MACRO_CROSS_TCL] + ["mc_drive_all {%s} %s %s" % (e["sink_glob"], e["sink_pin"], e["cell"]) for e in mc]


def relay_sites_file_specs(env=None):
    """OT_RELAY_SITES_FILE = "PATH:SHA256[,PATH:SHA256 ...]" -> [(path, sha256)]; [] when unset (the default: unchanged kits).
    ':' ends a path for kit_wave.abs_paths (its pre-gen check looks for every absolute path in the gen env); '@' (the first form) is read too, outside kit_wave."""
    raw = ((os.environ if env is None else env).get("OT_RELAY_SITES_FILE") or "").strip()
    out = []
    for e in raw.split(",") if raw else []:
        m = re.fullmatch(r"(/[^@:,\s]+)[:@]([0-9a-f]{64})", e.strip())
        if not m:
            raise SystemExit(f"kit_istations: OT_RELAY_SITES_FILE entry {e!r} is not /absolute/path:<64-digit sha256>")
        out.append(m.groups())
    return out


PLAN_SHA256 = None              # sha256 of the plan file this process builds from (main here, gen_phys.write_type_kit); judged only with OT_RELAY_SITES_FILE


DLY_TRIM = ()                   # delay lines this kit builds with their read bits only (dly_trim_kit.py; main here, gen_phys.write_type_kit); () = none


def set_plan_sha(plan):
    global PLAN_SHA256
    import hashlib
    PLAN_SHA256 = hashlib.sha256(Path(plan).read_bytes()).hexdigest() if plan and Path(plan).is_file() else None


def merged_relay_sites(tn, t, env=None):
    """the plan row's relay_sites plus the released addition files of OT_RELAY_SITES_FILE -> (sites, records).  The plan and its sha are untouched.
    A file is JSON {"type": tn, "plan_sha256": ..., "relay_sites": {key: [x_um, y_um]}, ...}.  Refused (SystemExit): other bytes than the named
    sha256, another type, another plan (or a plan this process does not know), a key the plan row or an earlier file already has, a site that is not two finite numbers inside the outline."""
    import hashlib
    sites = dict(t.get("relay_sites") or {})
    recs = []
    for path, sha in relay_sites_file_specs(env):
        try:
            raw = Path(path).read_bytes()
        except OSError as e:
            raise SystemExit(f"kit_istations: OT_RELAY_SITES_FILE {path}: {e}")
        if hashlib.sha256(raw).hexdigest() != sha:
            raise SystemExit(f"kit_istations: OT_RELAY_SITES_FILE {path}: sha256 differs from the named {sha[:12]}")
        try:
            doc = json.loads(raw)
        except ValueError as e:
            raise SystemExit(f"kit_istations: OT_RELAY_SITES_FILE {path}: not JSON ({e})")
        add = doc.get("relay_sites") if isinstance(doc, dict) else None
        if not isinstance(add, dict) or not add or doc.get("type") != tn:
            raise SystemExit(f"kit_istations: OT_RELAY_SITES_FILE {path}: needs type {tn!r} and a non-empty relay_sites object")
        if not PLAN_SHA256 or doc.get("plan_sha256") != PLAN_SHA256:
            raise SystemExit(f"kit_istations: OT_RELAY_SITES_FILE {path}: is for plan {str(doc.get('plan_sha256'))[:12]}, this kit builds from {str(PLAN_SHA256)[:12]}")
        dup = sorted(set(add) & set(sites))
        if dup:
            raise SystemExit(f"kit_istations: OT_RELAY_SITES_FILE {path}: {len(dup)} key(s) already have a site, first {dup[0]}")
        w, h = t["outline_um"]
        for k, v in add.items():
            if not (isinstance(v, list) and len(v) == 2 and all(isinstance(a, (int, float)) and not isinstance(a, bool) for a in v)
                    and 0 <= v[0] <= w and 0 <= v[1] <= h):
                raise SystemExit(f"kit_istations: OT_RELAY_SITES_FILE {path}: site of {k} is not [x_um, y_um] inside the outline: {v!r}")
        sites.update(add)
        recs.append(dict(path=path, sha256=sha, keys=len(add), plan_sha256=PLAN_SHA256))
    return sites, recs


def _relay_dict_strict(rs):
    """the keys of the addition files: the same seating, but a key that matches no register, or a register without a free place, stops the hook (the plan's own keys keep their setting).
    `array set ::env`, not `set ::env(NAME)`: gen_phys.gen_knobs drops every knob that a tcl text of this file assigns by name."""
    return ("foreach rs_v {OT_RELAY_SITES_UNMATCHED_STOP OT_RELAY_SITES_UNMATCHED_MAX} { if {[info exists ::env($rs_v)]} { set rs_old($rs_v) $::env($rs_v) } }\n"
            "array set ::env {OT_RELAY_SITES_UNMATCHED_STOP 1 OT_RELAY_SITES_UNMATCHED_MAX 0}; set rs_m0 [llength $::is_miss]\n" + _relay_dict(rs) + "\n"
            "if {[llength $::is_miss] > $rs_m0} { error \"OT_RELAY_SITES_FILE: [expr {[llength $::is_miss] - $rs_m0}] register(s) of the addition files found no free place: [lrange $::is_miss $rs_m0 [expr {$rs_m0 + 5}]]\" }\n"
            "foreach rs_v {OT_RELAY_SITES_UNMATCHED_STOP OT_RELAY_SITES_UNMATCHED_MAX} { if {[info exists rs_old($rs_v)]} { set ::env($rs_v) $rs_old($rs_v) } else { unset ::env($rs_v) } }\n"
            "unset -nocomplain rs_old rs_v rs_m0")


def relay_sites_lines(tn, t):
    """plan relay_sites (+ OT_RELAY_SITES_FILE) -> istations.tcl lines (RELAY_TCL + rs_place_all of the non-ring keys); [] when absent"""
    rs, recs = merged_relay_sites(tn, t)
    sp = t.get("relay_split") or []
    if not rs and not sp:                                               # (an addition file always has keys)
        return rank_sites_lines(tn, t)                                  # RANK-SEAT: a rank line needs no per-flop key
    for k, v in rs.items():
        if not (isinstance(v, list) and len(v) == 2 and all(isinstance(a, (int, float)) for a in v)):
            raise SystemExit(f"kit_istations: {tn}: relay_sites[{k}] must be [x_um, y_um]")
    _check_split(tn, sp)
    own = t.get("relay_sites") or {}
    pre = {k: v for k, v in rs.items() if not RING_KEY.search(k) and k in own}
    add = {k: v for k, v in rs.items() if k not in own}
    trim_note = []
    if DLY_TRIM:                                                        # narrowed lines have new bit numbers; the keys carry the bound source's
        import dly_trim_kit as DTK
        pre, r1 = DTK.rename_keys(pre, DLY_TRIM)
        add, r2 = DTK.rename_keys(add, DLY_TRIM)
        if r1 or r2:
            trim_note = [f"{DTK.TAG}{DTK.tag(DLY_TRIM)} ({len(r1) + len(r2)} keys)"]
    if any(RING_KEY.search(k) for k in add):
        raise SystemExit(f"kit_istations: {tn}: OT_RELAY_SITES_FILE names a landing ring register, which only the plan row may seat")
    # RESET-RELAY-GEN-1530: the copies exist before rs_place_all seats them (relay_sites keys K__rs<n>)
    # RANK-SEAT: rank lines after the per-flop keys (a keyed sample bit of a rank is re-seated on the line with the rest)
    return trim_note + [f"# OT_RELAY_SITES_FILE sha256 {q['sha256']} keys {q['keys']} {q['path']}" for q in recs] + [RELAY_TCL] + ([RELAY_SPLIT_TCL, _split_call(sp)] if sp else []) + ([_relay_dict(pre)] if pre else []) + ([_relay_dict_strict(add)] if add else []) + rank_sites_lines(tn, t)


def verify_sites_in_kit(kd, tn, t, env=None):
    """OT_RELAY_SITES_FILE set: istations.tcl of the finished kit names exactly these files and seats every key of them once at its place, else SystemExit.
    KV-PV 12-26: a stage that wrote istations.tcl without the setting left a kit without its 12,194 added places, and nothing stopped.  -> number of places (0 = unset)"""
    rs, recs = merged_relay_sites(tn, t, env)
    if not recs:
        return 0
    f = Path(kd) / "istations.tcl"
    text = f.read_text() if f.is_file() else ""
    want = [f"{q['sha256']} keys {q['keys']} {q['path']}" for q in recs]
    if re.findall(r"(?m)^# OT_RELAY_SITES_FILE sha256 (.+)$", text) != want:
        raise SystemExit(f"kit_istations: {tn}: OT_RELAY_SITES_FILE is set but {f} does not name exactly its {len(want)} file(s)")
    add = {k: [f"{v[0]:g}", f"{v[1]:g}"] for k, v in rs.items() if k not in (t.get("relay_sites") or {})}
    got = {}
    for line in re.findall(r"(?m)^rs_place_all \[dict create (.*)\]$", text):
        for k, x, y in re.findall(r"\{([^{}]+)\} \{(\S+) (\S+)\}", line):
            got.setdefault(k, []).append([x, y])
    bad = [k for k, v in add.items() if got.get(k) != [v]]
    if bad:
        raise SystemExit(f"kit_istations: {tn}: {f} seats {len(add) - len(bad)} of the {len(add)} places of OT_RELAY_SITES_FILE, first other: {bad[0]} {got.get(bad[0])}")
    return len(add)


def relay_sites_post_tcl(tn, t):
    """ring-flop relay keys (RING_KEY) -> face_flops.tcl tail lines run after the landing placement hook (the ring
    band packing would otherwise move them back); None when there is none.  Needs rs_place_all from istations.tcl."""
    relay_sites_lines(tn, t)                                            # same validation
    post = {k: v for k, v in (t.get("relay_sites") or {}).items() if RING_KEY.search(k)}
    if not post:
        return None
    return ("uplevel #0 {\nset is_fh [open $::env(RESULTS_DIR)/ot_face_flops.txt a]\n" + _relay_dict(post)
            + "\nclose $is_fh\n}")


def relay_sites_only_tcl(tn, t):
    """DIE-KV-60 11-01: a bound kit with plan relay_sites but no native station sidecar (e.g. the KV hard PHY
    wrappers) still gets its FIRM relay sites: the same istations.tcl form, relay part only; None when absent."""
    rs = relay_sites_lines(tn, t)
    if not rs:
        return None
    return _genbug_gate("\n".join([TCL_HEAD] + rs + macro_cross_lines(tn, t) + ["close $is_fh\nputs \"OT_ISTATIONS placed $is_n flops FIRM (missing: [llength $is_miss] $is_miss)\"\nis_coverage_gate"]) + "\n")


def soft_plan_cells(tn, t):
    """Sited logical cells that remain soft after authoritative hard-view resolution.

    A contents entry need not repeat a LEF carried by hard_cores. Use the same
    physical identity/view resolver as gen_phys before emitting DFF guides.
    Partial physical_parts retain their existing soft-container treatment.
    """
    hard = set()
    if any(c.get('lef') for c in t.get('hard_cores', [])):
        import gen_phys
        from types import SimpleNamespace
        placed = {(row[0], row[1]) for row in gen_phys.type_macros(SimpleNamespace(types={tn: t}), tn)}
        for c in t.get('hard_cores', []):
            if not c.get('lef'):
                continue
            identity = (gen_phys.content_physical_identity(c)
                        if 'physical_inst' in c or 'physical_master' in c
                        else (c['inst'], c.get('module', c['inst'])))
            if identity in placed:
                hard.add(c['inst'])
    return [c for c in t.get('contents', [])
            if 'origin_um' in c and not c.get('lef') and c['inst'] not in hard]


def core_pin_stations(tn, t, txt, man, tcl, rep, plan_dir=None, pins=None):
    """SUL0-PINFACE-1 (DIE-QC-97 11-10, COORD geom-1235-1110): per-hard-core pin-face station chains.
    A bus whose face register serves several hard cores at different distances (QC su_lN: u_bin_x_su_c_i -> four
    lane macros, lane3 1.27 mm away) cannot be fixed by one bus chain: its stations sit at one place.  Entries with
    'core' (a hard_cores inst) and 'core_bits' (the bus bits that core reads / drives through this chain) get their
    OWN chain u_ist_<bus>__<core>_<g>_<j> (ot_dp_st, full bus width; bits outside core_bits have no load / a 0 input
    and synthesis drops them):
      * in bus : face register (after bind pads) -> chain -> ONLY the core's instance reads <bus>_q[b], b in core_bits;
      * out bus: core outputs -> chain -> u_bout_<bus>.d bit b (every d bit must belong to exactly one chain).
    Every chain of one bus carries the SAME number of stations (len(regs_um)) so the bus keeps one latency (fail closed
    otherwise); placement is the per_bit is_bits form (each bit on its own L from its face pin to leaf_um, the kit knee
    rule, <= 403 um) with leaf_um at the core pin-face centroid of the chain's bits.
    'core' may be a LIST of hard cores (DIE-QC-97 11-10, l1 east cws0_o strip): ONE chain serves them all (in bus: every
    listed core reads its bits of core_bits from the chain's last station, so a bit two cores share crosses the strip
    once), chain u_ist_<bus>__<core1>_<core2>.._<g>_<j>.  After insertion every core read of a chain is checked to be
    the LAST station of a chain listing that core (check_core_delay: one bus = one latency per consumer).  Returns the
    edited text."""
    es = [e for e in t.get("internal_stations", []) if e.get("core")]
    if not es:
        return txt
    cores = {c["inst"] for c in t.get("hard_cores", [])}
    by = {}
    for e in es:
        if e.get("bit_route") != "per_bit" or "leaf_um" not in e or not e.get("conn", "").startswith("bus:"):
            raise SystemExit(f"kit_istations: {tn}: core station {e.get('conn')} {e.get('core')}: needs bus conn, "
                             "bit_route per_bit and leaf_um")
        cl = core_list(e)
        if len(set(cl)) != len(cl) or any(c not in cores for c in cl):
            raise SystemExit(f"kit_istations: {tn}: core station on unknown / repeated hard core {e['core']}")
        by.setdefault(e["conn"][4:], []).append(e)
    for bus, bes in by.items():
        b = next((x for x in t["buses"] if x["name"] == bus), None)
        if b is None or "face" not in b:
            raise SystemExit(f"kit_istations: {tn}: core station on unknown / faceless bus {bus}")
        ns = {len(e["regs_um"]) for e in bes}
        if len(ns) != 1 or 0 in ns:
            raise SystemExit(f"kit_istations: {tn} {bus}: core chains carry unequal / zero depths {sorted(ns)} "
                             "(one bus = one latency)")
        k = ns.pop()
        n = gen_rtl.sv_id(bus)
        W = bound_bus_width(tn, b, txt, man)
        if re.search(rf"\bu_ist_{re.escape(n)}_(\d+)\b", txt) or re.search(rf"\bu_ist_{re.escape(n)}__", txt):
            raise SystemExit(f"kit_istations: {tn} {bus}: stations already inserted (run on a fresh kit-rtl copy)")
        owner = {}
        for gi, e in enumerate(bes):
            for bit in e["core_bits"]:
                if not 0 <= int(bit) < W:
                    raise SystemExit(f"kit_istations: {tn} {bus}: core_bits {bit} outside bound width {W}")
                if b["dir"] == "out" and int(bit) in owner:
                    raise SystemExit(f"kit_istations: {tn} {bus}: out bit {bit} in two core chains")
                owner.setdefault(int(bit), []).append(gi)
        pads = sorted(int(m) for m in re.findall(rf"\bu_b(?:in|out)_{re.escape(n)}_pad(\d+)\b", txt))
        decl, body, names_all = [], [], []
        chains = []
        tags = [f"{n}__" + "_".join(gen_rtl.sv_id(c) for c in core_list(e)) + f"_{gi}" for gi, e in enumerate(bes)]
        for gi, e in enumerate(bes):
            chains.append([f"u_ist_{tags[gi]}_{j}" for j in range(k)])
        if b["dir"] == "in":
            # A canonical packed receiver drives q/eq; its output connection is not a reader.
            # Validate the whole instance before exempting it from the reader audit below.
            packed = packed_input_delay(tn, b, txt, W, k)
            q, eq = (f"{n}_p{pads[-1]}_q", f"{n}_p{pads[-1]}_eq") if pads else (f"{n}_q", f"{n}_eq")
            lines = txt.split("\n")
            for gi, e in enumerate(bes):
                tag = tags[gi]
                cq, ceq = q, eq
                for j in range(k):
                    decl.append(f"    wire [{W - 1}:0] {tag}_s{j}_q;\n    wire {tag}_s{j}_eq;  // kit_istations core chain")
                    body.append(f"    ot_dp_st #(.W({W})) u_ist_{tag}_{j} (.clk(clk), .rst_n(rst_n), .d({cq}), .ea({ceq}), "
                                f".q({tag}_s{j}_q), .eq({tag}_s{j}_eq));  // kit_istations: FIRM core pin-face station")
                    cq, ceq = f"{tag}_s{j}_q", f"{tag}_s{j}_eq"
                want = {int(x) for x in e["core_bits"]}
                seen = set()
                for core in core_list(e):
                    hit = core_line(lines, core)
                    if len(hit) != 1:
                        raise SystemExit(f"kit_istations: {tn} {bus}: {len(hit)} instance lines of core {core}")
                    got = set()

                    def sub(m, cq=cq, want=want, got=got, core=core):
                        if m.group(1) is None:          # bare read: only a 1-bit bus ([0:0]) reads its bit 0 this way
                            if W != 1:
                                raise SystemExit(f"kit_istations: {tn} {bus}: bare whole-bus read of {q} by {core}")
                            bit = 0
                        else:
                            bit = int(m.group(1))
                        if bit in want:
                            got.add(bit)
                            return f"{cq}[{bit}]"
                        return m.group(0)
                    lines[hit[0]] = re.sub(rf"\b{re.escape(q)}(?:\[(\d+)\]|(?![\w$\[]))", sub, lines[hit[0]])
                    if not got:
                        raise SystemExit(f"kit_istations: {tn} {bus}: core {core} of shared chain {tag} reads none of "
                                         "its core_bits")
                    seen |= got
                if seen != want:
                    raise SystemExit(f"kit_istations: {tn} {bus}: core {e['core']} does not read bits "
                                     f"{sorted(want - seen)[:8]} of core_bits")
            txt = "\n".join(lines)
            for ln in txt.split("\n"):      # every reader must now be a core chain
                if (re.search(rf"\b{re.escape(q)}(?:\[\d+\]|(?![\w$\[]))", ln)
                        and not re.search(rf"\bu_ist_{re.escape(n)}__|\bu_bin_{re.escape(n)}(_pad\d+)?\s*\(", ln)
                        and not (packed and (ln.strip() == packed.get("alias")
                                             or re.search(rf"\b{re.escape(packed['instance'])}\s*\(", ln)))
                        and not re.match(r"^\s*(wire|reg|logic)\b", ln)):
                    raise SystemExit(f"kit_istations: {tn} {bus}: {q} still read outside the core chains: {ln.strip()[:120]}")
        else:
            m = re.search(rf"^(\s*ot_dp_ste?\s+#\(\.W\({W}\)\)\s+u_bout_{re.escape(n)}\s*\(.*?\.d\()(\{{[^}}]*\}}|[^)]*)"
                          rf"(\),\s*\.ea\()([^)]*)(\).*)$", txt, re.M)
            if not m:
                raise SystemExit(f"kit_istations: {tn}: no u_bout_{n} face register line to feed")
            d0, ea0 = m.group(2).strip(), m.group(4)
            els = [x.strip() for x in (d0[1:-1] if d0.startswith("{") else d0).split(",")]
            bits = []                          # MSB-first element per bit (expand part selects)
            for el in els:
                ps = re.fullmatch(r"([\w$]+)\s*\[(\d+):(\d+)\]", el)
                if ps:
                    bits += [f"{ps.group(1)}[{x}]" for x in range(int(ps.group(2)), int(ps.group(3)) - 1, -1)]
                else:
                    bits.append(el)
            if len(bits) != W:
                raise SystemExit(f"kit_istations: {tn} {bus}: u_bout d has {len(bits)} bits != {W} (whole-wire "
                                 "references are not expanded; fail closed)")
            miss = [W - 1 - i for i in range(W) if (W - 1 - i) not in owner]
            if miss:
                raise SystemExit(f"kit_istations: {tn} {bus}: u_bout d bits {miss[:8]} belong to no core chain")
            fin = []
            for gi, e in enumerate(bes):
                tag = tags[gi]
                cd = "{" + ", ".join(bits[i] if owner[W - 1 - i] == [gi] else "1'b0" for i in range(W)) + "}"
                cq, ceq = cd, ea0
                for j in range(k):
                    decl.append(f"    wire [{W - 1}:0] {tag}_s{j}_q;\n    wire {tag}_s{j}_eq;  // kit_istations core chain")
                    body.append(f"    ot_dp_st #(.W({W})) u_ist_{tag}_{j} (.clk(clk), .rst_n(rst_n), .d({cq}), .ea({ceq}), "
                                f".q({tag}_s{j}_q), .eq({tag}_s{j}_eq));  // kit_istations: FIRM core pin-face station")
                    cq, ceq = f"{tag}_s{j}_q", f"{tag}_s{j}_eq"
                fin.append((cq, ceq))
            dfin = "{" + ", ".join(f"{fin[owner[W - 1 - i][0]][0]}[{W - 1 - i}]" for i in range(W)) + "}"
            line = m.group(1) + dfin + m.group(3) + fin[0][1] + m.group(5)
            line = re.sub(r"^(\s*)ot_dp_ste\b", r"\1ot_dp_st", line)
            txt = txt[:m.start()] + line + txt[m.end():]
        txt = re.sub(r"(\n\s*endmodule\b)", "\n" + "\n".join(decl + body) + r"\1", txt, count=1)
        if b["dir"] == "in":
            check_core_delay(tn, bus, txt, [(tags[gi], core_list(e)) for gi, e in enumerate(bes)], k, q)
        for gi, e in enumerate(bes):
            lx, ly = e["leaf_um"]
            st = ""
            if e.get("start_core"):
                check_start_source(tn, bus, t, e, txt, W)
                sp = chain_starts(tn, t, e, b, W, plan_dir, None)
                st = " {" + " ".join(f"{bit} {x:.4f} {y:.4f}" for bit, (x, y) in sorted(sp.items())) + "}"
            if e.get("leg_order", "normal_first") == "along_first":
                st = (st or " {}") + " along"
            chan = None
            if e.get("leg_order") == "channel":                 # KIT-CHAN-1
                import istation_channel as _IC
                chan = _IC.entry_channel(e)
                if TCL_CHAN not in tcl:
                    tcl.insert(1, TCL_CHAN)
            for j, nm in enumerate(chains[gi]):
                # out chains run core -> face: is_bits stage j counts from the leaf for out, from the pin for in
                if chan:
                    tcl.append(f"is_chan_bits {nm} {n} {b['face']} {W} {lx} {ly} {j} {k} {b['dir']} "
                               f"ist:{bus}:{'+'.join(core_list(e))} {chan[0]:.4f} {chan[1]:.4f} 0{st}")
                    continue
                tcl.append(f"is_bits {nm} {n} {b['face']} {W} {lx} {ly} {j} {k} {b['dir']} "
                           f"ist:{bus}:{'+'.join(core_list(e))} 0{st}")
            rep.append(dict(conn=e["conn"], core=e["core"], planned=k, bound_pads=len(pads), inserted=k,
                            stations=chains[gi], core_bits=len(e["core_bits"]), plan_width=b["width"], bound_width=W))
    return txt


# KIT-CHAN-1 (DIE-QC-97 11-11): plan leg_order "channel" (istation_channel.py).  Bit b of the bound bus (W payload bits
# + epoch) routes pin -> (col_b, py) -> (col_b, ly) -> leaf for an E/W face (transpose for N/S), col_b = lo + (hi - lo) *
# (b + 0.5) / (W + 1); station edge e of edges sits at arclength L_b e / edges (per bit), fails closed above 403 um.
# Emitted only into kits with a channel chain, so every other kit's istations.tcl is unchanged.
TCL_CHAN_SITE = """proc is_chan_site {px py lx ly face edge edges dir lo hi b W} {
  set col [expr {$lo + ($hi - $lo) * ($b + 0.5) / double($W + 1)}]
  if {$face in {E W}} { set pts [list $px $py $col $py $col $ly $lx $ly] } else { set pts [list $px $py $px $col $lx $col $lx $ly] }
  if {$dir ne "in"} { set r {}; foreach {x y} $pts { set r [linsert $r 0 $x $y] }; set pts $r }
  set L 0.0
  foreach {ax ay} [lrange $pts 0 end-2] {cx cy} [lrange $pts 2 end] { set L [expr {$L + abs($ax - $cx) + abs($ay - $cy)}] }
  if {$L / double($edges) > 403.0} {
    error "internal station channel needs a plan depth change: bit $b hop [expr {$L / double($edges)}] >403um"
  }
  set t [expr {$L * $edge / double($edges)}]
  foreach {ax ay} [lrange $pts 0 end-2] {cx cy} [lrange $pts 2 end] {
    set d [expr {abs($ax - $cx) + abs($ay - $cy)}]
    if {$t <= $d} {
      if {$d == 0} { set f 0.0 } else { set f [expr {$t / $d}] }
      return [list [expr {$ax + $f * ($cx - $ax)}] [expr {$ay + $f * ($cy - $ay)}]]
    }
    set t [expr {$t - $d}]
  }
  return [lrange $pts end-1 end]
}
"""


def _tcl_chan():
    """is_chan_bits = is_bits verbatim (pin / start lookup, flop matching, ff_put_near, report) with the site from
    is_chan_site; built from TCL_HEAD so the two cannot drift"""
    a = TCL_HEAD.index("proc is_bits ")
    body = TCL_HEAD[a:TCL_HEAD.index("\n}\n", a) + 3]
    for old, new in (
            ("proc is_bits {inst bus face W lx ly k n dir tag {offset 0} {starts {}} {order normal}} {",
             "proc is_chan_bits {inst bus face W lx ly k n dir tag lo hi {offset 0} {starts {}}} {"),
            ("lassign [is_knee_site $px $py $lx $ly $face [expr {$k+1}] [expr {$n+1}] $dir $geometry $order] x y",
             "lassign [is_chan_site $px $py $lx $ly $face [expr {$k+1}] [expr {$n+1}] $dir $lo $hi $b $W] x y"),
            ('    lappend is_nb [concat [is_knee_site $px $py $lx $ly $face $k [expr {$n+1}] $dir $geometry $order] [is_knee_site $px $py $lx $ly $face [expr {$k+2}] [expr {$n+1}] $dir $geometry $order]]\n', ""),
            ('  if {[is_band_on]} { set is_sites [is_band_sites $is_sites $is_nb $tag $W $lx $ly $k] }\n', "")):
        assert body.count(old) == 1, old
        body = body.replace(old, new)
    return "# KIT-CHAN-1 leg_order channel (istation_channel.py)\n" + TCL_CHAN_SITE + body


TCL_CHAN = _tcl_chan()


TCL_CHAN_PACKED = r"""
# Apply per-bit channel seating to the native packed delay's existing stages.
proc is_chan_packed_bits {inst bus face W lx ly depth tag lo hi} {
  global ff_blk ff_dbu is_n is_miss is_fh
  set hit 0
  foreach i [$ff_blk getInsts] {
    set nm [string map {\\ {}} [$i getName]]
    if {![string match "*${inst}\[./\]*" $nm]} continue
    if {![string match "*DFF*" [[$i getMaster] getName]]} continue
    if {![regexp {[/.]r\[([0-9]+)\]\[([0-9]+)\]} $nm -> stage bit]} {
      if {![regexp {[/.]q\[([0-9]+)\]} $nm -> bit]} {
        lappend is_miss "$nm:unmapped-packed-channel-bit"; continue
      }
      set stage [expr {$depth - 1}]
    }
    if {$bit > $W || $stage >= $depth} {
      lappend is_miss "$nm:packed-channel-bit-out-of-range"; continue
    }
    set pin [$ff_blk findBTerm "${bus}\[$bit\]"]
    if {$pin eq "NULL"} { lappend is_miss "$nm:nopin"; continue }
    set box [$pin getBBox]
    set px [expr {([$box xMin] + [$box xMax])/2.0/$ff_dbu}]
    set py [expr {([$box yMin] + [$box yMax])/2.0/$ff_dbu}]
    lassign [is_chan_site $px $py $lx $ly $face [expr {$stage+1}] [expr {$depth+1}] in $lo $hi $bit $W] x y
    set got [ff_put_near $i [expr {round($x*$ff_dbu)}] [expr {round($y*$ff_dbu)}]]
    if {$got eq ""} { lappend is_miss $nm; continue }
    puts $is_fh "$nm\t$tag\t[expr {[lindex $got 0]/double($ff_dbu)}]\t[expr {[lindex $got 1]/double($ff_dbu)}]\t-"
    incr is_n; incr hit
  }
  if {!$hit} { lappend is_miss $inst }
}
"""


MACRO_TOL_UM = 0.5     # a station site / L-route leg may touch a hard-macro box, not enter it by more than this


def _core_pins(tn, t, inst, plan_dir):
    hc = next((c for c in t.get("hard_cores", []) if c["inst"] == inst), None)
    if hc is None:
        raise SystemExit(f"kit_istations: {tn}: start_core {inst} is not a hard core of the type")
    if hc.get("orient", "R0") != "R0":
        raise SystemExit(f"kit_istations: {tn}: start_core {inst} orient {hc['orient']} not handled (fail closed)")
    pf = Path(hc["pins_file"])
    pf = pf if pf.is_absolute() else Path(plan_dir or ".") / pf
    if not pf.exists():
        raise SystemExit(f"kit_istations: {tn}: start_core {inst} pins file {pf} missing")
    ox, oy = hc["origin_um"]
    return hc, {p["name"]: (ox + float(p["x"]), oy + float(p["y"])) for p in json.loads(pf.read_text())["pins"]}


def chain_starts(tn, t, e, b, W, plan_dir, pins):
    """{bit: (x, y)} L-route start of every bit of a core chain: the face pin (pins: {bit: (x, y)}, gen_phys.type_pins;
    core_bits + epoch W) or, with start_core, the plan's start_um (one site per bound bit 0..W, the epoch last): each
    must sit on the start core's outline edge (<= MACRO_TOL_UM; a landed bus launches at its landing macro's q edge).
    With plan_dir (kit --apply) the sites must also equal start_core's <start_port>[bit] pins (pins file)."""
    if not e.get("start_core"):
        bits = sorted({int(x) for x in e["core_bits"]} | {W})
        if pins is None:
            return None
        miss = [x for x in bits if x not in pins]
        if miss:
            raise SystemExit(f"kit_istations: {tn} {b['name']}: face pins missing for bits {miss[:8]}")
        return {x: pins[x] for x in bits}
    hc = next((c for c in t.get("hard_cores", []) if c["inst"] == e["start_core"]), None)
    if hc is None:
        raise SystemExit(f"kit_istations: {tn}: start_core {e['start_core']} is not a hard core of the type")
    su = e.get("start_um")
    if not isinstance(su, list) or not su:
        raise SystemExit(f"kit_istations: {tn} {b['name']}: start_core {e['start_core']} without start_um")
    if W is not None and len(su) != W + 1:
        raise SystemExit(f"kit_istations: {tn} {b['name']}: start_um has {len(su)} sites != bound width + epoch {W + 1}")
    if max(int(x) for x in e["core_bits"]) >= len(su) - 1:
        raise SystemExit(f"kit_istations: {tn} {b['name']}: core_bits beyond start_um")
    (x0, y0), (w, h) = hc["origin_um"], hc["outline_um"]
    out = {}
    for x, p in enumerate(su):
        p = (float(p[0]), float(p[1]))
        d = min(abs(p[0] - x0), abs(p[0] - x0 - w), abs(p[1] - y0), abs(p[1] - y0 - h))
        inside = x0 - MACRO_TOL_UM <= p[0] <= x0 + w + MACRO_TOL_UM and y0 - MACRO_TOL_UM <= p[1] <= y0 + h + MACRO_TOL_UM
        if d > MACRO_TOL_UM or not inside:
            raise SystemExit(f"kit_istations: {tn} {b['name']}: start site of bit {x} {p} is not on the edge of "
                             f"start_core {e['start_core']} ({d:.3f} um off)")
        out[x] = p
    if plan_dir is not None:
        _, cp = _core_pins(tn, t, e["start_core"], plan_dir)
        port = e.get("start_port", "q")
        for x, p in out.items():
            q = cp.get(f"{port}[{x}]")
            if q is None or abs(q[0] - p[0]) + abs(q[1] - p[1]) > 0.01:
                raise SystemExit(f"kit_istations: {tn} {b['name']}: start site of bit {x} {p} is not start_core "
                                 f"{e['start_core']} pin {port}[{x}] {q}")
    return out


def check_start_source(tn, bus, t, e, txt, W):
    """fail closed unless the bound RTL really launches bus from start_core: u_bin_<bus> .d(<w>[W-1:0]) .ea(<w>[W]) and
    the start core's (unique) instance drives .<start_port>(<w>)"""
    n = gen_rtl.sv_id(bus)
    hc = next((c for c in t.get("hard_cores", []) if c["inst"] == e["start_core"]), None)
    if hc is None:
        raise SystemExit(f"kit_istations: {tn}: start_core {e['start_core']} is not a hard core of the type")
    m = re.search(rf"\bu_bin_{re.escape(n)}\s*\(.*?\.d\(([\w$]+)\[{W - 1}:0\]\),\s*\.ea\(([\w$]+)\[{W}\]\)", txt)
    if not m or m.group(1) != m.group(2):
        raise SystemExit(f"kit_istations: {tn} {bus}: u_bin_{n} does not take one landed wire [{W}:0] (start_core "
                         f"{e['start_core']})")
    w = m.group(1)
    im = re.findall(rf"^\s*{re.escape(hc['module'])}\s+[\w$]+\s*\((.*?)\);\s*$", txt, re.M | re.S)
    if len(im) != 1 or not re.search(rf"\.{re.escape(e.get('start_port', 'q'))}\(\s*{re.escape(w)}\s*\)", im[0]):
        raise SystemExit(f"kit_istations: {tn} {bus}: start_core {e['start_core']} ({hc['module']}) does not drive "
                         f".{e.get('start_port', 'q')}({w})")


def _seg_in_box(a, c, box, tol):
    x0, x1, y0, y1 = min(a[0], c[0]), max(a[0], c[0]), min(a[1], c[1]), max(a[1], c[1])
    bx0, by0, bx1, by1 = box[0] + tol, box[1] + tol, box[2] - tol, box[3] - tol
    return bx0 < bx1 and by0 < by1 and x0 < bx1 and x1 > bx0 and y0 < by1 and y1 > by0


def chain_macro_hits(t, e, b, starts, nbits=None):
    """[(bit, hard core)] whose box (shrunk by MACRO_TOL_UM) a bit's planned L route start -> corner -> leaf_um enters
    (every station site lies on that route, so this covers the sites too).  leg_order channel (KIT-CHAN-1): the bit's
    Z route through its channel column; nbits = bound width + 1 (default max(starts) + 1)."""
    lx, ly = e["leaf_um"]
    if e.get("leg_order") == "channel":
        import istation_channel as _IC
        lo, hi = _IC.entry_channel(e)
        nb = nbits if nbits is not None else max(starts) + 1
        boxes = {c["inst"]: (c["origin_um"][0], c["origin_um"][1], c["origin_um"][0] + c["outline_um"][0],
                             c["origin_um"][1] + c["outline_um"][1]) for c in t.get("hard_cores", [])}
        out = []
        for bit, (px, py) in sorted(starts.items()):
            for nm, box in boxes.items():
                if any(_seg_in_box(a, c, box, MACRO_TOL_UM)
                       for a, c in _IC.legs(px, py, lx, ly, b["face"], lo, hi, bit, nb)):
                    out.append((bit, nm))
        return out
    along = e.get("leg_order", "normal_first") == "along_first"
    boxes = {c["inst"]: (c["origin_um"][0], c["origin_um"][1], c["origin_um"][0] + c["outline_um"][0],
                         c["origin_um"][1] + c["outline_um"][1]) for c in t.get("hard_cores", [])}
    out = []
    for bit, (px, py) in sorted(starts.items()):
        c = (lx, py) if (b["face"] in "EW") != along else (px, ly)
        for nm, box in boxes.items():
            if _seg_in_box((px, py), c, box, MACRO_TOL_UM) or _seg_in_box(c, (lx, ly), box, MACRO_TOL_UM):
                out.append((bit, nm))
    return out


def core_chain_geometry_errors(P, tn, plan_dir=None):
    """validate / --apply gate (COORD 11-11, SUL0-PINFACE-1): every core pin-face chain's planned per-bit L routes stay
    off every hard macro (incl. landing macros) by MACRO_TOL_UM; start_core starts sit on the core edge.  Returns error
    strings (one per chain, with its bit count)."""
    import gen_phys
    t = P.types[tn]
    es = [e for e in t.get("internal_stations", []) if e.get("core")]
    if not es:
        return []
    pins = {}
    for name, bit, _ln, x, y, _f in gen_phys.type_pins(P, tn):
        pins.setdefault(name, {})[int(bit)] = (float(x), float(y))
    buses = {b["name"]: b for b in t.get("buses", [])}
    errs = []
    for e in es:
        bus = e["conn"][4:]
        b = buses.get(bus)
        if b is None:
            errs.append(f"type {tn}: core chain on unknown bus {bus}")
            continue
        W = len(pins.get(bus, {})) - 1
        try:
            st = chain_starts(tn, t, e, b, None if e.get("start_core") else W, plan_dir, pins.get(bus, {}))
        except SystemExit as ex:
            errs.append(f"type {tn}: {ex}")
            continue
        keep = {int(x) for x in e["core_bits"]} | {max(st)}     # bits synthesis keeps (+ epoch; start_um lists all)
        if e.get("leg_order") == "channel":                     # KIT-CHAN-1: channel_um present and well formed
            import istation_channel as _IC
            try:
                _IC.entry_channel(e)
            except SystemExit as ex:
                errs.append(f"type {tn}: {ex}")
                continue
        hits = chain_macro_hits(t, e, b, {k: v for k, v in st.items() if k in keep}, nbits=max(st) + 1)
        if hits:
            errs.append(f"type {tn}: core chain {bus} {e['core']}: {len({h[0] for h in hits})} bit L routes enter hard "
                        f"macros {sorted({h[1] for h in hits})} by > {MACRO_TOL_UM} um (station sites would be moved off "
                        "the planned hop)")
    return errs


def core_list(e):
    """hard cores one core pin-face chain serves ('core': inst or [inst, ...])"""
    return [e["core"]] if isinstance(e["core"], str) else list(e["core"])


def core_line(lines, core):
    rx = re.compile(rf"^\s*\w+\s+{re.escape(core)}\s*\(")
    return [i for i, ln in enumerate(lines) if rx.match(ln)]


def check_core_delay(tn, bus, txt, chains, k, q):
    """fail closed unless every read of a core chain (outside the chain itself) is the LAST station (k-1) on the
    instance line of a core that chain lists, and no listed core reads the face register q directly: a consumer at
    any other stage would see the bus at a different latency"""
    n = gen_rtl.sv_id(bus)
    tags = {tag: set(cs) for tag, cs in chains}
    lines = txt.split("\n")
    for core in sorted({c for _, cs in chains for c in cs}):
        hit = core_line(lines, core)
        if len(hit) != 1:
            raise SystemExit(f"kit_istations: {tn} {bus}: {len(hit)} instance lines of core {core}")
        d = re.search(rf"\b{re.escape(q)}(?:\[\d+\]|(?![\w$\[]))", lines[hit[0]])
        if d:
            raise SystemExit(f"kit_istations: {tn} {bus}: core {core} reads {d.group(0)} off the face register "
                             f"(stage 0 of {k}): wrong delay")
    for ln in lines:
        if re.match(r"^\s*(wire|reg|logic)\b", ln) or re.search(rf"\bu_ist_{re.escape(n)}__", ln):
            continue
        refs = [(m.group(0), m.group(1), int(m.group(2))) for m in re.finditer(rf"\b({re.escape(n)}__\w+?)_s(\d+)_q\b", ln)
                if m.group(1) in tags]
        if not refs:
            continue
        mi = re.match(r"^\s*\w+\s+([\w$]+)\s*\(", ln)
        inst = mi.group(1) if mi else None
        for ref, tag, j in refs:
            if inst not in tags[tag] or j != k - 1:
                raise SystemExit(f"kit_istations: {tn} {bus}: {inst or ln.strip()[:40]} reads {ref} (stage {j + 1} of {k}"
                                 f"{'' if inst in tags[tag] else ', not a core of that chain'}): wrong delay")


def chain_floats(t, conn):
    """WIDE-FLOAT-1 11-12: True when every internal_stations entry of this bus chain says sites="float".  The chain keeps
    its stage count (the lane's cycles) but its stages get no FIRM site: GPL places them toward the bus's real data
    consumers.  For wide face-bus chains whose planned sites trace a narrow relay path (col_* frame buses: 1167-1264 b
    pinned along the outline toward a 1-bit u_bn*.rs capture while the data feeds soft u_lpl_* seams)."""
    es = [e for e in t.get("internal_stations", []) if e.get("conn") == conn]
    return bool(es) and all(e.get("sites") == "float" for e in es)


def _splice(base, W, repl):
    """{base[W-1:..], repl expr, ..., base[..:0]} with repl = [(lo, hi, expr)] (non-overlapping)"""
    parts, top = [], W - 1
    for lo, hi, ex in sorted(repl, key=lambda r: -r[0]):
        if hi < top:
            parts.append(f"{base}[{top}:{hi + 1}]")
        parts.append(ex)
        top = lo - 1
    if top >= 0:
        parts.append(f"{base}[{top}:0]")
    return "{" + ", ".join(parts) + "}"


def join_stations(n, W, d0, ea0, need, joins):
    """S81-RLYBR-1 11-19 (relay_branch.join_rows): out chain u_ist_<n>_0..need-1 where slice bits [lo, hi] of the face input
    d0 join at station k through k local flops u_isj_<n>_<g>_<s> (ot_dp_st, q <= d every clock like the stations): every bit
    still crosses `need` registers (0 added cycles) and the far source no longer wires to station 0; stations 0..k-1 carry
    zeros in those bits.  -> (decl, body, last q, last eq, station names)"""
    js = sorted((int(j["bits"][0]), int(j["bits"][1]), int(j["stage"])) for j in joins)
    for (lo, hi, k), nxt in zip(js, js[1:] + [None]):
        if not (0 <= lo <= hi < W) or not (0 < k < need) or (nxt and nxt[0] <= hi):
            raise SystemExit(f"kit_istations: {n}: bad join bits [{lo}, {hi}] stage {k} (width {W}, {need} stations, no overlap)")
    jd = f"{n}_jd"
    decl = [f"    wire [{W - 1}:0] {jd};  // kit_istations: S81-RLYBR-1 face input of the joined chain"]
    body = [f"    assign {jd} = {d0};"]
    tail = {}
    for g, (lo, hi, k) in enumerate(js):
        w, prevq = hi - lo + 1, f"{jd}[{hi}:{lo}]"
        for s_ in range(k):
            qn = f"{n}_j{g}_s{s_}_q"
            decl.append(f"    wire [{w - 1}:0] {qn};  // kit_istations: S81-RLYBR-1 join")
            body.append(f"    ot_dp_st #(.W({w})) u_isj_{n}_{g}_{s_} (.clk(clk), .rst_n(rst_n), .d({prevq}), .ea(rst_n), "
                        f".q({qn}), .eq());  // kit_istations: S81-RLYBR-1 bits {lo}..{hi} join station {k} ({s_ + 1}/{k})")
            prevq = qn
        tail.setdefault(k, []).append((lo, hi, prevq))
    names, cq, ceq = [], jd, ea0
    zero = [(lo, hi, f"{hi - lo + 1}'b0") for lo, hi, _k in js]
    for j in range(need):
        d = _splice(jd, W, zero) if j == 0 else (_splice(cq, W, tail[j]) if j in tail else cq)
        decl.append(f"    wire [{W - 1}:0] {n}_is{j}_q;\n    wire {n}_is{j}_eq;  // kit_istations")
        body.append(f"    ot_dp_st #(.W({W})) u_ist_{n}_{j} (.clk(clk), .rst_n(rst_n), .d({d}), .ea({ceq}), "
                    f".q({n}_is{j}_q), .eq({n}_is{j}_eq));  // kit_istations: FIRM plan station")
        cq, ceq = f"{n}_is{j}_q", f"{n}_is{j}_eq"
        names.append(f"u_ist_{n}_{j}")
    return decl, body, cq, ceq, names


OR_ATOM = re.compile(r"^(\w+)(?:\[(\d+)(?::(\d+))?\])?$")


def or_atoms(tn, bus, txt, d0):
    """QC-COLL-FAULT 11-21 (or_groups): the single-bit leaves of the OR cone that drives a 1-bit out face register.
    A term whose wire has an `assign` containing `|` is expanded when that assign is a pure OR (`a | b | ..`) or a
    reduce-OR (`|{a, b[3:0], ..}`) of a 1-bit wire; any other operator in such an assign fails closed.  A term without
    an assign, or with an assign that has no `|` (alias / leaf logic), is an atom.  Ranges are split to bits."""
    assigns = {m.group(1): m.group(2).strip() for m in re.finditer(r"(?m)^\s*assign\s+(\w+)\s*=\s*([^;]+);", txt)}
    width = {}
    for m in re.finditer(r"(?m)^\s*(?:wire|logic|reg)\s*(?:\[(\d+):(\d+)\])?\s*(\w+)\s*;", txt):
        width[m.group(3)] = abs(int(m.group(1) or 0) - int(m.group(2) or 0)) + 1
    seen, atoms = set(), []

    def bits(term):
        m = OR_ATOM.match(term)
        if not m:
            raise SystemExit(f"kit_istations: {tn} {bus}: or_groups: OR cone term {term!r} is not a wire or bit select")
        base, hi, lo = m.groups()
        if hi is None:
            return [base]
        if lo is None:
            return [f"{base}[{hi}]"]
        a, c = sorted((int(hi), int(lo)))
        return [f"{base}[{i}]" for i in range(a, c + 1)]

    def walk(term, depth):
        term = term.strip()
        m = OR_ATOM.match(term)
        base = m.group(1) if m else None
        expr = assigns.get(base) if base else None
        if expr is None or "|" not in expr:
            for a in bits(term):
                if a not in seen:
                    seen.add(a)
                    atoms.append(a)
            return
        if depth > 64 or width.get(base, 1) != 1 or (m.group(3) is not None) or (m.group(2) not in (None, "0")):
            raise SystemExit(f"kit_istations: {tn} {bus}: or_groups: {term} is not a 1-bit OR wire (fail closed)")
        red = re.fullmatch(r"\|\s*\{([^{}]*)\}", expr)
        kids = red.group(1).split(",") if red else expr.split("|")
        if not red and not re.fullmatch(r"[\w\[\]:\s|]+", expr):
            raise SystemExit(f"kit_istations: {tn} {bus}: or_groups: assign {base} = {expr[:80]} is not a pure OR (fail closed)")
        if any(not k.strip() for k in kids):
            raise SystemExit(f"kit_istations: {tn} {bus}: or_groups: assign {base} = {expr[:80]} is not a pure OR (fail closed)")
        for k in kids:
            walk(k, depth + 1)

    walk(d0, 0)
    return sorted(atoms)


def or_group_split(tn, bus, atoms, groups):
    """atoms -> {group name: [atoms]}: every atom in exactly one group; one group may be the remainder (match ["*"])."""
    rest = [g["name"] for g in groups if g["match"] == ["*"]]
    if len(rest) > 1 or len({g["name"] for g in groups}) != len(groups):
        raise SystemExit(f"kit_istations: {tn} {bus}: or_groups: unique names and at most one remainder group")
    out = {g["name"]: [] for g in groups}
    for a in atoms:
        hit = [g["name"] for g in groups if g["match"] != ["*"] and any(re.search(rx, a) for rx in g["match"])]
        if len(hit) > 1 or (not hit and not rest):
            raise SystemExit(f"kit_istations: {tn} {bus}: or_groups: atom {a} matches {len(hit)} groups {hit} (fail closed)")
        out[hit[0] if hit else rest[0]].append(a)
    empty = [k for k, v in out.items() if not v]
    if empty:
        raise SystemExit(f"kit_istations: {tn} {bus}: or_groups: group(s) {empty} match no atom of the OR cone")
    return out


def or_group_names(n, groups, depth):
    """group 0 = the plain chain u_ist_<bus>_<j> (the row's regs_um, what bind / kit_topology count); the other groups
    are parallel same-depth chains u_ist_<bus>__og<name>_<j>."""
    return [[f"u_ist_{n}_{j}" if gi == 0 else f"u_ist_{n}__og{gen_rtl.sv_id(g['name'])}_{j}" for j in range(depth)]
            for gi, g in enumerate(groups)]


def or_group_stations(tn, bus, n, txt, m, e, depth):
    """QC-COLL-FAULT 11-21 (FABLE-FIX-QC-COLL; Codex fault-pipe form made a generator form): an OUT bus of width 1 whose
    face register is fed by an OR cone of far-apart sources gets `depth` stations as PARALLEL chains, one per or_groups
    entry (its atoms ORed at stage 0 next to them), the chain tails ORed at the face register.  Every source still crosses
    `depth` registers (ot_dp_st: q <= d every clock), so it equals `depth` serial stations before u_bout (the plain row
    the latency table prices): 0 cycles against the plain form.  Epochs: every chain starts at the face register's
    epoch source; the face register takes group 0's last epoch.  -> (new txt, per-group atoms, per-group names)"""
    groups = e["or_groups"]
    names = or_group_names(n, groups, depth)
    lead, d0, ea0 = m.group(1), m.group(2), m.group(4)
    rst = re.search(r"\.rst_n\((\w+)\)", lead)
    if not rst:
        raise SystemExit(f"kit_istations: {tn} {bus}: or_groups: face register has no plain reset net")
    atoms = or_group_split(tn, bus, or_atoms(tn, bus, txt, d0), groups)
    decl, body, tails, eqs = [], [], [], []
    for gi, g in enumerate(groups):
        gid = "" if gi == 0 else f"_og{gen_rtl.sv_id(g['name'])}"
        dn = f"{n}_ogd{gi}"
        decl.append(f"    wire [0:0] {dn};  // kit_istations: or_groups {g['name']}: {len(atoms[g['name']])} atoms")
        body.append(f"    assign {dn} = |{{{', '.join(atoms[g['name']])}}};")
        cq, ceq = dn, ea0
        for j, inst in enumerate(names[gi]):
            q, eq = f"{n}{gid}_is{j}_q", f"{n}{gid}_is{j}_eq"
            decl.append(f"    wire [0:0] {q};\n    wire {eq};  // kit_istations")
            body.append(f"    ot_dp_st #(.W(1)) {inst} (.clk(clk), .rst_n({rst.group(1)}), .d({cq}), .ea({ceq}), "
                        f".q({q}), .eq({eq}));  // kit_istations: FIRM plan station (or_groups {g['name']})")
            cq, ceq = q, eq
        tails.append(cq)
        eqs.append(ceq)
    decl.append(f"    wire [0:0] {n}_ogy;  // kit_istations: or_groups join at the face register")
    body.append(f"    assign {n}_ogy = |{{{', '.join(tails)}}};")
    line = lead + f"{n}_ogy" + m.group(3) + eqs[0] + m.group(5)
    line = re.sub(r"^(\s*)ot_dp_ste\b", r"\1ot_dp_st", line)
    txt = txt[:m.start()] + line + txt[m.end():]
    txt = re.sub(r"(\n\s*endmodule\b)", "\n" + "\n".join(decl + body) + r"\1", txt, count=1)
    return txt, atoms, names


def or_group_check(tn, bus, e, b, W, pads, exact, floating):
    og = e["or_groups"]
    regs = e["regs_um"]
    if b["dir"] != "out" or W != 1 or pads or exact is not None or floating or e.get("join") or e.get("bit_route") \
            or e.get("merged_entries", 1) > 1:
        raise SystemExit(f"kit_istations: {tn} {bus}: or_groups is a plain 1-bit OUT chain form only (one row, no pads / "
                         "join / exact banks / bit_route / float)")
    if not og or any(len(g["regs_um"]) != len(regs) for g in og):
        raise SystemExit(f"kit_istations: {tn} {bus}: every or_groups entry needs {len(regs)} regs_um (the row's depth)")
    if [list(map(float, p)) for p in og[0]["regs_um"]] != [list(map(float, p)) for p in regs]:
        raise SystemExit(f"kit_istations: {tn} {bus}: or_groups[0].regs_um must equal the row's regs_um (the priced chain; "
                         "write the row source -> face)")


def bus_entries(t):
    """Station entries of a type's buses, one per bus.  The planner lists one entry per capture group, but a bus has one
    chain (bind face register -> leaf): its depth is the deepest entry, stage j at the bits-weighted centroid of the
    deepest entries (KW-FIX-27: depths 1,1,2 restarted the out chain at j=0).  bit_route / exact-site entries stay as
    written."""
    by = {}
    for e in t.get("internal_stations", []):
        if e.get("conn", "").startswith("bus:"):
            by.setdefault(e["conn"], []).append(e)
    out = []
    for conn, es in by.items():
        if len(es) == 1 or any(e.get("bit_route") or "bit_sites_um" in e or "face_bit_sites_um" in e for e in es):
            out.extend(es)
            continue
        n = max(len(e["regs_um"]) for e in es)
        deep = [e for e in es if len(e["regs_um"]) == n]
        w = sum(int(e.get("bits", 1)) for e in deep)
        regs = [[round(sum(e["regs_um"][j][k] * int(e.get("bits", 1)) for e in deep) / w, 3) for k in (0, 1)] for j in range(n)]
        out.append(dict(deep[0], regs_um=regs, bits=sum(int(e.get("bits", 1)) for e in es), merged_entries=len(es), per_core_rows=es))
    return out



def ordered_station_row(name, width, x, y, bus, face, outline):
    """Wide N/S station ranks: ten adjacent bits per site across the measured 180 um row.

    FABLE-FIX-S81-COL IR1: point packing a 1168-bit rank congested the north strip;
    this same-depth form reached zero GRT overflow. Explicit route/site forms take
    precedence at the caller. Keep the scalar epoch at the original station site.
    """
    if width <= 256 or face not in ("N", "S"):
        return [f"is_place {{*{name}[./]*}} {x} {y} ist:{bus}"]
    # P3-OVERFLOW 12-05 (opt-in OT_IST_FACE_INSET_UM, default 0 = unchanged): a plan row ON the outline edge is crushed into the top rows of
    # the face channel (S81 col_h9_r0_p3 frame_int_o0: y 1278.72 on a 1278.72 outline -> cells at 1269-1274, on top of the ft0 banks at
    # 1251-1264, GRT overflow 883-6250); move such a row this far inside the face.  Same registers, same depth, hops get shorter or +inset.
    inset = float(os.environ.get("OT_IST_FACE_INSET_UM") or 0)
    if inset > 0 and outline:
        if face == "N" and y > float(outline[1]) - inset:
            y = round(float(outline[1]) - inset, 3)
        elif face == "S" and y < inset:
            y = round(inset, 3)
    groups = (width + 9) // 10
    lo, hi = x - 90.0, x + 90.0
    if outline:
        lo, hi = max(2.0, lo), min(float(outline[0]) - 2.0, hi)
    if hi < lo:
        raise ValueError("wide station row has no legal horizontal outline span")
    lines = [f"# ordered station row: {name}, {width} bits, {groups} sites, zero cycle delta"]
    for group in range(groups):
        pattern = r"q\[[0-9]\]" if group == 0 else rf"q\[{group}[0-9]\]"
        at = lo + (hi - lo) * group / (groups - 1)
        lines.append(f"is_place {{*{name}[./]{pattern}*}} {at:.3f} {y} ist:{bus}:bit")
    lines.append(f"is_place {{*{name}[./]eq*}} {x} {y} ist:{bus}")
    return lines


def station_trees_off(tn, t, txt, env=None):
    """OT_STATION_TREES_OFF = "TYPE:BUS[,BUS ...]" -> (station_trees without these buses, record) or (all, None) when unset (the default: unchanged kits).
    KV-PV 12-26: a plan tree gives every reader core its own branch, but in kv3_pv_v3 (w7) the bind reads four in-buses only through one shared
    landing pad trunk, so no read belongs to one branch and the form stops.  Without its tree such a bus keeps the bound packed delay line
    (u_lpad_<bus>) at the row's own regs_um sites; the bound body is not edited, so the cycles stay as bound.  Nothing else of the row is left out.
    Refused: another type, a bus without a tree in the row, a bus that anything but landing pad trunks reads (its tree is usable), a tree bus without a packed delay."""
    raw = ((os.environ if env is None else env).get("OT_STATION_TREES_OFF") or "").strip()
    trees = t.get("station_trees") or []
    if not raw:
        return trees, None
    m = re.fullmatch(r"(\w+):(\w+(?:,\w+)*)", raw)
    if not m or m.group(1) != tn:
        raise SystemExit(f"kit_istations: OT_STATION_TREES_OFF={raw!r} is not {tn}:BUS[,BUS ...]")
    buses = m.group(2).split(",")
    have = [e["bus"] for e in trees]
    if len(set(buses)) != len(buses) or set(buses) - set(have):
        raise SystemExit(f"kit_istations: {tn}: OT_STATION_TREES_OFF names {sorted(set(buses) - set(have)) or 'a bus twice'}; the row's trees are {have}")
    for b in buses:
        n = re.escape(gen_rtl.sv_id(b))
        reads = [ln.strip() for ln in txt.split("\n") if re.search(rf"\b{n}_q\b", ln) and not re.match(r"\s*(?:wire|logic|reg)\b", ln)]
        drv = [ln for ln in reads if re.match(rf"ot_dp_dly #\(.*?\) u_lpad_{n} \(", ln)]
        other = [ln for ln in reads if ln not in drv and not re.match(rf"ot_dp_dly(?:_keep)? #\(\.W\(1\), \.D\(\d+\)\) u_pd\d+_\w+_t_\d+ \(\.clk\(\w+\), \.d\({n}_q\[\d+\]\), .*// landing pad trunk", ln)]
        if len(drv) != 1 or other or len(reads) < 2:
            raise SystemExit(f"kit_istations: {tn} {b}: OT_STATION_TREES_OFF refused: {len(drv)} packed delay(s), {len(reads) - len(drv) - len(other)} landing pad trunk read(s), "
                             f"{len(other)} other read(s){': ' + other[0][:120] if other else ''}")
    return ([e for e in trees if e["bus"] not in buses],
            dict(buses=buses, reason="the bind reads these buses only through a shared landing pad trunk, so no branch of the row's tree owns a read"))


def main(argv):
    apply = "--apply" in argv
    # KIT-ISTATIONS 11-11: per-bit-group station sites of a multi-core bus (kit_bus_bitgroups); auto = only when the merged
    # chain leaves a core group farther than the planning reach; --bit-groups forces, --no-bit-groups disables
    bit_groups = "off" if "--no-bit-groups" in argv else ("force" if "--bit-groups" in argv else "auto")
    station_forms = "--no-station-forms" not in argv       # HBM-KITIST-1: opt-in plan keys pad_landing / station_trees
    argv = [a for a in argv if a not in ("--apply", "--bit-groups", "--no-bit-groups", "--no-station-forms")]
    native_manifest_path = None
    if "--native-source-banks" in argv:
        i = argv.index("--native-source-banks")
        if i+1 >= len(argv):
            raise SystemExit("--native-source-banks requires a manifest file")
        native_manifest_path = Path(argv[i+1])
        del argv[i:i+2]
    htree = (4, 0, 0)
    if "--h-tree" in argv:
        i = argv.index("--h-tree")
        htree = tuple(int(x) for x in argv[i + 1].split(","))
        del argv[i:i + 2]
    if len(argv) != 3:
        raise SystemExit(__doc__)
    plan, tn, kd = argv[0], argv[1], Path(argv[2]).resolve()
    raw = json.load(open(plan))
    set_plan_sha(plan)
    t = raw["partition_types"][tn]
    man = json.loads((kd / "kit_rtl.json").read_text())
    bfile = next(Path(f) for f in man["files"] if Path(f).stem == man["bound_module"])
    if bfile.resolve().parent != kd:      # kd is resolved; a moved kit dir leaves a symlink in the recorded path (DIE-HBM-94 11-08, q_spt0)
        raise SystemExit(f"kit_istations: bound module {bfile} is not a kit-local copy (run kit_rsync.py first)")
    txt = bfile.read_text()
    global DLY_TRIM
    import dly_trim_kit as DTK
    DLY_TRIM = tuple(DTK.lines_of(raw, tn, txt, [Path(f).read_text(errors="replace") for f in man["files"] if Path(f).suffix in (".sv", ".v", ".svh", ".vh")
                                                 and Path(f).is_file() and Path(f).resolve() != bfile.resolve()]))
    txt0 = txt                       # TOOL-LECGUIDE: the pre-station body (the guidance records state what was added)
    source_sha = None
    if t.get("clock", {}).get("soft_reg_banks"):
        import hashlib
        source_sha = hashlib.sha256(txt.encode()).hexdigest()
    native_manifest = None
    wrapper_sources = {}
    wrapper_paths = {}
    if native_manifest_path is not None:
        import native_source_banks as NSB
        import soft_cs_placement
        if bfile.stat().st_nlink != 1:
            raise ValueError('native source bound body must have a private inode')
        native_manifest = json.loads(native_manifest_path.read_text())
        wrapper_sources, wrapper_paths = NSB.kit_wrappers(kd, man, native_manifest)
        # Validate against the ORIGINAL kit body, before any station rewrite.
        soft_cs_placement.prepare(t, txt, source_sha, native_manifest, wrapper_sources)
    tcl = [TCL_HEAD]
    rep = []
    rl_cfg, rl_calls, rl_rows = rank_line_cfg(raw.get("budgets"), tn), [], []      # RANK-SEAT auto lines (after every is_place)
    bad = [e.get("conn") for e in t.get("internal_stations", [])
           if e.get("leg_order") == "channel" and not e.get("core")
           and (not e.get("conn", "").startswith("bus:") or e.get("bit_route") != "per_bit")]
    if bad:
        raise SystemExit(f"kit_istations: {tn}: leg_order channel requires a per-bit bus chain: {bad[:4]}")
    if any(e.get("core") for e in t.get("internal_stations", [])) and any(
            p.get("type") == tn for p in raw.get("partitions", [])):   # SUL0-PINFACE-1 geometry gate (fail closed)
        import schema as _S
        gerr = core_chain_geometry_errors(_S.Plan(json.loads(json.dumps(raw)), path=plan), tn, Path(plan).resolve().parent)
        if gerr:
            raise SystemExit("kit_istations: " + "; ".join(gerr[:6]) + (f" (+{len(gerr) - 6} more)" if len(gerr) > 6 else ""))
    txt = core_pin_stations(tn, t, txt, man, tcl, rep, Path(plan).resolve().parent)      # SUL0-PINFACE-1 per-core chains
    claimed = set()
    row_claims = []
    if station_forms:       # HBM-KITIST-1 11-12: per-bit pad landing / station trees (default off: no plan key = no-op)
        import kit_istation_forms as KF
        trees, off = station_trees_off(tn, t, txt)
        if off:
            man["station_trees_off"] = off
            tcl.append(f"# OT_STATION_TREES_OFF {' '.join(off['buses'])}: {off['reason']}")
            print(f"STATION-TREES-OFF {tn}: {len(off['buses'])} of {len(t['station_trees'])} trees left out ({', '.join(off['buses'])}); {off['reason']}", file=sys.stderr)
        txt, claimed = KF.apply_forms(tn, dict(t, station_trees=trees) if off else t, txt, man, tcl, rep, bound_bus_width)
    for e in bus_entries(dict(t, internal_stations=[x for x in t.get('internal_stations', [])
                                                    if not x.get('core') and x.get('conn') not in claimed])):           # core<->core: core_stations() below
        conn = e["conn"]
        bus = conn[4:]
        n = gen_rtl.sv_id(bus)
        regs = e["regs_um"]
        b = next((x for x in t["buses"] if x["name"] == bus), None)
        if b is None:
            raise SystemExit(f"kit_istations: {tn}: internal station on unknown bus {bus}")
        W = bound_bus_width(tn, b, txt, man)
        e = IR.apply_ordered_rows(e, W)      # S81-COL-ROWS: ordered rows (opt-in OT_IST_ROWS=1), else e unchanged
        exact = exact_banks(e, W)
        if exact is not None:                # FLOW-NOADV-R2 11-20: sites of one row against every row seen before it in this type
            row_claims.append((conn, exact[0], exact[1]))
            clash = cross_row_site_overlaps(row_claims)
            if clash:
                raise SystemExit(f"kit_istations: {tn}: station rows {clash[0][0]} and {clash[0][1]} claim overlapping sites "
                                 f"{clash[0][2]} / {clash[0][3]} ({len(clash)} overlaps); one site per flop across rows")
        floating = chain_floats(t, conn)
        if floating and (exact is not None or e.get("bit_route") or "bit_sites_um" in e or "face_bit_sites_um" in e):
            raise SystemExit(f"kit_istations: {tn} {bus}: sites=float is a whole-chain form only "
                             "(no exact bank / bit_route / bit sites)")
        packed=packed_input_delay(tn,b,txt,W,len(regs))
        if packed:
            channel = e.get("leg_order") == "channel"
            if channel:
                if "leaf_um" not in e or "face" not in b:
                    raise SystemExit(f"kit_istations: {tn} {bus}: packed channel needs leaf_um and a bus face")
                import istation_channel
                lo, hi = istation_channel.entry_channel(e)
                if TCL_CHAN not in tcl:
                    tcl.insert(1, TCL_CHAN)
                if TCL_CHAN_PACKED not in tcl:
                    tcl.append(TCL_CHAN_PACKED)
                lx, ly = e["leaf_um"]
                tcl.append(f"is_chan_packed_bits {packed['instance']} {n} {b['face']} {W} {lx} {ly} "
                           f"{packed['depth']} ist:{bus} {lo:.4f} {hi:.4f}")
            exact_meta = None
            if exact is not None and e.get('bit_sites_trim') and packed['depth'] > len(regs) and not deep_banks(e, packed['depth']):
                print(f"kit_istations: {tn} {bus}: bound delay D{packed['depth']} > {len(regs)} planned stages: strip sites unused, point sites")
            elif exact is not None:
                call, exact_meta = packed_exact_geometry(tn, bus, txt, e, packed, W, exact)
                if PACKED_EXACT_BANK_TCL not in tcl:
                    tcl.append(PACKED_EXACT_BANK_TCL)
                tcl.append(call)
            sites=packed_sites(regs,packed['depth'])
            if floating and not channel and exact_meta is None:
                # REVIEW-SVC-LO 12-26: a FLOAT packed pad chain gets its rank lines only with the row key inserted: true
                for call,row_ in packed_rank_lines(t,e,b,W,regs,sites,packed,rl_cfg,floating=True):
                    rl_calls.append(call)
                    rl_rows.append(row_)
            for sj,(j,k) in enumerate(sites):
                if floating or channel or exact_meta is not None:
                    break
                x,y=regs[k]
                # RANK-SEAT auto (budgets.rank_line_types): the packed pad rank of a wide bus on a line instead of a block
                if sj == 0:
                    for call,row_ in packed_rank_lines(t,e,b,W,regs,sites,packed,rl_cfg):
                        rl_calls.append(call)
                        rl_rows.append(row_)
                pattern='*'+packed['instance']+f'[./]r\\[{j}\\]\\[*'
                anyg='*'+packed['instance']+'[./]*'
                if j == packed['depth'] - 1:
                    # A fixed delay exports its last register as q[b]. A counted delay exports a mux output.
                    alias='*'+packed['instance']+'[./]q\\[*' if packed["master"] == "ot_dp_dly" else pattern
                    tcl.append(f'is_place_alt {{{pattern}}} {{{alias}}} {{{anyg}}} {x} {y} ist:{bus}')
                else:
                    tcl.append(f'is_place_alt {{{pattern}}} {{{pattern}}} {{{anyg}}} {x} {y} ist:{bus}')
            row=dict(conn=conn,planned=len(regs),bound_pads=packed['depth'],inserted=0,
                     stations=packed['stage_registers'],packed_delay=packed,
                     plan_width=b['width'],bound_width=W)
            if exact_meta is not None:
                row.update(exact_meta)
            if channel:
                row.update(channel_um=[lo, hi], channel_stages=packed["depth"])
            if floating:
                row.update(sites="float")
                print(f"kit_istations: {tn} {bus}: sites=float, {packed['depth']} packed stages left to placement")
            if packed['depth']<len(regs) and not channel:
                pts=[p for p in [e.get('from_um')]+[regs[k] for _,k in sites]+[e.get('to_um')] if p]
                row.update(respread_sites=[k for _,k in sites],
                           respread_max_hop_um=round(max(abs(a[0]-c[0])+abs(a[1]-c[1]) for a,c in zip(pts,pts[1:])),3))
                print(f"kit_istations: {tn} {bus}: packed D{packed['depth']} < {len(regs)} planned stations, "
                      f"registers on planned sites {row['respread_sites']}, max hop {row['respread_max_hop_um']} um")
            rep.append(row)
            continue
        if exact is not None and EXACT_BANK_TCL not in tcl:
            tcl.append(EXACT_BANK_TCL)
        prev = sorted(int(m) for m in re.findall(rf"\bu_ist_{re.escape(n)}_(\d+)\b", txt))
        if prev and prev != list(range(len(prev))):
            raise SystemExit(f"kit_istations: {tn} {bus}: stations already inserted (re-application requires "
                             "a complete u_ist_ chain; run on a fresh kit-rtl copy)")
        pads = sorted(int(m) for m in re.findall(rf"\bu_b(?:in|out)_{re.escape(n)}_pad(\d+)\b", txt))
        have = len(pads) + len(prev)
        need = len(regs) - have
        if need < 0:
            raise SystemExit(f"kit_istations: {tn} {bus}: bound module has {have} pad stages > {len(regs)} planned")
        names = [f"u_b{'in' if b['dir'] == 'in' else 'out'}_{n}_pad{j}" for j in pads] + [f"u_ist_{n}_{j}" for j in prev]
        bgrp = None
        if (bit_groups != "off" and e.get("merged_entries", 1) > 1 and exact is None
                and not e.get("bit_route") and (bit_groups == "force" or t.get("bus_bit_groups")
                or BG.merged_violates(e["per_core_rows"], regs, b["dir"] == "in"))):
            hard = [h["inst"] for h in t.get("hard_cores", [])]
            cores = sorted({BG.core_of_entry(r, hard) for r in e["per_core_rows"]} - {None})
            owners = (BG.in_bit_owners(txt, n, cores) if b["dir"] == "in" else BG.out_bit_owners(txt, n, W, cores))
            bgrp = BG.plan_groups(e["per_core_rows"], b["dir"] == "in", len(regs), W, owners, hard)
        if b["dir"] == "in":
            # the last bound stage on the bus: the pad chain end, else the face register
            q, eq = (f"{n}_is{prev[-1]}_q", f"{n}_is{prev[-1]}_eq") if prev else \
                (f"{n}_p{pads[-1]}_q", f"{n}_p{pads[-1]}_eq") if pads else (f"{n}_q", f"{n}_eq")
            j0 = len(prev)
            if need:
                decl, body = [], []
                cq, ceq = q, eq
                for j in range(j0, j0 + need):
                    decl.append(f"    wire [{W - 1}:0] {n}_is{j}_q;\n    wire {n}_is{j}_eq;  // kit_istations")
                    body.append(f"    ot_dp_st #(.W({W})) u_ist_{n}_{j} (.clk(clk), .rst_n(rst_n), .d({cq}), .ea({ceq}), "
                                f".q({n}_is{j}_q), .eq({n}_is{j}_eq));  // kit_istations: FIRM plan station")
                    cq, ceq = f"{n}_is{j}_q", f"{n}_is{j}_eq"
                    names.append(f"u_ist_{n}_{j}")
                # re-point readers (every use of q / eq outside its driver line and declaration)
                out = []
                for ln in txt.splitlines(keepends=True):
                    if re.search(rf"\b(u_bin_{re.escape(n)}(_pad\d+)?|u_ist_{re.escape(n)}_\d+)\s*\(", ln) or \
                            re.match(r"^\s*(wire|reg|logic)\b", ln):
                        out.append(ln)
                        continue
                    ln = re.sub(rf"\b{re.escape(q)}\b", cq, ln)
                    ln = re.sub(rf"\b{re.escape(eq)}\b", ceq, ln)
                    out.append(ln)
                txt = "".join(out)
                txt = re.sub(r"(\n\s*endmodule\b)", "\n" + "\n".join(decl + body) + r"\1", txt, count=1)
        else:
            m = re.search(rf"^(\s*ot_dp_ste?\s+#\(\.W\({W}\)\)\s+u_bout_{re.escape(n)}\s*\(.*?\.d\()([^)]*)(\),\s*\.ea\()([^)]*)(\).*)$",
                          txt, re.M)
            if need and not m:
                raise SystemExit(f"kit_istations: {tn}: no u_bout_{n} face register line to feed")
            if e.get("join") and (pads or (prev and not re.search(rf"\bu_isj_{re.escape(n)}_\d", txt))):
                raise SystemExit(f"kit_istations: {tn} {bus}: join rows need a fresh out chain (no pads, no chain inserted "
                                 "without its joins)")
            og_names = None
            if e.get("or_groups"):
                # QC-COLL-FAULT 11-21: parallel same-depth OR-group chains (opt-in row key; absent = unchanged)
                or_group_check(tn, bus, e, b, W, pads, exact, floating)
                og_names = or_group_names(n, e["or_groups"], len(regs))
                have_og = [nm for row in og_names[1:] for nm in row if re.search(rf"\b{re.escape(nm)}\s*\(", txt)]
                want_og = [nm for row in og_names[1:] for nm in row]
                if need not in (0, len(regs)) or (need == 0) != (have_og == want_og) or (need and have_og):
                    raise SystemExit(f"kit_istations: {tn} {bus}: or_groups needs a fresh out chain or a complete "
                                     f"earlier application ({len(prev)} plain, {len(have_og)}/{len(want_og)} group stations)")
                og_atoms = None
                if need:
                    txt, og_atoms, _ = or_group_stations(tn, bus, n, txt, m, e, len(regs))
                    names += og_names[0]
                    need_done, need = need, 0
            if og_names is not None:
                pass
            elif need and e.get("join"):
                # S81-RLYBR-1 11-19: far slices join the chain at their nearest station (0 added cycles)
                decl, body, cq, ceq, jn = join_stations(n, W, m.group(2), m.group(4), need, e["join"])
                names += jn
            elif need:
                d0, ea0 = m.group(2), m.group(4)
                decl, body = [], []
                cq, ceq = d0, ea0
                for j in range(len(prev), len(prev) + need):
                    decl.append(f"    wire [{W - 1}:0] {n}_is{j}_q;\n    wire {n}_is{j}_eq;  // kit_istations")
                    body.append(f"    ot_dp_st #(.W({W})) u_ist_{n}_{j} (.clk(clk), .rst_n(rst_n), .d({cq}), .ea({ceq}), "
                                f".q({n}_is{j}_q), .eq({n}_is{j}_eq));  // kit_istations: FIRM plan station")
                    cq, ceq = f"{n}_is{j}_q", f"{n}_is{j}_eq"
                    names.append(f"u_ist_{n}_{j}")
            if need:
                line = m.group(1) + cq + m.group(3) + ceq + m.group(5)
                line = re.sub(r"^(\s*)ot_dp_ste\b", r"\1ot_dp_st", line)   # ea is now a station epoch, not a reset net
                txt = txt[:m.start()] + line + txt[m.end():]
                txt = re.sub(r"(\n\s*endmodule\b)", "\n" + "\n".join(decl + body) + r"\1", txt, count=1)
            # out bus: the stations run from the leaf toward the face, regs_um is ordered from_um -> to_um.
            # KW-FIX-27: a planner entry launched at the face lists the face side first; site stage 0 at the leaf side.
            if not pads and str(e.get("launch", "")).startswith("face bus"):
                regs = regs[::-1]
        if exact is not None:
            banks, (fw, fh), face = exact
            for nm, bank in zip(names, banks):
                sites = " ".join("{%0.9g %0.9g}" % tuple(xy) for xy in bank)
                tcl.append(f"is_exact_bank {{{nm}}} {W} {{{sites}}} {fw:.9g} {fh:.9g} ist:{bus} @EPOCH:{nm}@")
            if face is not None:
                face_inst = f"u_b{'in' if b['dir'] == 'in' else 'out'}_{n}"
                sites = " ".join("{%0.9g %0.9g}" % tuple(xy) for xy in face)
                tcl.append(f"is_exact_bank {{{face_inst}}} {W} {{{sites}}} {fw:.9g} {fh:.9g} face:{bus} @EPOCH:{face_inst}@")
        elif e.get("bit_route") == "chain":
            # D-QC-FE-REACH 10-26: per-bit sites on each bit's own in-pin -> landing-register route (is_chain)
            if b["dir"] != "in" or "face" not in b:
                raise SystemExit(f"kit_istations: {tn} {bus}: bit_route chain needs an in bus with a face")
            tcl.append(f"is_chain {n} {W} {{{' '.join(names)}}} {b['face']} {{{e.get('core_glob', 'u_core')}.}} ist:{bus}")
        elif e.get("bit_route") == "per_bit":
            if "leaf_um" not in e or "face" not in b:
                raise SystemExit(f"kit_istations: {tn} {bus}: bit_route per_bit needs leaf_um and a bus face")
            lx, ly = e["leaf_um"]
            leaf = next((c for c in t.get("contents", []) if c["inst"] == b.get("leaf", "").split(".")[0]), {})
            box = leaf.get("outline_um", [0, 0])
            offset = max(0.0, min(15.0, box[0 if b["face"] in "EW" else 1] / 2.0 - 2.0))
            if e.get("leg_order") == "channel":
                import istation_channel
                lo, hi = istation_channel.entry_channel(e)
                if TCL_CHAN not in tcl:
                    tcl.insert(1, TCL_CHAN)
                for k, nm in enumerate(names):
                    tcl.append(f"is_chan_bits {nm} {n} {b['face']} {W} {lx} {ly} {k} {len(names)} {b['dir']} "
                               f"ist:{bus} {lo:.4f} {hi:.4f} {offset:g}")
            else:
                for k, nm in enumerate(names):
                    tcl.append(f"is_bits {nm} {n} {b['face']} {W} {lx} {ly} {k} {len(names)} {b['dir']} ist:{bus} {offset:g}")
        elif bgrp is not None:
            if BG.BITS_TCL not in tcl:
                tcl.append(BG.BITS_TCL)
            tcl.extend(BG.tcl_lines(names, bgrp, regs, bus))
            print(f"kit_istations: {tn} {bus}: per-bit-group sites for {len(bgrp['groups'])} cores (max planned hop "
                  f"{max(g['hop_um'] for g in bgrp['groups'].values())} um, {bgrp['unresolved_bits']} bits keep the merged site)")
        elif floating:
            print(f"kit_istations: {tn} {bus}: sites=float, {len(names)} stages left to placement")
            # REVIEW-SVC-LO 12-26: float stations of a wide bus still get rank lines when the row says inserted: true
            # (no is_place: GPL would pile every bit round one point at the bus crossing; svc_lo t5/t7 PACKED-SEVERE)
            for call, row_ in inserted_rank_lines(t, e, b, W, regs, names, rl_cfg, regs is not e["regs_um"]):
                rl_calls.append(call)
                rl_rows.append(row_)
        else:
            for (x, y), nm in zip(regs, names):
                tcl.extend(ordered_station_row(nm, W, x, y, bus, b.get("face"), t.get("outline_um")))
            for call, row_ in inserted_rank_lines(t, e, b, W, regs, names, rl_cfg, regs is not e["regs_um"]):
                rl_calls.append(call)
                rl_rows.append(row_)
        og_rows = []
        if e.get("or_groups") and b["dir"] != "out":
            raise SystemExit(f"kit_istations: {tn} {bus}: or_groups is an OUT bus form")
        if b["dir"] == "out" and e.get("or_groups"):
            inserted = len(regs) if og_atoms is not None else 0
            need, have = inserted, len(regs) - inserted
            for g, row in list(zip(e["or_groups"], og_names))[1:]:
                for (x, y), nm in zip(g["regs_um"], row):
                    tcl.append(f"is_place {{*{nm}[./]*}} {x} {y} ist:{bus}")
                og_rows.append(dict(or_group=f"{conn}:{g['name']}", or_conn=conn, planned=len(regs), inserted=inserted,
                                    stations=row, **({"atoms": og_atoms[g["name"]]} if og_atoms is not None else {})))
        rep.append(dict(conn=conn, planned=len(regs), bound_pads=have, inserted=need, stations=names,
                        plan_width=b["width"], bound_width=W,
                        **({"or_groups": [g["name"] for g in e["or_groups"]]} if og_rows else {}),
                        **({"or_group_atoms": og_atoms[e["or_groups"][0]["name"]]} if og_rows and og_atoms is not None else {}),
                        **({"bit_groups": bgrp["groups"]} if bgrp is not None and exact is None else {}),
                        **({"exact_bank_sites": True} if exact is not None else {})))
        rep.extend(og_rows)
    txt = core_stations(t, txt, apply, htree, tcl, rep, source_sha, native_manifest, wrapper_sources)
    # plan cells with a FIRM site (no hard view): their flops at the site
    for c in soft_plan_cells(tn, t):
        ox, oy = c["origin_um"]
        w, h = c.get("outline_um", [0.0, 0.0])
        inst = gen_rtl.sv_id(c["inst"])
        inst = inst if inst.startswith("u_") else "u_" + inst
        tcl.append(f"is_place {{*{inst}[./]*}} {ox + w / 2:g} {oy + h / 2:g} cell:{c['inst']}")
        rep.append(dict(cell=c["inst"], site=[ox, oy]))
    # RANK-SEAT auto lines: after every station is_place (they re-seat those flops), before the plan's own keys (which win)
    if rl_calls:
        tcl.extend([RANK_TCL] + rl_calls)
        man["kit_rank_lines"] = rl_rows
        print(f"kit_istations: {tn}: RANK-SEAT {len(rl_calls)} station ranks on lines (budgets.rank_line_types)")
    # existing RTL stage flops at plan relay sites (0 cycles; DIE-KV-59 10-31)
    rs = relay_sites_lines(tn, t)
    if rs:
        tcl.extend(rs)
        rs_all, rs_files = merged_relay_sites(tn, t)
        man["kit_relay_sites"] = len(rs_all)
        if rs_files:
            man["kit_relay_sites_files"] = rs_files
        if t.get("relay_rank_sites"):
            man["kit_relay_rank_sites"] = len(t["relay_rank_sites"])
        if t.get("relay_split"):
            man["kit_relay_split"] = sum(len(r["clones"]) for r in t["relay_split"])       # not a station entry: receipts list stations only
    tcl += macro_cross_lines(tn, t)
    tcl.append("close $is_fh\nputs \"OT_ISTATIONS placed $is_n flops FIRM (missing: [llength $is_miss] $is_miss)\"\nis_coverage_gate")
    from kit_epoch_observability import inspect as epoch_inspect
    epochs = {}
    for index, line in enumerate(tcl):
        for match in re.finditer(r'@EPOCH:(\w+)@', line):
            inst = match[1]
            epochs[inst] = epoch_inspect(txt, inst)
            line = line.replace(match[0], str(int(epochs[inst]['unobserved'])))
        tcl[index] = line
    if epochs:
        import hashlib
        man['kit_epoch_observability'] = dict(source_sha256=hashlib.sha256(txt.encode()).hexdigest(), stations=epochs)
    if native_manifest is not None:
        txt, preserved_wrappers = NSB.preserve(txt, native_manifest, wrapper_sources)
        # Every source check and all station transforms finished before writes.
        for module, body in preserved_wrappers.items():
            wrapper_paths[module].write_text(body)
        man['kit_native_source_banks'] = dict(source_sha256=source_sha,
            banks=len(native_manifest['banks']),
            scalars=sum(b['live_referenced_scalar_count'] for b in native_manifest['banks']),
            physical_realization_proven=False)
    bfile.write_text(txt)
    # TOOL-LECGUIDE (OWNER 11-29): LEC guidance as a side effect -- every station chain this run added is a
    # pipeline_stage_added record (scope = the bound module; lec.py prefixes its instance path under the kit top)
    import lec_guidance
    grecs, gloose = lec_guidance.station_chain_records(txt0, txt, "kit_istations", "tools/die_plan/kit_istations.py",
                                                       scope=man["bound_module"])
    lec_guidance.replace_step(lec_guidance.guidance_file(kd), "kit_istations", grecs)
    rep_g = dict(records=len(grecs), chains=len(grecs) // 2, unrecorded_heads=gloose[:40], n_unrecorded=len(gloose))
    (kd / "istations.tcl").write_text(_genbug_gate("\n".join(tcl) + "\n"))
    man["kit_istations"] = rep
    man["kit_istations_lec_guidance"] = rep_g
    (kd / "kit_rtl.json").write_text(json.dumps(man, indent=1))
    print(json.dumps(dict(type=tn, entries=rep)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
