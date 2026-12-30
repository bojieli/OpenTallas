"""Opt-in real clock-region landings for the as-built binder.

The regional clock report's table identifies PHYSICAL port hops, not lane
endpoints. This adapter puts the landing inside the receiving partition, exports
the sender clock beside its bus, and exposes ready/fault (never dropped). It
requires declared clock/status pins and uniform type masks; it does not invent
placement, waive clocks, or silently split hardened types.
"""
import hashlib
import json
import math
import re
from collections import defaultdict
from pathlib import Path


_RING_PLAN = {}
LAND_SLOTS_SCHEMA = "land_slots/3"   # /2 ring_start; /3 explicitly typed origin_start



def ring_write_fall(plan, tn=None):
    """S81-RINGHOLD-4 variant (a): True when the plan opts into the falling-edge write of the landing rings
    (clock.ring_hold.write_edge == "fall"); landing_contract.ring_input_sdc then gives their inputs the T/2 budget.
    HEAD-RINGHOLD-1: the optional ring_hold.write_fall_types list scopes it to those receiver types (a split copy
    "<base>__<suffix>" matches its base); absent = every type.  With tn None: the die-level flag only."""
    rh = (plan.get("clock") or {}).get("ring_hold") or {}
    if rh.get("write_edge") != "fall":
        return False
    only = rh.get("write_fall_types")
    if tn is not None:
        import latch_flop as LF      # LATCH-FLOP (default off): types whose ring writer is converted to the rising edge
        if LF.rises(plan, tn):
            return False
    return tn is None or only is None or tn in only or tn.split("__")[0] in only

def ring_monitor_edge(plan, tn=None):
    """QC-SEAMS 12-05 (opt-in clock.ring_hold.monitor_write_edge "rise" | "fall"; absent = None = legacy text).
    The reverse-status monitor rings u_cland_monitor_<i> write on fclk_in_cland_dn_<i>, but their data pins
    cland_dn_ready_<i> / cland_dn_fault_<i> were constrained against the local vclk (they are no landing band with an
    fclk_in_<b>), so a kit never saw the forwarded-clock capture insertion (QC r002p parent STA: 13 seam groups, FF hold
    to -139 ps).  "rise": the kit times those pins against fclk_in_cland_dn_<i> (landing_contract.ring_input_ports);
    "fall": the same, and the monitor ring writes on the falling edge (ot_dp_clk_landing WNEG=1, T/2 hold by structure).
    The optional ring_hold.monitor_edge_types list scopes it to those receiver types ("<base>__<suffix>" matches base)."""
    rh = (plan.get("clock") or {}).get("ring_hold") or {}
    edge = rh.get("monitor_write_edge")
    only = rh.get("monitor_edge_types")
    if edge is None or (tn is not None and only is not None and tn not in only and tn.split("__")[0] not in only):
        return None
    return edge


def ring_read_lockup(plan, tn=None):
    """SELLK-1 (S81-ALLFIX-SVC SERDES-RING 11-24, COORD 05:0x R1): True when the plan opts into the read-select
    launch-side lockup of the count-aligned landing rings (clock.ring_hold.read_lockup true): every one-hot read select
    reaches the AND-OR through a kept falling-edge copy (ot_meso_dsel SELLK=1), so a select flop and its y flop on
    different clock taps get T/2 of hold margin whatever the insertion (serdes t2 multi-tap census: 473 failing hold
    endpoints, all sr (clk_t32/33) -> y (clk_t7), 6 um, +313 ps skew).  0 cycles: q / ready / fault identical
    (rtl/test/meso/sellk/run.sh).  The optional ring_hold.read_lockup_types list scopes it to those receiver types (a
    split copy "<base>__<suffix>" matches its base); absent = every type.  With tn None: the die-level flag only."""
    rh = (plan.get("clock") or {}).get("ring_hold") or {}
    if rh.get("read_lockup") is not True:
        return False
    only = rh.get("read_lockup_types")
    return tn is None or only is None or tn in only or tn.split("__")[0] in only

RING_FANOUT_CHOICES = (0, 1, 2, 4, 8, 16, 32, 64)


def ring_fanout_max(clock):
    """DIE-QC-97 CLAND-RING-FO (COORD 11-10): die-level clock.landing_ring_fanout_max = F (power of two <= 64; 0 /
    absent = legacy).  With F > 0 every WREG count-aligned ring has <= F loads per write-enable flop (write_chunk <= F)
    and per read-select copy (dsrep >= 64 / F on the legacy 64-bit read chunk), using the existing kept same-D register
    copies (0 cycles, no K change), and gen_phys emits set_max_fanout F in the kit SDC.  Default 0: byte-same kits.
    Pilot 1 (11-10 CTS): F drives the read-select copies (dsrep) and the reader START copies (RSTREP) only; the write
    chunk bound is the separate opt-in clock.landing_ring_write_chunk (ring_write_chunk_max) and the SDC line the
    separate opt-in clock.landing_ring_sdc_max_fanout (gen_phys.ring_fanout_sdc)."""
    f = (clock or {}).get("landing_ring_fanout_max", 0)
    if isinstance(f, bool) or not isinstance(f, int) or f not in RING_FANOUT_CHOICES:
        raise ValueError(f"clock.landing_ring_fanout_max must be one of {RING_FANOUT_CHOICES}, got {f!r}")
    return f


RING_WRITE_CHUNK_CHOICES = (0, 8, 16, 32, 64)


def ring_write_chunk_max(clock):
    """Opt-in write-enable fanout bound clock.landing_ring_write_chunk = C (0 / absent / 64 = legacy 64-bit chunks).
    Kept apart from landing_ring_fanout_max: halving the chunk doubles the enable flops on the forwarded start, and
    pilot 1 measured the start -> enable T/2 path failing on a wide ring (st_ei -13.4 ps TT, 52 endpoints)."""
    c = (clock or {}).get("landing_ring_write_chunk", 0)
    if isinstance(c, bool) or not isinstance(c, int) or c not in RING_WRITE_CHUNK_CHOICES:
        raise ValueError(f"clock.landing_ring_write_chunk must be one of {RING_WRITE_CHUNK_CHOICES}, got {c!r}")
    return 0 if c == 64 else c


def ring_fanout_wreg_cfg(clock, cfg):
    """The landing_ring_wreg cfg dict as built under the die fanout bound (a new dict; cfg itself when the bound is 0 or
    the type has no WREG cfg).  Read-select copies are raised only on the legacy 64-bit read chunk (read_chunk 0): a
    bounded read_chunk type keeps its own dsrep (ot_meso_dsel needs SREP | chunk width)."""
    f, cmax = ring_fanout_max(clock), ring_write_chunk_max(clock)
    if not (f or cmax) or not isinstance(cfg, dict) or not cfg:
        return cfg
    out = dict(cfg)
    wc = out.get("write_chunk", 64)
    if cmax and isinstance(wc, int) and not isinstance(wc, bool) and wc > cmax:
        out["write_chunk"] = cmax
    if f and not out.get("read_chunk"):
        ds = out.get("dsrep", 1)
        if isinstance(ds, int) and not isinstance(ds, bool) and ds * f < 64:
            out["dsrep"] = 64 // f
    return out


def ring_status_reg_all(clock):
    """DIE-QC-97 CLAND-RING-FO part (c): die-level clock.landing_ring_status_reg = true turns STATUS_REG=1 on for every
    count-aligned ring (the per-type landing_status_reg opt-in, die-wide).  Data q and ready keep their cycles; a rv/lap
    fault is seen one clk later (status_reg_added_fault_cycles 1).  Absent / false = legacy."""
    v = (clock or {}).get("landing_ring_status_reg", False)
    if not isinstance(v, bool):
        raise ValueError("clock.landing_ring_status_reg must be a boolean")
    return v


def ring_guard_reg_all(clock):
    """CLAND-RING-NEGEDGE GUARD-REG-1 (COORD 11-11 09:47): die-level clock.landing_ring_guard_reg = true turns GUARD_REG=1
    (and the STATUS_REG=1 it needs) on for every count-aligned ring: no logic on any half-cycle rclk path of the ring.
    The guards keep their falling-edge sample and their cycles (0 added); data q and ready keep their cycles; a rv/lap
    fault is seen one clk later (STATUS_REG).  Absent / false = legacy."""
    v = (clock or {}).get("landing_ring_guard_reg", False)
    if not isinstance(v, bool):
        raise ValueError("clock.landing_ring_guard_reg must be a boolean")
    return v


def ring_reset_copies(clock, w, depth, dsrep=1, read_chunk=0):
    """DIE-QC-97 CLAND-RING-FO part (d), RSTREP-1: extra same-D copies of a count-aligned ring's last reader-START stage
    under clock.landing_ring_fanout_max F (0 = legacy, no copies).  The ring (ot_dp_clk_landing_cas RSTREP) keeps the
    control flops on rst_n, gives the one-hot oh copy 0 and splits its read-select chunks (DSREP x DEPTH select flops each)
    over the remaining copies in contiguous groups of at most max(1, F // (DSREP x DEPTH)) chunks.  w = ring W (before
    the cas 64-bit padding), read_chunk = the wreg READ_CHUNK (0 = 64-bit chunks).  Returns 1 + number of chunk groups."""
    f = ring_fanout_max(clock)
    if not f:
        return 0
    rw = -(-int(w) // 64) * 64
    nch = -(-rw // int(read_chunk)) if read_chunk else rw // 64
    per = max(1, int(dsrep) * int(depth))
    cpc = max(1, f // per)
    return 1 + -(-nch // cpc)


RING_SELECT_GROUP_BITS = 8
RING_SELECT_MODULES = ("ot_dp_clk_landing", "ot_dp_clk_landing_ca", "ot_dp_clk_landing_cas")


def ring_reach_select_copies(w, read_chunk=0):
    """CLAND-SLEW-1 (GEN-CLASS-1 11-12, HEAD hd_spn_wshim_rx drv FAIL: 265 A1 pins of u_ring.dch[2].u_dsel at
    TT 418-433 ps vs 320; hd_ctl the same family).  Each 64-bit read chunk of a ring has ONE one-hot select register
    (ot_meso_dsel di) driving the 64 AND-OR cells of its chunk; with more than one chunk the band packs every chunk's di
    at the ring START bit (landing_placement cland_ctl_rekey), so the far chunks' select nets run from the START bit to
    their bits (wshim dch[2]: di at y 866, its 64 loads at y 911-942) and their routed slew is not bounded by anything
    the plan sees (repair_design estimated 0 violations at place and GRT).  Rule: a ring with more than one read chunk
    (padded W > 64) keeps one select copy per RING_SELECT_GROUP_BITS (8) bits (DSREP 8, the existing kept same-D copies
    ot_meso_dsel_sel, 0 cycles, q/ready/fault identical), and landing_placement keys every copy at its own 8-bit group
    (cland_local_chunks read 8), so no select net has more than 8 loads or leaves its group, at any type width or bus
    spread.  Single-chunk rings and bounded READ_CHUNK rings (their own dsrep) are unchanged: returns 1."""
    if read_chunk or -(-int(w) // 64) * 64 <= 64:
        return 1
    return 64 // RING_SELECT_GROUP_BITS


HARD_RING_BASES = ("ot_dp_clk_landing_ca", "ot_dp_clk_landing_cas")
RING_FANOUT_KNOBS = ("landing_ring_fanout_max", "landing_ring_write_chunk")   # die-wide, soft rings only


def paramod_key(text):
    """BIND-PARAM-ORDER-1125: 'mod #(.A(1), .B(2))' -> (mod, sorted (name, int) pairs).  Verilog named parameter
    overrides are order-free, so a plan param_wrap whose params dict was re-serialised with sorted keys (any json
    sort_keys writer) names the same paramod as the ring knob order; the old whitespace-only string compare refused it
    (false 'differs from its signed hard child' on KV A5t6+PINS binds).  Text with a non-integer override keeps the
    exact whitespace-free string compare."""
    m = re.fullmatch(r"\s*(\w+)\s*#\((.*)\)\s*", text, re.S)
    if not m:
        return re.sub(r"\s", "", text)
    pairs = re.findall(r"\.(\w+)\s*\(\s*(-?\d+)\s*\)", m.group(2))
    if len(pairs) != len(re.findall(r"\.\w+\s*\(", m.group(2))):
        return re.sub(r"\s", "", text)
    return m.group(1), tuple(sorted((k, int(v)) for k, v in pairs))


def hard_ring_params(plan, tn, bus, key=None):
    """QC-PARAMWRAP 11-12: the exact parameters of a count-aligned ring that the plan realises as a SIGNED hard child
    (partition_types[tn].hard_cores[] with param_wrap {base: ot_dp_clk_landing_ca/_cas} at physical_inst
    u_bound.u_cland_<bus>), else None.  The child master (rtl/physical/.../<master>.sv, param_wrap.wrapper_sv) is built
    and signed from exactly these parameters, so the bound ring must carry them verbatim: die-wide ring knobs
    (clock.landing_ring_status_reg / _guard_reg / _fanout_max) apply to soft rings only and never re-parameterise a
    hard child (param_wrap.wrap_bound fails closed on any difference)."""
    for t in (tn, key):
        for hc in (plan or {}).get("partition_types", {}).get(t, {}).get("hard_cores", []) or []:
            pw = hc.get("param_wrap") or {}
            if (pw.get("base") in HARD_RING_BASES
                    and (hc.get("physical_inst") or "").removeprefix("u_bound.") == f"u_cland_{bus}"):
                return dict(pw["params"])
    return None


def ring_place_copies(clock, w, read_chunk=0):
    """DIE-QC-97 PLACEREP-1: True when clock.landing_ring_fanout_max F > 0 and the ring (W = w before the cas 64-bit padding,
    read_chunk = the wreg READ_CHUNK, 0 = 64-bit chunks) has more than one read chunk: every read chunk then keeps its own
    copy of the reader placement value (ot_dp_clk_landing_cas PLACEREP), so one placement net no longer loads every chunk's
    select decode.  Rings with one chunk and F = 0 keep today's logic."""
    if not ring_fanout_max(clock):
        return False
    rw = -(-int(w) // 64) * 64
    nch = -(-rw // int(read_chunk)) if read_chunk else rw // 64
    return nch > 1


RING_WREG_REACH_CHUNK = 16    # writer chunk of the reach-default registered writer (64 / 16 = 4 enables per slot)


def plan_ring_width(plan, tn, bus):
    """the ring W the plan gives receiver type tn's landing on bus (landing_contract band ring_width, else band width + 1,
    else the type bus width + 1: the in-band epoch bit), 0 when unknown.  Plan-only, so every consumer agrees."""
    pt = (plan or {}).get("partition_types", {})
    t = pt.get(tn) or pt.get(tn.split("__")[0]) or {}
    band = (((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or {}).get(bus) or {}
    ok = lambda v: isinstance(v, int) and not isinstance(v, bool) and v > 0          # noqa: E731
    if ok(band.get("ring_width")):
        return band["ring_width"]
    if ok(band.get("width")):
        return band["width"] + 1
    for b in t.get("buses", []) or []:
        if b.get("name") == bus and ok(b.get("width")):
            return b["width"] + 1
    return 0


def ring_wreg_reach(plan, tn, bus, cfg=None):
    """CLAND-RING-LOCALITY (GEN-CLASS-1 11-12; HEAD hd_spn_wshim_rx link_i 568 b: ONE writer slot decode, OR3x4 fo 35 ->
    BUFx10 fo 67 -> AO21 slot enables along the ~200-um ring column, TT/FF slew 154/134).  The registered writer
    (WREG-1: t_rst_n flop + one write-enable flop per (slot, RING_WREG_REACH_CHUNK bits), K + 1 by strap_ties, word
    stream unchanged) is the default on every SOFT count-aligned strap ring wider than one 64-bit chunk (same reach
    test as the CLAND-SLEW-1 read copies).  -> the landing_ring_wreg cfg dict, or None for: a narrow ring, a signed hard
    child (hard_ring_params / band hard_core: built from its own params), and a type whose landing_ring_wreg says
    "reach": false (explicit opt-out; explicit "buses" entries keep their own cfg).  Non-strap rings never build WREG
    (the generator applies it on the strap form only; strap_ties / strap_k only run for the strap form)."""
    if isinstance(cfg, dict) and cfg.get("reach") is False:
        return None
    if hard_ring_params(plan, tn, bus) is not None:
        return None
    pt = (plan or {}).get("partition_types", {})
    t = pt.get(tn) or pt.get(tn.split("__")[0]) or {}
    band = (((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or {}).get(bus) or {}
    if band.get("hard_core"):
        return None
    w = plan_ring_width(plan, tn, bus)
    if ring_reach_select_copies(w) <= 1:
        return None
    return dict(buses=[bus], dsrep=ring_reach_select_copies(w), write_chunk=RING_WREG_REACH_CHUNK, reach=True)


def _soft_wide_bands(plan, tn):
    """landing_contract bands of type tn that are soft (no hard child / hard_core) and wider than one 64-bit chunk"""
    pt = (plan or {}).get("partition_types", {})
    t = pt.get(tn) or pt.get(tn.split("__")[0]) or {}
    bands = (((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or {})
    return [b for b, band in sorted(bands.items()) if not band.get("hard_core") and hard_ring_params(plan, tn, b) is None
            and ring_reach_select_copies(plan_ring_width(plan, tn, b)) > 1]


def reader_start_reach(plan, tn):
    """CLAND-RING-LOCALITY part 3 (COORD-approved; HEAD hd_spn_eshim_rx rp17 with WREG: 122/124 slew pins on the read
    copies' INPUTS, one cland_start net from the same-partition origin -> BUFx10 fo 94 into ~70 select copies along the
    column).  A type whose count-aligned rings take cland_start straight (no clock.landing_reader_start) and that has a
    wide soft band gets ONE reader-START relay stage per input ring (the existing landing_reader_start form: K - 1 via
    count_align_bind.reader_start_depth, boot +1, data unchanged) whose last stage is RSTREP with per-chunk copies
    (ring_reset_copies_reach; RSTH-1: 2 per 64-bit chunk at D4 DSREP 8).  -> 1 or 0.  0 for: an explicit
    landing_reader_start (its own depth), a type with
    signed hard-child rings none of which carries RSTREP (a hard ring signed with RSTREP > 0 keeps its
    parent's reach stage: 1), no wide soft band, or clock.landing_reader_start_reach
    false (opt-out).  Plan-only: the generator, strap K (strap_ties / verify strap_k) and the table K read this."""
    pt = (plan or {}).get("partition_types", {})
    t = pt.get(tn) or pt.get(tn.split("__")[0]) or {}
    c = t.get("clock") or {}
    if c.get("landing_reader_start") is not None or c.get("landing_reader_start_reach") is False:
        return 0
    hard = [hc for hc in t.get("hard_cores", []) or [] if (hc.get("param_wrap") or {}).get("base") in HARD_RING_BASES]
    if hard:
        # KV-D24-HUBC 11-18 (kv3_hub_C split, gate_b EMIT ft14_i): a ring signed off inside its soft parent's reach form
        # carries RSTREP > 0: its rst_xn copies are the parent's reach reader-START stage.  When that ring becomes a
        # hard child the parent keeps the same ONE stage (same K, boot and RSTREP as the signed context), else the bound
        # ring loses RSTREP and differs from its signed child.  Hard rings without RSTREP keep 0 (unchanged).
        return 1 if any(int(((hc.get("param_wrap") or {}).get("params") or {}).get("RSTREP", 0) or 0) > 0
                        for hc in hard) else 0
    return 1 if _soft_wide_bands(plan, tn) else 0


def _private_raw_copy(tn, bus, side, raw, outputs, body, logic):
    """FLOW-6 (reader, 10-30) / LANDING-WRAP-TOOL (writer, 11-23): the START stage raw reset `raw` of `side` must be a
    registered wavefront relay Q.  When that Q also drives an output port (`output raw` or `assign <output> = raw;`), a
    START stage on it would make the port flop feed internal logic (face_guard 'shared').  The relay's one native body
    ot_dp_rrelay then becomes ot_dp_head_raw_export_pair (same instance, clk, D and Q; export_q <= D: the same release
    edge as Q, +1 flop at the same site, 0 added cycles, so every reset latency and K stay as planned) and the stage
    takes export_q (<raw>_reader_raw; one pair per relay, shared by every reader and writer stage on it).
    -> (None, body) for a relay that drives no port (body unchanged), else (record, body)."""
    prior = re.search(r"\bot_dp_head_raw_export_pair\s+(\w+)\s*\([^;]*?\.q\(\s*" + re.escape(raw) +
                      r"\s*\)[^;]*?\.export_q\(\s*(" + re.escape(raw) + r"_reader_raw)\s*\)\s*\);", body, re.S)
    if prior is not None:
        return dict(net=prior.group(2), instance=prior.group(1), port_net=raw, added_flops=1, added_cycles=0), body
    if not re.search(r"\bot_dp_rrelay(?:_nl)?\s+\w+\s*\([^;]*?\.q\(\s*" + re.escape(raw) + r"\s*\)[^;]*?\);",
                     body + "\n" + "\n".join(logic), re.S):
        raise LandingError(f"{tn}.{bus}: {side} START raw reset {raw} has no registered wavefront driver")
    if not (raw in outputs or any(o in outputs for o in
                                  re.findall(r"\bassign\s+(\w+)\s*=\s*" + re.escape(raw) + r"\s*;", body))):
        return None, body
    rel = list(re.finditer(r"\bot_dp_rrelay\s+(\w+)\s*\(([^;]*?\.q\(\s*" + re.escape(raw) + r"\s*\)[^;]*?)\);",
                           body, re.S))
    if len(rel) != 1:
        raise LandingError(f"{tn}.{bus}: {side} START raw reset {raw} drives an output port and its relay "
                           f"is not one native body ot_dp_rrelay (private copy impossible)")
    m = rel[0]
    done = dict(net=f"{raw}_reader_raw", instance=m.group(1), port_net=raw, added_flops=1, added_cycles=0)
    body = (body[:m.start()] + f"ot_dp_head_raw_export_pair {m.group(1)} ({m.group(2).rstrip()}, "
            f".export_q({done['net']}));" + body[m.end():])
    logic += [f"    wire {done['net']};  // FLOW-6 private {side} START raw copy ({raw} drives an output port)"]
    return done, body


def reader_start_owners(cfg):
    """R-REACH-1 trunk sharing (RULES-REACH-1 11-13, RULEBOOK R-REACH): {bus: [owner bus of stage i]} of a
    clock.landing_reader_start config.  With cfg.share_trunk (opt-in, written by reach_rules.fix_start) stage i of a
    branch whose stages 0..i equal another branch's (same xy_um and raw_reset, stage by stage) is ONE kept relay, named
    after the first such bus in sorted order: the origin then drives one relay per region trunk instead of one per
    ring (<= 48 loads per copy), and each trunk relay fans out only where the sites diverge.  The LAST stage is always
    the bus's own (its RSTREP copies feed that ring).  Same depth on every branch, so K / boot cycles are unchanged
    by sharing.  Absent / false: every bus owns all its stages (byte-identical output).  Read by the generator,
    clock_landing_verify and landing_place."""
    br = (cfg or {}).get("branches") or {}
    share = bool((cfg or {}).get("share_trunk"))
    own, first = {}, {}
    for b in sorted(br):
        st = br[b].get("stages", []) if isinstance(br[b], dict) else []
        row, key = [], ()
        for i, s in enumerate(st):
            key = key + ((tuple(s.get("xy_um") or ()), s.get("raw_reset")),)
            row.append(b if (not share or i == len(st) - 1) else first.setdefault(key, b))
        own[b] = row
    return own


RING_RESET_COPY_LOADS_MAX = 48     # CLAND-RELAY-3 (COORD 11-13 (3)): loads per reader-START copy, under the 64 fanout


def ring_reset_copies_per_chunk(dsrep=1, depth=4):
    """RSTH-1 (CLAND-RELAY-3, COORD 11-13 (3)): reset copies per read chunk = the smallest divisor h of DSREP whose copy
    load (DSREP/h select copies x 2 DEPTH control pins (align/on per one-hot flop) + 1 align inverter) is <=
    RING_RESET_COPY_LOADS_MAX.  Measured (CLAND-RELAY-2 hd_turn_b wc16 / hd_spn_wshim_rx, D4 DSREP 8): one copy per chunk
    = 65 loads (64 u_sel pins + 1 INV), one over the place-stage fanout 64 -> BUFx2 fo64 trees at 331-336 ps routed.
    D4 DSREP 8 -> 2 (33 loads); D8 DSREP 8 -> 4 (33); DSREP 1-2 -> 1.  ot_meso_ring_ca derives the same count from RSTN."""
    dsrep, depth = max(1, int(dsrep)), int(depth)
    for h in range(1, dsrep + 1):
        if dsrep % h == 0 and (dsrep // h) * 2 * depth + 1 <= RING_RESET_COPY_LOADS_MAX:
            return h
    return dsrep


def ring_reset_copies_reach(w, read_chunk=0, dsrep=1, depth=4):
    """RSTREP count of a reach-default reader START (reader_start_reach): 1 (oh) + ring_reset_copies_per_chunk copies
    per read chunk (RSTH-1; 1 per chunk at DSREP 1-2), 0 for a single-chunk ring"""
    rw = -(-int(w) // 64) * 64
    nch = -(-rw // int(read_chunk)) if read_chunk else rw // 64
    return 1 + ring_reset_copies_per_chunk(dsrep, depth) * nch if nch > 1 else 0


def reader_reset_copies(plan, tn, bus, w, read_chunk=0, dsrep=1, depth=4):
    """CLAND-RING-LOCALITY (COORD-approved whole-family rule): the RSTREP count the LAST reader-START stage of a soft
    count-aligned strap ring takes by default, for the reach stage (reader_start_reach) AND for an explicit
    landing_reader_start chain: 1 (oh) + per-chunk copies (ring_reset_copies_reach; RSTH-1: 2 per chunk at D4 DSREP 8),
    0 for a single-chunk ring, a signed hard child (hard_ring_params / band hard_core) or
    clock.landing_reader_start_reach false.  dsrep / depth = the ring's DSREP / DEPTH.  Same-D kept copies at the stage:
    0 cycles, no K change.  Read by the generator and clock_landing_verify."""
    pt = (plan or {}).get("partition_types", {})
    t = pt.get(tn) or pt.get(tn.split("__")[0]) or {}
    c = t.get("clock") or {}
    if c.get("landing_reader_start_reach") is False or hard_ring_params(plan, tn, bus) is not None:
        return 0
    if ((c.get("landing_contract") or {}).get("bands") or {}).get(bus, {}).get("hard_core"):
        return 0
    return ring_reset_copies_reach(w, read_chunk, dsrep, depth)


def ring_start_reg_buses(tn, cfg):
    """START-REG-1 (KV-BRIDGE-PC 12-25): landing_ring_wreg.start_reg_buses = the buses whose forwarded START ends in one
    falling-edge flop at the pin (ot_meso_wen_ff NEG=1, u_cland_ws_<bus>, clocked by fclk_in_<bus>) IN FRONT of the WREG
    ring.  The two registers are in series, so the writer starts one more fclk edge later: strap K + 2 (WREG + this one),
    0 data cycles.  With K + 1 or K + 3 every word is wrong and the ring raises no fault, so the entry and the netlist must
    agree (clock_landing_verify.ring_start, start_reg_mismatch).  Every listed bus must also be in buses."""
    sr = cfg.get("start_reg_buses") if cfg else None
    if sr is None:
        return frozenset()
    if (not isinstance(sr, list) or not sr or any(not isinstance(b, str) or not re.fullmatch(r"[A-Za-z_]\w*", b) for b in sr)
            or len(sr) != len(set(sr))):
        raise ValueError(f"{tn}: landing_ring_wreg.start_reg_buses must list unique bus names")
    missing = sorted(set(sr) - set(cfg["buses"]))
    if missing:
        raise ValueError(f"{tn}: landing_ring_wreg.start_reg_buses {missing} not in buses (the register sits in front of a WREG ring)")
    return frozenset(sr)


def start_relay(plan, tn, bus):
    """START-RELAY-1: clock.landing_start_relay = {bus: [[x, y], ...]} puts one kept falling-edge flop per site
    (ot_meso_wen_ff NEG=1 on the forwarded clock, u_cland_fsr<k>_<bus>, k = 0 at the pin) between cland_fstart_in_<bus>
    and the ring's t_rst_n, for a ring far from its START pin.  Only the START is delayed: N flops start the writer N
    fclk edges later, strap K + N (count_align_bind.strap_ties), 0 data cycles.  A split copy "<base>__<suffix>" reads
    its base.  -> list of [x, y] ([] = none)"""
    pt = plan.get("partition_types", {})
    t = pt.get(tn) or pt.get(tn.split("__")[0]) or {}
    cfg = (t.get("clock") or {}).get("landing_start_relay")
    if cfg is None:
        return []
    if not isinstance(cfg, dict):
        raise ValueError(f"{tn}: clock.landing_start_relay must be an object {{bus: [[x, y], ...]}}")
    sites = cfg.get(bus)
    if sites is None:
        return []
    if (not isinstance(sites, list) or not 1 <= len(sites) <= 8
            or any(not isinstance(p, list) or len(p) != 2 for p in sites)):
        raise ValueError(f"{tn}.{bus}: landing_start_relay needs 1 to 8 [x, y] sites")
    if bus in ring_start_reg_buses(tn, (t.get("clock") or {}).get("landing_ring_wreg")):
        raise ValueError(f"{tn}.{bus}: landing_start_relay and landing_ring_wreg.start_reg_buses both delay the START")
    return sites


def ring_wreg_subset(cfg, buses):
    """landing_ring_wreg of one split copy: only its own buses, also in start_reg_buses (dropped when none is left)."""
    out = {k: list(v) if isinstance(v, list) else v for k, v in cfg.items()} | {"buses": list(buses)}
    if "start_reg_buses" in out:
        out["start_reg_buses"] = [b for b in out["start_reg_buses"] if b in out["buses"]]
        if not out["start_reg_buses"]:
            del out["start_reg_buses"]
    return out


START_REG_INST = re.compile(r"\bu_cland_ws_(\w+)")      # the whole identifier: a name that is no planned bus is reported as it stands


def start_reg_mismatch(plan, tn, text):
    """START-REG-1 for a BUILT block: its RTL or gate netlist against the plan entry.  -> list of findings (empty = agree)"""
    t = plan["partition_types"][tn]
    want = set(ring_start_reg_buses(tn, (t.get("clock") or {}).get("landing_ring_wreg")))
    have = set(START_REG_INST.findall(text))
    return ([f"{tn}.{b}: start_reg_buses names it, but the block has no u_cland_ws_{b} (strap K one too high)" for b in sorted(want - have)]
            + [f"{tn}.{b}: the block has u_cland_ws_{b}, but start_reg_buses does not name it (strap K one short)" for b in sorted(have - want)])


RING_INST = re.compile(r"\bot_dp_clk_landing_cas\s*#\(((?:\s*\.\w+\s*\([^()]*\)\s*,?)*)\s*\)\s*\\?u_cland_(\w+)\s*\(")


def ring_writer_mismatch(plan, tn, text):
    """RING-WRITER-STOP (KV-PC-ROWS 12-26): the write stages every SOFT ring of a bound block really has (WREG + FREG + the START
    register u_cland_ws_<bus>) against ring_write_reg(...)["depth"], the number count_align_bind.strap_ties adds to its strap K.  One
    off = every word wrong; a LITE ring has no monitor and raises no fault then.  text = the block's bound RTL.  -> findings (empty = agree)"""
    flops = set(START_REG_INST.findall(text))
    out = []
    for par, bus in RING_INST.findall(text):
        v = dict(re.findall(r"\.(\w+)\s*\(\s*([^()]*?)\s*\)", par))
        have = int(v.get("WREG", 0)) + int(v.get("FREG", 0)) + (bus in flops)
        want = (ring_write_reg(plan, tn, bus) or {}).get("depth", 0)
        if have != want:
            out.append(f"{tn}.{bus}: the block has {have} write stage(s) (WREG {v.get('WREG', 0)}, FREG {v.get('FREG', 0)}, START register "
                       f"{int(bus in flops)}), strap K counts {want}: every word would be wrong" + (", without a fault (LITE ring)" if v.get("LITE") == "1" else ""))
    n, m = len(re.findall(r"\bot_dp_clk_landing_cas\s*(?:#|\\?u_)", re.sub(r"//[^\n]*", "", text))), len(RING_INST.findall(re.sub(r"//[^\n]*", "", text)))
    if n != m:                                   # never pass over a ring in silence
        out.append(f"{tn}: {n} landing ring(s) in the block, only {m} readable (parameters or u_cland_<bus> name): their write stages are not checked")
    return start_reg_mismatch(plan, tn, text) + out


def ring_write_reg(plan, tn, bus):
    """WREG-1 (DIE-HEAD-58 TURNB 11-03): {"depth": 1, "dsrep": n} when receiver type tn opts bus into the registered
    ring writer (partition_types[tn].clock.landing_ring_wreg = {"buses": [...], "dsrep": n}; a split copy
    "<base>__<suffix>" reads its base): t_rst_n registered at the face + one write-enable flop per (slot, 64-bit chunk)
    (ot_dp_clk_landing_cas WREG=1) and n read-select copies per chunk (DSREP).  The writer starts one fclk edge later, so
    count_align_bind.strap_ties ties K + 1 (the landing_writer_start W=1 rule); the word stream q is unchanged.
    "start_reg_buses" adds the falling-edge START flop at the pin: one more K (ring_start_reg_buses).
    None when absent."""
    pt = plan.get("partition_types", {})
    t = pt.get(tn) or pt.get(tn.split("__")[0]) or {}
    cfg = (t.get("clock") or {}).get("landing_ring_wreg")
    if cfg and (not isinstance(cfg, dict) or not isinstance(cfg.get("buses"), list)):
        raise ValueError(f"{tn}: clock.landing_ring_wreg must be {{\"buses\": [...], \"dsrep\": n}}")
    start_reg = ring_start_reg_buses(tn, cfg)
    if start_reg:
        cfg = {k: v for k, v in cfg.items() if k != "start_reg_buses"}
    # A wide ring selected for a face register keeps its stock reach-derived
    # DSREP and write chunk. Explicit WREG settings apply only to listed buses.
    authored_freg_buses = cfg.get("freg_buses") if cfg else None
    if authored_freg_buses is not None and (cfg.get("freg") or cfg.get("freg_numeric_order")):
        raise ValueError(f"{tn}: landing_ring_wreg.freg_buses excludes freg and freg_numeric_order")
    _listed = bool(cfg) and bus in cfg["buses"]
    if not cfg or bus not in cfg["buses"]:
        # CLAND-RING-LOCALITY (GEN-CLASS-1 11-12, COORD-approved family rule): a wide soft ring gets the registered
        # writer by default.  The ONE shared rule (ring_wreg_reach) is read by every WREG consumer (generator, strap
        # K in count_align_bind.strap_ties and clock_landing_verify.strap_k, placement rows), so K and RTL agree.
        cfg = ring_wreg_reach(plan, tn, bus, cfg)
        if not cfg:
            return None
    cfg = ring_fanout_wreg_cfg(plan.get("clock"), cfg)   # DIE-QC-97: die fanout bound (0 = cfg unchanged)
    # HARD-RING-WREG-1 (FABLE-FIX-KV-HUB-R5 11-21, kv3_hub_Ei strict bind): landing_ring_wreg is ONE cfg per type, so a type
    # that already opts a soft bus in with "freg": true (kv3_hub_Ei i_hp_fault_N_q_d1) could not list a signed hard ring
    # there: the shared freg landed on the hard ring too (FREG-DECL-1 error, K + 2 instead of K + 1) although its master
    # was built and signed WITHOUT the face register.  A LISTED bus that the plan realises as a signed hard child with
    # WREG = 1 and FREG = 0 therefore never takes the type cfg freg (a hard child is built from its own params and is
    # not re-parameterised by type knobs: hard_ring_params).  One direction only: a child signed WITH FREG under a cfg
    # without freg stays the fail-closed "signed hard child" mismatch, and dsrep / chunks keep the existing path.
    hp = hard_ring_params(plan, tn, bus) if _listed else None
    if hp is not None and int(hp.get("WREG", 0)) == 1 and not int(hp.get("FREG", 0)) and cfg.get("freg"):
        cfg = {k: v for k, v in cfg.items() if k not in ("freg", "freg_numeric_order")}
    # FREG-BUSES-1 (QC-SLE-R5 11-22, opt-in, absent = byte-identical): landing_ring_wreg.freg is ONE boolean for every listed bus of the
    # type.  "freg_buses": [bus, ..] puts the rising-fclk face register (FREG=1, +1 data cycle on that crossing, declared on the bind
    # sidecar exactly as for freg) on those buses only, so a half-cycle port -> landing D class (QC sle_ctl cws1_i / cws2_i /
    # x_hc1_st_b_i, TT -92..-111 ps) is registered at the pin face without paying the cycle on the other buses.  Exclusive with
    # "freg" and "freg_numeric_order".
    fb = authored_freg_buses
    if fb is not None:
        if (not isinstance(fb, list) or not fb or len(fb) != len(set(fb))
                or any(not isinstance(b, str) or not re.fullmatch(r"[A-Za-z_]\w*", b) for b in fb)):
            raise ValueError(f"{tn}: landing_ring_wreg.freg_buses must list unique bus names")
        cfg = {k2: v for k2, v in cfg.items() if k2 != "freg_buses"}
        cfg["freg"] = bus in fb
    dsrep = cfg.get("dsrep", 1)
    if isinstance(dsrep, bool) or not isinstance(dsrep, int) or dsrep < 1 or 64 % dsrep:
        raise ValueError(f"{tn}: landing_ring_wreg.dsrep must divide 64")
    # FREG-1 (DIE-HEAD-58 ruling 11-03): "freg": true adds the rising-fclk face register on d + t_rst_n (cas FREG=1):
    # data and writer start one cycle later together -> one more K at bind (keeps the ring window) = ONE added data
    # cycle on that crossing (q one clk later; TB_FREG bench)
    freg = cfg.get("freg", False)
    if not isinstance(freg, bool):
        raise ValueError(f"{tn}: landing_ring_wreg.freg must be a boolean")
    write_chunk = cfg.get("write_chunk", 64)
    if isinstance(write_chunk, bool) or not isinstance(write_chunk, int) or write_chunk not in (1, 2, 4, 8, 16, 32, 64):
        raise ValueError(f"{tn}: landing_ring_wreg.write_chunk must divide 64")
    numeric = cfg.get("freg_numeric_order", False)
    if not isinstance(numeric, bool) or (numeric and not freg):
        raise ValueError(f"{tn}: freg_numeric_order requires boolean true and freg=true")
    # DIE-HEAD-84 (CTL_n vC/vD): the cas READ_CHUNK / WRITE_TAIL internal form (bounded read chunks of any width,
    # partial last write chunk); same cycles, so no K or data-cycle change.  0 / false = the legacy form.
    read_chunk = cfg.get("read_chunk", 0)
    if isinstance(read_chunk, bool) or not isinstance(read_chunk, int) or not 0 <= read_chunk <= 64:
        raise ValueError(f"{tn}: landing_ring_wreg.read_chunk must be an integer 0..64")
    write_tail = cfg.get("write_tail", False)
    if not isinstance(write_tail, bool):
        raise ValueError(f"{tn}: landing_ring_wreg.write_tail must be a boolean")
    if bus in start_reg and freg:
        raise ValueError(f"{tn}.{bus}: landing_ring_wreg.start_reg_buses and freg are exclusive (not benched together)")
    out = dict(depth=1 + int(freg) + int(bus in start_reg), dsrep=dsrep, freg=freg)
    if bus in start_reg:
        out["start_reg"] = True      # START-REG-1: strap_ties, strap_k and the emitter all read this one entry
    if cfg.get("reach"):
        out["reach"] = True          # CLAND-RING-LOCALITY default (ring_wreg_reach), not a plan opt-in
    if write_chunk != 64:
        out["write_chunk"] = write_chunk
    if read_chunk:
        out["read_chunk"] = read_chunk
    if write_tail:
        out["write_tail"] = True
    if numeric:
        out["freg_numeric_order"] = True
    return out



def ring_read_select_copies(plan, tn, bus):
    """Optional read-select replication only; no writer stage or K adjustment.

    clock.landing_ring_dsrep = {"buses": [...], "dsrep": n} selects existing
    ot_dp_clk_landing_cas DSREP hardware independently of landing_ring_wreg.
    """
    types = plan.get("partition_types", {})
    typ = types.get(tn) or types.get(tn.split("__")[0]) or {}
    cfg = (typ.get("clock") or {}).get("landing_ring_dsrep")
    if cfg is None:
        return None
    if (not isinstance(cfg, dict) or not isinstance(cfg.get("buses"), list)
            or any(not isinstance(b, str) for b in cfg["buses"])):
        raise LandingError(f"{tn}: clock.landing_ring_dsrep must list buses and dsrep")
    copies = cfg.get("dsrep")
    if isinstance(copies, bool) or not isinstance(copies, int) or copies < 1 or 64 % copies:
        raise LandingError(f"{tn}: landing_ring_dsrep.dsrep must divide 64")
    f = ring_fanout_max(plan.get("clock"))   # DIE-QC-97: same die bound as ring_write_reg (no conflict with its dsrep)
    if f and copies * f < 64:
        copies = 64 // f
    return copies if bus in cfg["buses"] else None


def legacy_input_freg(plan, tn, bus):
    """Explicit rising-fclk payload capture of the legacy ring, +1 data cycle.

    This does not change its free-running pointer or receiver training. It is
    separate from the count-aligned WREG/FREG start/count-frame mechanism.
    """
    types = plan.get("partition_types", {})
    typ = types.get(tn) or types.get(tn.split("__")[0]) or {}
    cfg = typ.get("clock", {}).get("landing_input_freg")
    if cfg is None:
        return False
    if (not isinstance(cfg, list) or any(not isinstance(b, str) for b in cfg)
            or len(cfg) != len(set(cfg))
            or any(not re.fullmatch(r"[A-Za-z_]\w*", b) for b in cfg)):
        raise LandingError(f"{tn}: landing_input_freg must list unique legacy input buses")
    return bus in cfg


def ca_mixed(ca):
    """CA-MIXED-1 (TOK-VERIFY-1 11-11, opt-in count_aligned.mixed): the count-aligned / ring choice is made PER
    LANDING.  A landed crossing listed in count_aligned.ports gets the count-aligned ring and its region's count
    origin; every other landed crossing keeps today's ring (ot_dp_clk_landing, its own phase), priced at
    count_aligned.ring_cycles[pid] (the measured LEAD/LAG count, landing_ca_select.py) or the nominal 3.
    Without the flag a count-aligned table covers the whole network (every crossing must be in the bind)."""
    return bool(ca) and bool(ca.get("mixed"))


def ca_port(ca, pid):
    """True when landed crossing pid takes the count-aligned form: every crossing of a whole-network table, only
    the bind's crossings of a mixed table (CA-MIXED-1)."""
    if not ca:
        return False
    return pid in ca["ports"] if ca_mixed(ca) else True


def ring_cycles(ca, pid):
    """Priced data cycles of a ring (not count-aligned) crossing: nominal 3, or in a mixed table the per-landing
    measured count count_aligned.ring_cycles[pid] (positive integer)."""
    n = (ca.get("ring_cycles") or {}).get(pid, 3) if ca_mixed(ca) else 3
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise LandingError(f"{pid}: ring_cycles must be a positive integer, got {n!r}")
    return n


def output_qreg(plan, tn, bus):
    """CLAND-QREG-1 (COORD 11-11, owner rule: a pipeline cycle, not a setup/hold trade): receiver type tn lists input
    bus in partition_types[tn].clock.landing_output_qreg -> its landing ring (legacy ot_dp_clk_landing or count-aligned
    _ca/_cas) gets QREG=1: one kept rclk register stage on q between the ring readout and the boundary flop.  The ring,
    its window and ready/fault are unchanged; the crossing carries ONE more data cycle, counted once:
      legacy ring: +1 on the row added_cycles / lane cycles here (the sidecar added_cycles must say so);
      count-aligned ring (the HEAD FREG convention, n4_event "sched_lat +1, raw K unchanged"): the die event raises the
      sidecar sched_lat AND logical K by 1 and marks the port "output_qreg": 1; count_align_bind ties the physical ring
      K = logical K - 1 (the stage is outside the ring), so the window is unchanged and the cycle is in sched_lat.
    A split copy "<base>__<suffix>" reads its base.  Absent = byte-same RTL."""
    types = plan.get("partition_types", {})
    typ = types.get(tn) or types.get(tn.split("__")[0]) or {}
    cfg = (typ.get("clock") or {}).get("landing_output_qreg")
    if cfg is None:
        return False
    if (not isinstance(cfg, list) or any(not isinstance(b, str) for b in cfg) or len(cfg) != len(set(cfg))
            or any(not re.fullmatch(r"[A-Za-z_]\w*", b) for b in cfg)):
        raise LandingError(f"{tn}: landing_output_qreg must list unique landed input buses")
    return bus in cfg


def ctl_hold_hb4(plan, tn, bus):
    """SEAMHOLD-CTL-K5-DI (HEAD-INT-R2 11-26): HB4 count in front of the three control inputs (cland_dn_ready_<bus>,
    cland_dn_fault_<bus>, cland_fstart_in_<bus>) of landed input bus <bus> of type tn, from
    partition_types[tn].clock.landing_ctl_hold_hb4 {bus: N}; 0 / absent = none (byte-same RTL).  A split copy
    "<base>__<suffix>" reads its base.  Pure delay, no flop, no data or status cycle."""
    types = plan.get("partition_types", {})
    typ = types.get(tn) or types.get(tn.split("__")[0]) or {}
    cfg = (typ.get("clock") or {}).get("landing_ctl_hold_hb4")
    if cfg is None:
        return 0
    if (not isinstance(cfg, dict) or not cfg
            or any(type(v) is not int or not 1 <= v <= 8 or not re.fullmatch(r"[A-Za-z_]\w*", str(k)) for k, v in cfg.items())):
        raise LandingError(f"{tn}: landing_ctl_hold_hb4 must map landed input buses to an HB4 count 1..8")
    return int(cfg.get(bus, 0))


def raw_landing_hold_hb4(plan, tn):
    # Two noninverting buffers on each raw data input of the priced West RX ring.
    types = plan.get("partition_types", {})
    typ = types.get(tn) or types.get(tn.split("__")[0]) or {}
    clock = typ.get("clock") or {}
    if "landing_raw_data_hold_hb4" not in clock:
        return 0
    count = clock["landing_raw_data_hold_hb4"]
    if tn.split("__")[0] != "hd_spn_wshim_rx" or type(count) is not int or count != 2:
        raise LandingError(f"{tn}: landing_raw_data_hold_hb4 requires exact hd_spn_wshim_rx and two pads")
    return count


def check_ca_freg_declared(plan, tn, bus, c, pid, err=None):
    """FREG-DECL-1 (COORD 11-11, fail closed): the count-aligned FREG face register (landing_ring_wreg.freg) delays data
    AND writer start one fclk; strap_ties adds K + 2 (WREG + FREG), so q is ONE clk later than the plan's geometric
    latency.  Neither the planner (count_align_plan lat_cycles) nor the generator adds that cycle: only a die event
    that raises the sidecar sched_lat by 1 (HEAD n4_event convention) counts it.  Such a crossing must therefore DECLARE
    it on its bind sidecar port: count_aligned.ports[pid]["freg"] = 1 ("this sched_lat includes the FREG cycle").
    A FREG ring without the mark (cycle uncounted: the receiver is one cycle late) or a mark without FREG (stale sidecar)
    is an error.  The legacy landing_input_freg needs no mark: its +1 is added here (crossing_cycles / Landings rows)
    and a sidecar added_cycles that disagrees already fails."""
    wreg = ring_write_reg(plan, tn, bus)
    freg = bool(wreg and wreg.get("freg"))
    if freg != bool(c.get("freg")):
        msg = (f"count-aligned landing {pid} ({tn}.{bus}): " + (
            "landing_ring_wreg.freg adds one data cycle but the bind sidecar port does not declare it; raise "
            "count_aligned.ports[].sched_lat (and the source sidecar added_cycles) by 1 and set \"freg\": 1"
            if freg else "bind sidecar declares \"freg\": 1 but the plan has no landing_ring_wreg.freg on this bus "
            "(stale sidecar: lower sched_lat by 1 and drop the mark)"))
        raise (err or LandingError)(msg)


def crossing_cycles(plan, ca, pid):
    """The plan selects hardware; its explicit capture is counted exactly once."""
    p = next(p for p in plan["ports"] if p["id"] == pid)
    tn = next(r["type"] for r in plan["partitions"] if r["name"] == p["dst"]["part"])
    capture = legacy_input_freg(plan, tn, p["dst"]["bus"])
    if ca_port(ca, pid) and capture:
        raise LandingError(f"{pid}: legacy input FREG and count-aligned form are exclusive")
    # CLAND-QREG-1: a count-aligned crossing carries its output stage inside sched_lat (see output_qreg)
    return ca_cycles(ca, pid) + int(capture) + (0 if ca_port(ca, pid) else int(output_qreg(plan, tn, p["dst"]["bus"])))


def ring_taps(plan, tn):
    """[(x, y)] of the taps whose wavefront relays drive rst_n_t<i> in type tn (type frame): the index space a ring
    reset node rst_n_t<i> refers to.  A plan clock.taps list of kind 'core' entries (S81 12.8a plan-defined core
    clock entries) is NOT that index space: the reset tree numbers its relays over schema.tap_grid
    (reset_tree._taps), so such types use the reset tree's own taps. A physical type with only tap_um/tap_mode
    also uses that generated grid; an absent explicit list must not silently assign every ring to tap zero.
    S81-RINGTAP-1 (11-08, slice_station__t45 G2 setup -199 ps): tap_mode "grid" / "grid+explicit" ALSO uses the
    reset tree's taps when the type carries an explicit clock.taps list: reset_tree._taps never reads that list in
    these modes, so numbering rst_n_t<i> over it picks a relay on another grid tap (t45 ft1_i ring at the W face took
    rst_n_t2, placed 1267 um away, instead of rst_n_t4 at 239 um: a 37-buffer sync-reset wire, TT -199 ps).
    QC-TYPES-10/CLAND (11-08): tap_mode "density" is the same case (reset_tree._taps = schema.tap_grid, which never
    reads clock.taps there): every QC soft type carries a 2-entry 'glue' clock.taps list, so every ring took
    rst_n_t0/t1 (slw_fe_v1 E-face rings on rst_rl_77, 897 um away; 680 ring raw copies >405 um in 80 QC types).
    Types without a mode keep their existing behaviour."""
    ck = plan["partition_types"][tn].get("clock", {})
    taps = ck.get("taps", [])
    generated_grid = (not taps and ("tap_um" in ck or "tap_mode" in ck)) or \
        ck.get("tap_mode") in ("grid", "grid+explicit", "density") or \
        bool(plan["partition_types"][tn].get("reset", {}).get("consumer_sites_um"))   # RING-RESET-KEY-ANY-MODE: frozen consumers = the only relays, in every tap mode
    if not generated_grid and not any(x.get("kind") == "core" for x in taps):
        return [tuple(x["xy"]) for x in taps]
    import schema
    import reset_tree as RT
    e = _RING_PLAN.get(id(plan))
    if e is None or e[0] is not plan:
        e = _RING_PLAN[id(plan)] = (plan, schema.Plan(plan))
    # RING-RESET-KEY 11-19 (FABLE-FIX-KV-PV, KV pv strict bind: "kv3_pv_v2.ft26_i: timed local wavefront reset relay rst_n_t393
    # not found" on 4 types): this list is the index space of rst_n_t<i>, so it is the RESET view (reset_tree._taps): with
    # reset.consumer_sites_um that is the frozen consumer site list, the only sites that have a relay.  RESET-KEY read the
    # clock taps here; a ring whose nearest clock tap was one appended after the freeze then named a relay that does not
    # exist (or, below the frozen count, another relay than the bound one).  Without the key both views are one table.
    return [(x, y) for _, x, y in RT._taps(e[1], tn)]


def declared_landing_ports(plan):
    """Return the data-port IDs with a declared forwarded-clock companion."""
    network = (plan.get("clock") or {}).get("landing_network")
    if not isinstance(network, dict) or not isinstance(network.get("edges"), list):
        raise ValueError("physical landings require plan.clock.landing_network.edges")
    prefix = "cland_clk__"
    return frozenset(edge["id"][len(prefix):] for edge in network["edges"]
                     if edge.get("kind") == "clock" and edge.get("id", "").startswith(prefix))


def network_lane_cycles(plan):
    """Exact nominal data cycles from source-bound physical forwarded edges.

    Monitor edges add boot time only. Native fixed_cycles is left intact.
    The endpoint names are checked, so arbitrary clock metadata cannot price
    a functional lane or silently add a second copy of a physical crossing.
    """
    net=plan.get("clock",{}).get("landing_network")
    if not net:return {}
    ca=net.get("data_cycles_per_crossing")=="count_aligned"
    if not ca and net.get("data_cycles_per_crossing")!=3:raise LandingError("clock landing network requires the proved nominal +3 contract")
    if ca and not isinstance(net.get("count_aligned_cycles"),dict):raise LandingError("count-aligned landing network needs per-crossing count_aligned_cycles")
    # CA-MIXED-1: per-landing form; a crossing outside count_aligned_cycles is a ring at ring_cycles[pid] (default 3)
    mixed=ca and bool(net.get("count_aligned_mixed"))
    mca=dict(mixed=True,ports=net["count_aligned_cycles"],ring_cycles=net.get("ring_cycles") or {}) if mixed else None
    ports={p["id"]:p for p in plan["ports"]};owners=defaultdict(list)
    for lane in plan["lanes"]:
        for pid in lane["ports"]:owners[pid].append(lane["id"])
    out=defaultdict(int);seen=set()
    for edge in net.get("edges",[]):
        if not edge["id"].startswith("cland_clk__"):continue
        pid=edge["id"][len("cland_clk__"):];p=ports.get(pid)
        if p is None or pid in seen:raise LandingError("stale/duplicate functional clock landing "+pid)
        seen.add(pid)
        expected=dict(src=dict(part=p["src"]["part"],bus="fclk_out_"+p["src"]["bus"]),dst=dict(part=p["dst"]["part"],bus="fclk_in_"+p["dst"]["bus"]))
        if edge.get("kind")!="clock" or any(edge[k]!=expected[k] for k in ("src","dst")):
            raise LandingError("clock landing physical endpoints changed "+pid)
        if len(owners[pid])!=1:raise LandingError("clock landing must identify exactly one logical lane "+pid)
        if mixed:
            tn = next(q["type"] for q in plan["partitions"] if q["name"] == p["dst"]["part"])
            capture = legacy_input_freg(plan, tn, p["dst"]["bus"])
            if pid in mca["ports"]:
                if capture:raise LandingError(f"{pid}: legacy input FREG and count-aligned form are exclusive")
                out[owners[pid][0]] += int(mca["ports"][pid])
            else:
                out[owners[pid][0]] += ring_cycles(mca, pid) + int(capture) + int(output_qreg(plan, tn, p["dst"]["bus"]))
            continue
        if ca and pid not in net["count_aligned_cycles"]:raise LandingError("count-aligned crossing has no planned latency "+pid)
        tn = next(q["type"] for q in plan["partitions"] if q["name"] == p["dst"]["part"])
        capture = legacy_input_freg(plan, tn, p["dst"]["bus"])
        if ca and capture:
            raise LandingError(f"{pid}: legacy input FREG and count-aligned form are exclusive")
        out[owners[pid][0]] += int(net["count_aligned_cycles"][pid]) if ca else \
            3 + int(capture) + int(output_qreg(plan, tn, p["dst"]["bus"]))   # CLAND-QREG-1 (CA: inside sched_lat)
    if mixed:
        stale=sorted(set(net["count_aligned_cycles"])-seen)
        if stale:raise LandingError(f"count-aligned latency for {len(stale)} crossings with no landing edge: {stale[:3]}")
    return dict(out)


START_PIN_IN = "cland_tstart_in"     # == count_align_bind.START_PIN_IN
RAW_RESET_PIN_OUT = "cland_raw_reset_out"
START_PIN_OUT = "cland_tstart_out"   # == count_align_bind.START_PIN_OUT


def start_net_name(x):
    """die-level start-stage net name part of a region (== start_stage_emit.sv_name)"""
    return re.sub(r"\W", "_", x)


def start_pins(plan, ca):
    """START-TREE compose slice (DIE-HEAD-11): the dedicated start pins of a count-aligned table with start_ports.
    -> dict(ports={pid: dict(src, dst, src_part, dst_part)}, type_pins={type: {pin: dir}}, plan_ports=[real -> real],
            die_inputs=[real -> stage: top output rs_<region>], die_outputs=[stage -> real: top input pst_<region>]).
    A start port's real ends are its launch partition (src region origin) and capture partition (dst region origin); a
    virtual region ('st:' / regions[].virtual) is a die-level stage (start_stage_emit.py), never a partition."""
    parts = {p["name"]: p for p in plan["partitions"]}
    reg = ca["regions"]

    def real(x):
        if x not in reg:
            raise LandingError(f"start port end {x}: not a start-tree region")
        return not str(x).startswith("st:")
    ports, tp = {}, defaultdict(dict)
    plan_ports, die_in, die_out = [], [], []
    for pid, c in sorted(ca["start_ports"].items()):
        s_real, d_real = real(c["src"]), real(c["dst"])
        sp = (c.get("src_part") or c.get("launch_part")) if s_real else None
        dp = (c.get("dst_part") or c.get("capture_part")) if d_real else None
        for what, x, q in (("launch", c["src"], sp), ("capture", c["dst"], dp)):
            if q is not None and q not in parts:
                raise LandingError(f"start port {pid}: {what} partition {q} is not a plan partition")
            if (x == c["src"] and s_real or x == c["dst"] and d_real) and q is None:
                raise LandingError(f"start port {pid}: real region {x} has no {what} partition")
            org = reg[x].get("origin_part")
            if q is not None and org is not None and q != org:
                raise LandingError(f"start port {pid}: {what} partition {q} is not the origin {org} of {x}")
        ports[pid] = dict(src=c["src"], dst=c["dst"], src_part=sp, dst_part=dp)
        if sp:
            tp[parts[sp]["type"]][START_PIN_OUT] = "out"
        if dp:
            tp[parts[dp]["type"]][START_PIN_IN] = "in"
        if sp and dp:
            plan_ports.append(dict(port=pid, src_part=sp, dst_part=dp))
        elif sp:
            die_in.append(dict(port=pid, src_part=sp, net=f"rs_{start_net_name(c['src'])}", stage_region=c["dst"]))
        elif dp:
            die_out.append(dict(port=pid, dst_part=dp, net=f"pst_{start_net_name(c['dst'])}", stage_region=c["src"]))
    # a die-level stage reads one rs_<region> net per real parent region (fan-out inside the stage module)
    seen = {}
    for e in die_in:
        if seen.setdefault(e["net"], e["src_part"]) != e["src_part"]:
            raise LandingError(f"start net {e['net']}: two launch partitions")
    resets = []
    if ca.get("start_reset_wave"):
        resets = [dict(src_part=e["src_part"],region=e["net"][3:],net="rraw_"+e["net"][3:])
                  for e in sorted({e["net"]:e for e in die_in}.values(),key=lambda e:e["net"])]
        for e in resets:tp[parts[e["src_part"]]["type"]][RAW_RESET_PIN_OUT]="out"
    return dict(**(dict(reset_inputs=resets,reset_wave="bounded_synchronous_parent_relays") if ca.get("start_reset_wave") else {}),
                ports=ports, type_pins={k: dict(v) for k, v in sorted(tp.items())}, plan_ports=plan_ports,
                die_inputs=die_in, die_outputs=die_out, die_input_nets=sorted(seen),
                pins=dict(input=START_PIN_IN, output=START_PIN_OUT))


def requirements(plan, table):
    """Publish concrete type-mask/pin/latency work before changing a plan.

    Pin faces/windows are copied as placement references only. A scalar clock
    pin still needs a legal track and a status pin needs a destination; copying
    the data window does not constitute a physical placement approval.
    """
    parts = {p["name"]: p for p in plan["partitions"]}
    types = plan["partition_types"]
    ports = {p["id"]: p for p in plan["ports"]}
    masks = {pn: dict(inputs=set(), outputs=set()) for pn in parts}
    pin_refs, lanes = [], defaultdict(int)
    ca = table.get("count_aligned")
    for r in table["ports"]:
        p = ports[r["port"]]
        sp, sb, dp, db = p["src"]["part"], p["src"]["bus"], p["dst"]["part"], p["dst"]["bus"]
        if (sp, dp, int(p["width"])) != (r["src"], r["dst"], int(r["width"])):
            raise LandingError(f"stale clock landing endpoints/width on {r['port']}")
        masks[sp]["outputs"].add(sb)
        masks[dp]["inputs"].add(db)
        cyc = crossing_cycles(plan, ca, r["port"])
        lanes[r["lane"]] += cyc
        rca = ca_port(ca, r["port"])
        pin_refs.append(dict(port=r["port"], lane=r["lane"], src=sp, dst=dp,
                             src_bus=sb, dst_bus=db, width=p["width"],
                             required_src_pin=f"fclk_out_{sb}",
                             required_dst_pins=[f"fclk_in_{db}", f"landing_ready_{db}", f"landing_fault_{db}"]
                             + ([f"cland_fstart_in_{db}"] if rca else []),
                             **({"required_src_start_pin": f"cland_fstart_out_{sb}"} if rca else {}),
                             **({"form": "count_aligned" if rca else "ring"} if ca_mixed(ca) else {}),
                             extra_cycles=cyc))
        if not rca and legacy_input_freg(plan, parts[dp]["type"], db):
            status = 2 if (table.get("collector") or {}).get("monitor") in ("dataflow", "region") else 0
            pin_refs[-1].update(input_capture_cycles=1, input_capture_flops=int(p["width"]) + 1 + status)
        if output_qreg(plan, parts[dp]["type"], db):
            # CLAND-QREG-1: W output-stage flops (data only), +1 data cycle already in cyc (crossing_cycles)
            pin_refs[-1].update(output_qreg_cycles=1,
                                input_capture_flops=int(pin_refs[-1].get("input_capture_flops", 0)) + int(p["width"]))
    cohorts = defaultdict(dict)
    for pn, p in parts.items():
        mask = {k: sorted(v) for k, v in masks[pn].items()}
        key = json.dumps(mask, sort_keys=True)
        cohorts[p["type"]].setdefault(key, []).append(pn)
    groups = {}
    row_by_sink = {(r["dst"], r["dst_bus"]): r for r in pin_refs}
    for tn, cs in cohorts.items():
        groups[tn] = [dict(mask=json.loads(k), instances=ps,
                          proposed_type=tn if len(cs) == 1 else tn + "__cl" + hashlib.sha256(k.encode()).hexdigest()[:8])
                      for k, ps in sorted(cs.items())]
        for g in groups[tn]:
            rows = [row_by_sink[(g["instances"][0], b)] for b in g["mask"]["inputs"]]
            g["added_live_data_storage_flops"] = sum(5 * (int(r["width"]) + 1) + int(r.get("input_capture_flops", 0)) for r in rows)
            g["control_flops_upper_estimate"] = sum(73 + 4 * ((int(r["width"]) + 64) // 64) for r in rows)
            g["padded_data_storage_flops_upper_estimate"] = sum(5 * 64 * ((int(r["width"]) + 64) // 64) + int(r.get("input_capture_flops", 0)) for r in rows)
            g["clock_sink_addition_upper_estimate"] = g["added_live_data_storage_flops"] + g["control_flops_upper_estimate"]
            g["placement_required"] = [dict(bus=r["dst_bus"], ring_instance=f"u_cland_{r['dst_bus']}.u_ring",
                                            data_storage_flops=5 * (int(r["width"]) + 1),
                                            write_clock_pin=f"fclk_in_{r['dst_bus']}", read_clock="clk",
                                            window="received bus face; actual legal sites/tracks NOT assigned") for r in rows]
    return dict(schema="opentallas.clock_landing_requirements.v1", implemented=False,
                source_table_sha256=hashlib.sha256(json.dumps(table, sort_keys=True).encode()).hexdigest(),
                crossings=len(pin_refs),
                required_new_scalar_pins=len({(r["src"], r["src_bus"]) for r in pin_refs}) + 3 * len(pin_refs),
                added_live_data_storage_flops=sum(5 * (int(r["width"]) + 1) + int(r.get("input_capture_flops", 0)) for r in pin_refs),
                type_count_before=len(types), type_count_after=sum(map(len, groups.values())),
                split_types={tn: g for tn, g in groups.items() if len(g) > 1},
                cohorts=groups, ports=pin_refs, lane_added_cycles=dict(sorted(lanes.items())),
                nominal_added_cycles_per_crossing=("per landing: count_aligned or ring (CA-MIXED-1)" if ca_mixed(ca) else
                    "count_aligned (per crossing)" if ca else
                    "legacy per crossing: base3 + explicit input capture" if any(r.get("input_capture_cycles") for r in pin_refs) else 3),
                pending=["reserve forwarded-clock and observed status pin tracks", "split nonuniform landing masks",
                         "update lane/R8/calendar price", "emit actual landing RTL", "ring window STA and token pass"])



LOCAL_RESET_REACH_UM = 405.0


def tx_raw_stages(dist_um, reach_um):
    """C-TXRAW-REACH: relay stages a raw-reset run of dist_um needs so every hop is <= reach_um: ceil(d / reach) - 1, 0 in reach."""
    import math
    if dist_um <= reach_um:
        return 0
    return max(1, math.ceil(dist_um / reach_um - 1e-9) - 1)

_BOUND_RELAY_SITE = re.compile(r"\bot_dp_rrelay(?:_nl)?\s+\w+\s*\([^;]*?\.q\(\s*(rst_rl_\d+)\s*\)[^;]*\);[ \t]*//[^\n]*?"
                               r"depth\s+(\d+)\s+@\s+\(([-\d.]+),\s*([-\d.]+)\)")


def bound_relay_sites(rtl_text):
    """{rst_rl_<k>: (depth, (x_um, y_um))} of the generated relays in a bound body (reset_tree comments each 'depth D @ (x, y)')"""
    return {m.group(1): (int(m.group(2)), (float(m.group(3)), float(m.group(4)))) for m in _BOUND_RELAY_SITE.finditer(rtl_text)}


def pick_local_reset_raw(raw, xy, need_depth, relays, ported, reach_um):
    """-> (raw, was).  raw is kept when it is a relay of the regenerated set at need_depth, not ported, within reach_um of xy.
    It is re-picked (nearest such relay within reach_um, ties by name; was = the old name) when it is GONE from the set (a tap event
    renumbered the tree) or is a right-depth relay farther than reach_um.  A name that exists at the WRONG depth is kept: that is a
    plan error the caller fails closed on (release edge would move).  Nothing within reach: raw kept (caller / G0 R-REACH-5 judge).
    An empty relay set (a body without relay site comments) keeps raw."""
    if not relays:
        return raw, None
    dist = lambda q: abs(relays[q][1][0] - xy[0]) + abs(relays[q][1][1] - xy[1])   # noqa: E731
    here = isinstance(raw, str) and raw in relays
    if here and (relays[raw][0] != need_depth or raw in ported):
        return raw, None
    if here and dist(raw) <= reach_um:
        return raw, None
    cand = sorted((dist(q), q) for q, (d, _p) in relays.items() if d == need_depth and q not in ported)
    if cand and cand[0][0] <= reach_um:
        return cand[0][1], raw
    return raw, None


# RING-RSTFAN-1 (HEAD-CROSSING-1119, FABLE-PD-HEAD-2040 D3): the ring reset relay u_cland_rst_<bus> (cland_reset_<bus>) is
# also the raw reset of the count origin (and, through cland_start_raw, of the FSTART / START face flops) and of the
# dataflow monitor collects.  On HEAD hd_serdes (r8b a2 place) its Q drove 28 loads over 554.6 um (x 1470.7..1977.8): the
# ring band (x 1824.9..2030.1) and the origin at the cland_tstart_in pin / start_capture_um (1452, 77.7) with the FSTART
# face flop at its pin (1714, 2.7).  Rule: when the plan sites of those loads span more than RING_RESET_FAN_UM (bbox
# width + height, the REACH_UM of reach_rules / METHODOLOGY 12.1e), the far load groups take a kept same-D copy
# u_cland_rfan_<bus>_<k> (same D as u_cland_rst_<bus>: same parent, same depth, the SAME release edge; 0 cycles, +1 flop
# per far group).  Loads within reach: no copy, byte-identical RTL.
def _reset_cap():
    import sys as _s
    from pathlib import Path as _P
    _s.path.insert(0, str(_P(__file__).resolve().parent))
    import cbc_rules
    return cbc_rules.reset_hop_cap_um()


# CBC rule 4 (OWNER 11-20, CBC-ALL-0200): the ring reset fan reach is the reset hop cap (300 um), not the 405-um data reach
RING_RESET_FAN_UM = min(LOCAL_RESET_REACH_UM, _reset_cap())      # import-time snapshot for old callers


def ring_reset_fan_um():
    """FLOW-NOADV-R2 11-20: the ring reset fan reach AT CALL TIME (inside cbc_rules.bound_reset_hop_cap: the bound tree's cap)"""
    return min(LOCAL_RESET_REACH_UM, _reset_cap())


def _bbox_spread(pts):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return (max(xs) - min(xs)) + (max(ys) - min(ys)) if pts else 0.0


def reset_fan_clusters(home, groups, reach=None):
    """RING-RSTFAN-1 grouping.  home = [(x, y)] sites that stay on the original reset (ring band corners + the relay
    site), groups = [(name, [(x, y)])] movable load groups.  -> (spread of everything, [home group names],
    [(names, pts)] far clusters, each spread <= reach unless a single group alone is wider).  Deterministic: groups join
    home, else the first far cluster that stays within reach, else open a new one, nearest-to-home first."""
    reach = ring_reset_fan_um() if reach is None else reach
    every = list(home) + [p for _n, ps in groups for p in ps]
    before = _bbox_spread(every)
    if before <= reach + 1e-6:
        return before, [n for n, _ps in groups], []
    hx = (min(p[0] for p in home) + max(p[0] for p in home)) / 2
    hy = (min(p[1] for p in home) + max(p[1] for p in home)) / 2
    order = sorted(groups, key=lambda g: (min(abs(p[0] - hx) + abs(p[1] - hy) for p in g[1]), g[0]))
    hpts, hnames, far = list(home), [], []
    for n, ps in order:
        if _bbox_spread(hpts + list(ps)) <= reach + 1e-6:
            hpts += list(ps)
            hnames.append(n)
            continue
        for c in far:
            if _bbox_spread(c[1] + list(ps)) <= reach + 1e-6:
                c[0].append(n)
                c[1].extend(ps)
                break
        else:
            far.append(([n], list(ps)))
    return before, hnames, far


def plan_pin_xy(t, name):
    """plan site of a pin of type dict t: landing_contract / type pins xy_um, else the centre of a face bus window"""
    pins = list(((t.get("clock") or {}).get("landing_contract") or {}).get("pins", []) or []) + list(t.get("pins", []) or [])
    for p in pins:
        xy = p.get("xy_um")
        if p.get("name") == name and isinstance(xy, (list, tuple)) and len(xy) == 2:
            return (float(xy[0]), float(xy[1]))
    bus = next((b for b in t.get("buses", []) or [] if b.get("name") == name), None)
    if bus and bus.get("face") in ("E", "W", "N", "S") and bus.get("window_um") and t.get("outline_um"):
        tw, th = t["outline_um"]
        at, f = sum(bus["window_um"]) / 2, bus["face"]
        return (0.0 if f == "W" else float(tw), at) if f in "EW" else (at, 0.0 if f == "S" else float(th))
    return None


def plan_origin_xy(t, p_start=None):
    """where the count origin sits: its pinned home rect (landing_writer_start / landing_reader_start origin_rect_um,
    landing_origin_rect_um), else its p_start pin, else clock.start_capture_um (the cland_tstart_in pin site)"""
    ck = t.get("clock") or {}
    for rect in [(ck.get(k) or {}).get("origin_rect_um") for k in ("landing_writer_start", "landing_reader_start")] + [
            ck.get("landing_origin_rect_um")]:
        if isinstance(rect, (list, tuple)) and len(rect) == 4:
            return ((rect[0] + rect[2]) / 2, (rect[1] + rect[3]) / 2)
    xy = plan_pin_xy(t, p_start) if p_start else None
    if xy is not None:
        return xy
    sc = ck.get("start_capture_um")
    if p_start in (None, START_PIN_IN) and isinstance(sc, (list, tuple)) and len(sc) == 2:
        return (float(sc[0]), float(sc[1]))
    return None


def ring_reset_load_xy(t, inst, stmt=""):
    """plan site of a ring-reset load instance (RING-RSTFAN-1), None = unknown (stays on the original reset)"""
    if re.fullmatch(r"u_cland_(?:origin(?:_t\d+)?|root)", inst):
        m = re.search(r"\.p_start\(\s*(\w+)\s*\)", stmt)
        return plan_origin_xy(t, m.group(1) if m else None)
    m = re.fullmatch(r"u_cland_fstart_(\w+)", inst)
    if m:
        return plan_pin_xy(t, "cland_fstart_out_" + m.group(1))
    if inst == "u_cland_tstart_o":
        return plan_pin_xy(t, START_PIN_OUT)
    m = re.fullmatch(r"u_cland_up_(\w+)", inst)
    if m and m.group(1) != "observer":
        return plan_pin_xy(t, "cland_up_ready_" + m.group(1))
    return None


RING_LITE_KEYS = {"max_width", "monitors", "status_copy"}


def ring_lite_cfg(t, tn):
    """RING-LITE-1 (KV-RING2-LIGHT 11-18) type key clock.landing_ring_lite = {"max_width": W, "monitors": N}: narrow
    count-aligned rings of the type (bound ring width <= max_width, default 4) that land from the SAME source partition
    with the SAME K, depth and start depths on every instance of the type form a group; N rings per group (default 1)
    stay full and keep the group's lap / guard / ready / fault monitor, the others are built with LITE(1) = the data
    path only (rtl/common/ot_dp_clk_landing_ca.sv; same pins, same K, same q at every edge, 0 cycles).
    RING-LITE-2 (FABLE-KV-DIE 11-22): "status_copy": true also groups the rings of a type that carries
    landing_control_status_copy; a LITE ring has no status flags, so it is built WITHOUT CONTROL_STATUS_COPY while the
    group's full monitor ring(s) keep it (ring_lite_status_copy).  Absent / false: such a type gets no lite ring, as before.
    -> (max_width, monitors) or None (key absent: byte-identical output)."""
    cfg = t.get("clock", {}).get("landing_ring_lite")
    if cfg is None:
        return None
    if not isinstance(cfg, dict) or set(cfg) - RING_LITE_KEYS:
        raise LandingError(f"{tn}: landing_ring_lite must be a dict with keys {sorted(RING_LITE_KEYS)}")
    mw, mon = cfg.get("max_width", 4), cfg.get("monitors", 1)
    for name, v, lo, hi in (("max_width", mw, 1, 64), ("monitors", mon, 1, 1 << 20)):
        if isinstance(v, bool) or not isinstance(v, int) or not lo <= v <= hi:
            raise LandingError(f"{tn}: landing_ring_lite.{name} must be an integer in [{lo}, {hi}]")
    if not isinstance(cfg.get("status_copy", False), bool):
        raise LandingError(f"{tn}: landing_ring_lite.status_copy must be a boolean")
    return mw, mon


def ring_lite_status_copy(t):
    """RING-LITE-2: True when the type opts its status-copy rings into the lite grouping (see ring_lite_cfg)."""
    cfg = (t.get("clock") or {}).get("landing_ring_lite")
    return isinstance(cfg, dict) and cfg.get("status_copy") is True


def _natural(name):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", name)]


def mask_inputs(cmask):
    return sorted(cmask["inputs"])


class LandingError(ValueError):
    pass


class LandingErrors(LandingError):
    """BIND-ALL-ERRORS 11-23: every START stage / bus plan error of ONE type, collected by Landings.type_rtl when
    Landings.collect is on (strict / --all-gaps binds).  .errors = [dict(type, bus, side, stage, error)]."""

    def __init__(self, errors):
        self.errors = list(errors)
        super().__init__(f"{len(self.errors)} landing error(s): " + " | ".join(e["error"] for e in self.errors))


# count-aligned intra-region start relay: tx flop (origin partition) + rx flop (relay partition); must equal
# count_align_bind.RELAY_STAGES, which shifts the K of the relay partition's crossings by the same counts
RELAY_STAGES = 2
# Strap inputs the strap-form origin declares SCALAR (`input wire strap_ca_efall`, no [0:0]); every other strap is a
# vector.  gen_phys.strap_pin_sites names these pins without a bit index (FLOW-GEN-1 10-28, DIE-HEAD-9 bug 1).
SCALAR_STRAPS = frozenset({"strap_ca_efall", "strap_ca_root", "strap_ca_relay"})
DORMANT_PREFIX = "strap_ca_off_"   # == count_align_bind.DORMANT_PREFIX


def ca_cycles(ca, pid):
    """Added data cycles of one landed crossing: the proved old-ring +3, or (count-aligned form, MESO-INTEG-1) the
    plan's per-crossing schedule latency K + 1 + n_dst - n_src (count_align_bind.py)."""
    if not ca:
        return 3
    if not ca_port(ca, pid):
        return ring_cycles(ca, pid)
    c = ca["ports"].get(pid)
    if c is None:
        raise LandingError(f"count-aligned landing {pid}: no K/DEPTH/latency in the bind table")
    return int(c["sched_lat"])


MON_RELAY_RTL = [
    "(* keep_hierarchy *) module ot_die_mon_relay_fwd (",
    "    input wire clk, input wire ready_i, input wire fault_i, output wire ready_o, output wire fault_o, output wire clk_o);",
    "    // R-REACH-1 monitor relay on the bundle's own forwarded clock: falling-edge capture (half a cycle after the",
    "    // rising-edge launch it travelled with), rising-edge relaunch, clock passed on: the next hop sees the same",
    "    // launch form as at the source.  Status is level-sensitive: +1 cycle, no data cycle.",
    '    (* keep = "true" *) reg rf, ff, r, f;',
    "    always @(negedge clk) begin rf <= ready_i; ff <= fault_i; end",
    "    always @(posedge clk) begin r <= rf; f <= ff; end",
    "    assign ready_o = r; assign fault_o = f; assign clk_o = clk;",
    "endmodule",
    "(* keep_hierarchy *) module ot_die_mon_relay (",
    "    input wire clk, input wire ready_i, input wire fault_i, output wire ready_o, output wire fault_o);",
    "    // R-REACH-1 same-region monitor relay: one region-clock flop per status bit (level-sensitive, +1 cycle).",
    '    (* keep = "true" *) reg r, f;',
    "    always @(posedge clk) begin r <= ready_i; f <= fault_i; end",
    "    assign ready_o = r; assign fault_o = f;",
    "endmodule"]


def seam_clock_nets(collector, parts):
    """Instances whose forwarded monitor clock the top names (cland_clock_<pn>): every seam edge source, and every active
    instance of an up_seam type, which connects fclk_out_cland_up even where its own edge is same-region."""
    out = [e["src"] for e in collector["edges"] if e["seam"]]
    out += [pn for pn, p in parts.items() if pn not in out and (collector["parts"].get(pn) or {}).get("active")
            and collector["types"][p["type"]]["mask"].get("up_seam")]
    return out


RELAY_TX_PIN = "cland_rstart_out"


def _relay_tx_extra_stages(t):
    """RELAY-TX-STAGES (FABLE-FIX-QC 11-19): partition_types[t].landing_relay_tx_stages (count_align_bind.relay_tx_stages), 0 when absent"""
    import count_align_bind as CAB
    try:
        return CAB.relay_tx_stages(t)
    except CAB.BindError as ex:
        raise LandingError(str(ex)) from ex


def _relay_rx_extra_stages(t):
    """RELAY-RX-STAGES (FABLE-FIX-HEAD-LEP0N 11-22): partition_types[t].landing_relay_rx_stages, 0 when absent"""
    import count_align_bind as CAB
    try:
        return CAB.relay_rx_stages(t)
    except CAB.BindError as ex:
        raise LandingError(str(ex)) from ex


def relay_tx_extra(t):
    """[(pin, suffix)] of the EXTRA start-relay tx pins of an origin type: landing-contract out pins cland_rstart_out_<n>
    (type_split: relay pieces on both sides of the keep piece, one pin per side).  Each gets its own tx flop
    u_cland_rstart_tx_<n> with the same D (the origin start) as u_cland_rstart_tx, so a relay partition starts
    RELAY_STAGES counts after its origin whichever pin feeds it.  A type without such pins (every plan before
    FABLE-FIX-KV-PV-CUT 11-16) returns []: nothing changes."""
    pins = list(((t or {}).get("clock") or {}).get("landing_contract", {}).get("pins", [])) + list((t or {}).get("buses", []))
    found = sorted((int(m.group(1)), p["name"]) for p in pins
                   for m in [re.fullmatch(RELAY_TX_PIN + r"_(\d+)", str(p.get("name", "")))] if m and p.get("dir") == "out")
    return [(name, f"_{k}") for k, name in found]


def relay_tx_pins(plan):
    """{relay partition: the origin tx pin that feeds its cland_rstart_in} from the plan's cland_relay__<part> edges"""
    out = {}
    for e in list(plan.get("ports", [])) + list(plan.get("clock", {}).get("landing_network", {}).get("edges", [])):
        if str(e.get("id", "")).startswith("cland_relay__") and e["dst"]["bus"] == "cland_rstart_in":
            out[e["dst"]["part"]] = e["src"]["bus"]
    return out


def monitor_relays(plan):
    """{child partition: dict(form, relays)} of the collector monitor bundles cland_mon_{ready,fault[,clk]}__<child>
    that carry R-REACH-1 relays (reach_relay_plan); every edge of a bundle must name the same sites and form."""
    out = {}
    for e in plan.get("clock", {}).get("landing_network", {}).get("edges", []):
        m = re.fullmatch(r"cland_mon_(ready|fault|clk)__(.+)", e.get("id", ""))
        if not m or not e.get("relays"):
            continue
        rel = [(r["kind"], tuple(r["xy_um"])) for r in e["relays"]]
        got = out.setdefault(m.group(2), dict(form=rel[0][0], relays=e["relays"], sites=rel, kinds=set()))
        if got["sites"] != rel or len({k for k, _ in rel}) != 1:
            raise LandingError(f"monitor relays of {m.group(2)}: edges disagree on relay sites / form")
        got["kinds"].add(m.group(1))
    for pn, r in out.items():
        need = {"ready", "fault"} | ({"clk"} if r["form"] == "fwd_clock_relay" else set())
        if r["kinds"] != need:
            raise LandingError(f"monitor relays of {pn}: bundle relays {sorted(r['kinds'])}, need {sorted(need)}")
    return out


def ident(s):
    return re.sub(r"[^A-Za-z0-9_]", "_", s)


def bind_inst_id(s):
    """the instance name bind.emit_top writes for partition s (bind.sv_id: runs of '_' collapse, so a split piece
    s_7N_C__strip_S is instance s_7N_C_strip_S; FLOW-STRIPBODY-R2 11-22, the landing pass looked for s_7N_C__strip_S)"""
    s = re.sub(r"_+", "_", ident(s)).strip("_")
    return s if s and not s[0].isdigit() else "n" + s


# Same-region (non-seam) status inputs (DIE-S81-29, COORD DIE-S81-28-PARK (2)): every such pin bit loads ONLY the D of
# its own face capture flop ot_dp_landing_face (no reset term, so no gate between pin and D: face_guard 'unregistered'
# on the former AND2 of the reduction's synchronous reset).  +1 status cycle (boot-only training/status path,
# clock_landing_plan prices it in boot_transport_extra_cycles), 0 data cycles.  Types without such inputs are unchanged.
STATUS_FACE_CYCLES = 1


def status_face(logic, key, ready, fault, xy_um=None):
    """Append the two face flops of one same-region status pin pair; returns (ready_q, fault_q, instance records)."""
    k = ident(str(key))
    rq, fq = f"cland_dn_fq_ready_{k}", f"cland_dn_fq_fault_{k}"
    logic += [f"    wire {rq}, {fq};",
              f"    ot_dp_landing_face u_cland_face_ready_{k} (.clk(clk), .d({ready}), .q({rq}));",
              f"    ot_dp_landing_face u_cland_face_fault_{k} (.clk(clk), .d({fault}), .q({fq}));"]
    insts = [dict(name=f"u_cland_face_{kind}_{k}", module="ot_dp_landing_face", flops=1, pin=pin,
                  role="same-region status face capture", status_cycles_added=STATUS_FACE_CYCLES, data_cycles_added=0,
                  **({"xy_um": xy_um} if xy_um is not None else {}))
             for kind, pin in (("ready", ready), ("fault", fault))]
    return rq, fq, insts


# ROW-18 (QC glue, counted db 72c0145581d8): u_bound.u_cland_collect_rst_n_t17/ready_o -> u_sys_face.seq_cfg_image_ready__ot_q was
# 17 buffers over 1.9 mm (-377 ps).  Opt-in (plan/sidecar observer row key ready_relay: true, default OFF, then nothing changes): the
# registered root ready cland_up_ready passes ONE reset-less ot_dp_landing_face flop (same clk as the collector) before the observer
# AND.  D is the collector's own output, which the collector holds at 0 while rst_n is low (synchronous reset), so after >= 2 reset
# cycles with the clock running the relay q is 0 as well -- the same state a reset flop would give; the consumer
# (qfd_sys_face_lctx3_wrapped seq_cfg_image_ready__ot_q) is itself reset-less.  +1 status cycle, 0 data cycles.
OBSERVER_RELAY_INSTANCE = "u_cland_up_ready_rly"
OBSERVER_RELAY_NET = "cland_up_ready_rq"
OBSERVER_RELAY_CYCLES = 1


def observer_relay(spec):
    """None unless spec['ready_relay'] is True; else the relay instance record (validated, never guessed)."""
    if "ready_relay" not in spec and "ready_relay_xy_um" not in spec:return None
    flag=spec.get("ready_relay",False)
    if not isinstance(flag,bool):raise LandingError(f"clock landing observer: ready_relay must be a bool, got {flag!r}")
    xy=spec.get("ready_relay_xy_um")
    if xy is not None:
        if (not isinstance(xy,(list,tuple)) or len(xy)!=2 or
                any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) for x in xy)):
            raise LandingError(f"clock landing observer: ready_relay_xy_um must be [x, y] finite numbers, got {xy!r}")
        if not flag:raise LandingError("clock landing observer: ready_relay_xy_um given without ready_relay")
    if not flag:return None
    return dict(name=OBSERVER_RELAY_INSTANCE,module="ot_dp_landing_face",flops=1,net=OBSERVER_RELAY_NET,pin="cland_up_ready",
                role="observer ready relay (registered cland_up_ready before the observer AND)",
                status_cycles_added=OBSERVER_RELAY_CYCLES,data_cycles_added=0,
                **({"xy_um":[float(xy[0]),float(xy[1])]} if xy is not None else {}))


def _relay_source(spec):
    r=observer_relay(spec)
    return {} if r is None else dict(ready_relay=dict(r))


def gate_observer(body,spec):
    """Bind the two real one-bit mission/observation inputs, never new IO.  With spec ready_relay the ready term is the
    registered relay q (see observer_relay); without it the output is byte-identical to the unrelayed bind."""
    relay=observer_relay(spec)
    module=re.escape(spec["module"])
    pattern=re.compile(r"(?m)^\s*"+module+r"(?:\s*#\([^;]*?\))?\s+(\w+)\s*\(\n",re.S)
    matches=[m for m in pattern.finditer(body) if m.group(1).endswith(spec["instance_suffix"])]
    if len(matches)!=1:raise LandingError(f"clock landing observer: expected one {spec['module']}.{spec['instance_suffix']}, found{len(matches)}")
    m=matches[0];end=body.find("\n    );",m.end())
    if end<0:raise LandingError("clock landing observer: instance terminator not found")
    block=body[m.start():end]
    pre=""
    if relay:
        if re.search(r"\b"+relay["name"]+r"\b",body) or re.search(r"\b"+relay["net"]+r"\b",body):
            raise LandingError(f"clock landing observer: {relay['name']} / {relay['net']} already present")
        pre=(f"    wire {relay['net']};\n"
             f"    ot_dp_landing_face {relay['name']} (.clk(clk), .d(cland_up_ready), .q({relay['net']}));\n")
    for port,op,signal in ((spec["fault_port"],"|","cland_up_fault"),(spec["ready_port"],"&",relay["net"] if relay else "cland_up_ready")):
        hits=list(re.finditer(r"\."+re.escape(port)+r"\s*\(",block))
        if len(hits)!=1:raise LandingError(f"clock landing observer: expected one exact input {port}")
        start=hits[0].end();depth=1;i=start
        while i<len(block) and depth:
            depth+=(block[i]=="(")-(block[i]==")");i+=1
        if depth:raise LandingError(f"clock landing observer: unbalanced input {port}")
        old=block[start:i-1].strip()
        if not old:raise LandingError(f"clock landing observer: empty input {port}")
        block=block[:start]+f"(({old}) {op} {signal})"+block[i-1:]
    return body[:m.start()]+pre+block+body[end:]


def expand_station_types(binder,table):
    """Keep real native OUT stations enabled after phase/clock type splits.

    The compose tool explicitly records each current type's prelanding base.
    Phase type names preserve that original family as a complete prefix token.
    Native annotate still checks the actual source-station count against each
    lane's priced fixed_cycles; this does not exempt a station or add cycles.
    """
    selected=set(binder.ab.get("internal_stations_types",[]))
    if not selected:return
    lineage=table.get("collector",{}).get("types",{})
    out=set();represented=set()
    for tn in binder.types:
        base=lineage.get(tn,{}).get("base_type",tn)
        matches={s for s in selected if tn==s or base==s or base.startswith(s+"_")}
        if matches:out.add(tn);represented.update(matches)
    missing=selected-represented
    if missing:raise LandingError(f"clock landing native station families have no actual cohort: {sorted(missing)}")
    binder.ab["internal_stations_types"]=sorted(out)


def _ca_in(obj, pn):
    """CA-MIXED-1: count-aligned landed input buses of partition pn (all of them in the whole-network form)"""
    return obj.ca_ins[pn] if getattr(obj, "mixed", False) else set(obj.ins[pn])


def _ca_out(obj, pn):
    """CA-MIXED-1: output buses of pn that forward a count-aligned start (all landed outputs in the whole-network form)"""
    return obj.ca_outs[pn] if getattr(obj, "mixed", False) else set(obj.outs[pn])


def _cam(obj, tn):
    """CA-MIXED-1: the count-aligned subset {inputs, outputs} of type tn's landed buses; the whole-network form reads
    the type mask itself (by_type), so it is exactly the previous behaviour"""
    if getattr(obj, "mixed", False):
        return obj.ca_by_type.get(tn) or dict(inputs=(), outputs=())
    m = (getattr(obj, "by_type", None) or {}).get(tn) or {}
    return dict(inputs=tuple(m.get("inputs", ())), outputs=tuple(m.get("outputs", ())))


def drop_undriven_local_sources(sources, logic, extra=()):
    """C-LANDING-STATUS-UNDRIVEN: split collector local sources into (driven, stale).  A source is driven when the emitted
    type declares its status wire (`wire landing_ready_<b>` in the logic, or an `output wire` port): the ring of every
    landed input declares it.  A source whose bus is not a landed input of the type (compose sidecar older than the plan
    prune) declares nothing, so reading it would leave an undriven wire in the collector."""
    text = "\n".join(list(logic) + list(extra))
    keep, stale = [], []
    for src in sources:
        r = src.get("ready")
        if r and re.search(r"\bwire\b[^;\n]*\b" + re.escape(r) + r"\b", text) is None:
            stale.append(src.get("name"))
        else:
            keep.append(src)
    return keep, stale


def _append_ports(tn, head, extra):
    """Add port declarations to an ANSI module header.  The last port of `head` can carry an end-of-line comment: the
    comma goes before it, never inside it.  The result is checked: two declarations without a comma between them refuse."""
    if extra:
        lines = head.splitlines()
        code, sep, comment = lines[-1].partition("//")
        lines[-1] = code.rstrip() + "," + ((" //" + comment) if sep else "")
        head = "\n".join(lines) + "\n" + ",\n".join(extra)
    ports = re.sub(r"//[^\n]*|/\*.*?\*/", " ", head, flags=re.S)
    bad = re.search(r"\b(?:input|output|inout)\b[^,]*?\b(?:input|output|inout)\b", ports)
    if bad:
        raise LandingError(f"{tn}: emitted module header has two port declarations with no comma between them: "
                           f"{' '.join(bad.group(0).split())[:160]}")
    return head


class Landings:
    def __init__(self, plan, table, *, require_geometry=True, ca_variants=False, plan_path=None, collect=False):
        """BIND-ALL-ERRORS 11-24: _init; collect=True (strict / --all-gaps bind) lists every per-port / per-partition /
        per-type table error (one LandingErrors) instead of the first.  collect False: exactly _init."""
        self.collect = bool(collect)
        if not self.collect:
            return self._init(plan, table, require_geometry=require_geometry, ca_variants=ca_variants, plan_path=plan_path)
        self._type_errs = errs = []
        try:
            self._init(plan, table, require_geometry=require_geometry, ca_variants=ca_variants, plan_path=plan_path)
        except Exception as exc:
            if not errs and not isinstance(exc, ValueError):
                raise
            errs.extend(exc.errors if isinstance(exc, LandingErrors) else [dict(
                type=None, bus=None, side=None, stage=None,
                error=str(exc) if isinstance(exc, ValueError) else f"after {len(errs)} collected error(s), {type(exc).__name__}: {exc}")])
        finally:
            self._type_errs = None
        if errs:
            raise LandingErrors(errs)

    def _init(self, plan, table, *, require_geometry=True, ca_variants=False, plan_path=None):
        """ca_variants (MESO-STRAP-1, LEC only): count-aligned PARAMETER form without the TYPE_SPLIT stop, so
        type_rtl(..., inst=<partition>) can emit one copy's parameter wrapper (the LEC reference of a strap master)."""
        self.plan = plan
        self.plan_path = plan_path      # resolves plan-relative pin tables for tap_grid (added_taps -> reset_tree)
        self.ca_variants = ca_variants
        self.collector = table.get("collector")
        if self.collector is not None:
            # SIDECAR-COVERAGE (GEN-CLASS-1 11-12, DIE-S81-88 PSPLIT-SIDECAR-STALE): the sidecar is composed per plan
            # (clock_landing_plan.compose writes one collector.types row per partition type); a sidecar of another
            # plan (unsplit base vs psplit) lacks the split types and gen_rtl died on KeyError '<type>'.  Fail closed
            # here, before any RTL is written, with the class name and the missing types.
            ptypes = sorted({p["type"] for p in plan.get("partitions") or []})
            have = self.collector.get("types") or {}
            miss = [tn for tn in ptypes if tn not in have]
            if miss:
                raise LandingError(f"SIDECAR_STALE: clock-landing sidecar collector.types lacks {len(miss)} of "
                                   f"{len(ptypes)} plan partition types ({', '.join(miss[:6])}"
                                   f"{', ...' if len(miss) > 6 else ''}): the sidecar was composed for another plan; "
                                   f"pass the sidecar composed with this plan (--clock-landing)")
        # monitor="region" (opt-in, DIE-HEAD-3): the dataflow monitor plus same-region status links (registered ctl
        # pins on the region clock, no ring) from clock_landing_plan.compose(monitor="region").
        self.region_monitor = bool(self.collector) and self.collector.get("monitor", "reset") == "region"
        self.dataflow = bool(self.collector) and self.collector.get("monitor", "reset") in ("dataflow", "region")
        if self.dataflow:
            import landing_tie_children as LTC
            if any(LTC.seam_use_ports(t.get("clock", {}).get("landing_contract", {}).get("tieable_children"))
                   for t in plan["partition_types"].values()):
                raise LandingError("seam-child use straps require the registered reset-collector form")
        if self.collector and self.collector.get("monitor", "reset") not in ("reset", "dataflow", "region"):
            raise LandingError(f"clock landing: unknown monitor mode {self.collector.get('monitor')}")
        self.parts = {p["name"]: p for p in plan["partitions"]}
        self.types = plan["partition_types"]
        if self.collector and not self.dataflow:
            # C-COLLSRC-INDEX-DRIFT 11-29: the collector walks the plan tree (effective_tree), so a source whose sidecar
            # node is out of reach there takes the in-reach plan node (landing_collector.plan_keyed_sources); the bind,
            # gen_phys.install_collector_event and landing_place all read this one table
            import landing_collector as _LCK
            self.collector, self.collector_plankey = _LCK.plan_keyed_collector(plan, self.collector)
        else:
            self.collector_plankey = {}
        ports = {p["id"]: p for p in plan["ports"]}
        self.rows = []
        self.region = {}
        self.emitted_types = set()
        self.forwarded_clock_only_inputs = {}
        self.emitted_top = False
        self.reset_placements = {}
        self.local_reset_rederived = {}    # LOCAL-RESET-RAW-1: {type: [{name, was, raw}]} raw names re-picked on the regenerated relay set
        declared = table.get("part_region")   # DIE-S81-92 ca_region_table.py: declared regions, boxes may overlap
        for pn, p in self.parts.items():
            if declared is not None:
                if pn not in declared:
                    self._collect_err(None, None, None, None, LandingError(f"clock landing {pn}: not in the table part_region declaration"))   # BIND-ALL-ERRORS: table, collect
                    continue
                self.region[pn] = declared[pn]
                continue
            w, h = self.types[p["type"]]["outline_um"]
            x, y = p["origin_um"][0] + w / 2, p["origin_um"][1] + h / 2
            candidates = [r["tag"] for r in table["regions"]
                          if r["box_um"][0] <= x < r["box_um"][2]
                          and r["box_um"][1] <= y < r["box_um"][3]]
            if len(candidates) != 1:
                self._collect_err(None, None, None, None, LandingError(f"clock landing {pn}: expected one whole-partition region"))   # BIND-ALL-ERRORS: table, collect
                continue
            self.region[pn] = candidates[0]
        self.ins = defaultdict(dict)
        self.outs = defaultdict(set)
        self.ca = table.get("count_aligned")
        # QC-REGION-1 COUNT FRAME: a plan with clock.spine.feed prices count-aligned sched_lat in its wall-aligned
        # frame; the sidecar must carry the same frame (count_align_bind writes count_aligned.frame).  No feed and no
        # sidecar frame = legacy, nothing checked.
        self.frame = None
        if self.ca:
            import count_frame as CF
            try:
                self.frame = CF.load(plan, plan_path)
                CF.check_same(self.ca.get("frame"), self.frame, "clock-landing sidecar count_aligned")
            except CF.FrameError as ex:
                raise LandingError(str(ex)) from ex
        # CA-MIXED-1: count-aligned input / forwarded-start output buses per partition (== ins / outs without mixed)
        self.mixed = ca_mixed(self.ca)
        self.ca_ins = defaultdict(set)
        self.ca_outs = defaultdict(set)
        # MESO-STRAP-1 (OWNER 12.15a, opt-in: count_aligned.strap_form): K / PAD / EDGE_FALL / tree select / root become
        # strap_ca_* input pins of ONE design per type, tied at the parent to count_align_bind.strap_ties() values
        self.strap = None
        if self.ca and self.ca.get("strap_form"):
            import count_align_bind as CAB
            self.strap = CAB.strap_ties(self.ca, plan)
        # STREET-LEG: legs block -> street of landed lanes (no ring, 0 cycles), keyed by the ring crossing behind the street
        self.via, self.legs, self.leg_rows = {}, defaultdict(dict), []
        if self.ca:
            import count_align_bind as CAB
            self.via = CAB.street_legs(self.ca, plan, table["ports"])
        leg_of = {v["leg"]: v for v in self.via.values()}
        # START-TREE compose slice (opt-in: count_aligned.start_ports): dedicated start pins, see _start_pins()
        self.tstart = self._start_pins(plan) if self.ca and self.ca.get("start_ports") else None
        seen = set()
        for r in table["ports"]:
            pid = r["port"]
            if pid in seen:
                self._collect_err(None, None, None, None, LandingError(f"duplicate clock landing port {pid}"))   # BIND-ALL-ERRORS: table, collect
                continue
            seen.add(pid)
            if pid not in ports:
                self._collect_err(None, None, None, None, LandingError(f"clock landing has no physical plan port {pid}"))   # BIND-ALL-ERRORS: table, collect
                continue
            p = ports[pid]
            if p.get("kind", "data") not in ("data", "ctl"):
                self._collect_err(None, None, None, None, LandingError(f"clock landing {pid}: reset/clock needs its own contract"))   # BIND-ALL-ERRORS: table, collect
                continue
            sp, sb = p["src"]["part"], p["src"]["bus"]
            dp, db = p["dst"]["part"], p["dst"]["bus"]
            if (sp, dp, int(p["width"])) != (r["src"], r["dst"], int(r["width"])):
                self._collect_err(None, None, None, None, LandingError(f"stale clock landing endpoints/width on {pid}"))   # BIND-ALL-ERRORS: table, collect
                continue
            if r["src_region"] == r["dst_region"]:
                self._collect_err(None, None, None, None, LandingError(f"clock landing {pid} stays in one region"))   # BIND-ALL-ERRORS: table, collect
                continue
            for part, region in ((sp, r["src_region"]), (dp, r["dst_region"])):
                if part not in self.parts:
                    self._collect_err(None, None, None, None, LandingError(f"clock landing {pid}: non-partition endpoint {part}"))   # BIND-ALL-ERRORS: table, collect
                    continue
                if part in self.region and self.region[part] != region:
                    self._collect_err(None, None, None, None, LandingError(f"clock landing region conflict for {part}"))   # BIND-ALL-ERRORS: table, collect
                    continue
                self.region[part] = region
            if pid in leg_of:
                # the block forwards clock and start as for any landing; the street registers the data on its own clock
                row = dict(r, src_bus=sb, dst_bus=db, added_cycles=0)
                self.leg_rows.append(row)
                self.legs[dp][db] = leg_of[pid]
                self.outs[sp].add(sb)
                self.ca_outs[sp].add(sb)
                continue
            if db in self.ins[dp]:
                self._collect_err(None, None, None, None, LandingError(f"two clock landings drive {dp}.{db}"))   # BIND-ALL-ERRORS: table, collect
                continue
            # The ring form is a per-row choice (MESO-COUNT-1 may swap in a count-aligned variant): a sidecar row may name
            # ring_module + ring_params (+ ring_ports for extra receiver pins); the default is today's ring.
            rmod = r.get("ring_module", "ot_dp_clk_landing")
            if not re.fullmatch(r"ot_dp_clk_landing\w*", rmod):
                self._collect_err(None, None, None, None, LandingError(f"clock landing {pid}: ring_module {rmod} is not an ot_dp_clk_landing variant"))   # BIND-ALL-ERRORS: table, collect
                continue
            rpar, rports = dict(r.get("ring_params", {})), dict(r.get("ring_ports", {}))
            for k, v in list(rpar.items()) + list(rports.items()):
                if not re.fullmatch(r"[A-Za-z_]\w*", str(k)) or not re.fullmatch(r"[\w'\[\]:]+", str(v)):
                    self._collect_err(None, None, None, None, LandingError(f"clock landing {pid}: bad ring_params/ring_ports entry {k}={v}"))   # BIND-ALL-ERRORS: table, collect
                    continue
            if {"W", "fclk", "clk", "rst_n", "d", "q", "ready", "fault"} & (set(rpar) | set(rports)):
                self._collect_err(None, None, None, None, LandingError(f"clock landing {pid}: ring_params/ring_ports may not override the bound ring pins or W"))   # BIND-ALL-ERRORS: table, collect
                continue
            rca = ca_port(self.ca, pid)     # CA-MIXED-1: per-landing form (whole network without count_aligned.mixed)
            capture = legacy_input_freg(plan, self.parts[dp]["type"], db)
            if capture and (rca or rmod != "ot_dp_clk_landing"):
                self._collect_err(None, None, None, None, LandingError(f"{pid}: input FREG requires the legacy ring, not a count-aligned variant"))   # BIND-ALL-ERRORS: table, collect
                continue
            if rmod == "ot_dp_clk_landing" and "FREG" in rpar and int(rpar["FREG"]) != int(capture):
                self._collect_err(None, None, None, None, LandingError(f"{pid}: legacy FREG parameter must match its explicit plan selection"))   # BIND-ALL-ERRORS: table, collect
                continue
            if capture:
                rpar["FREG"] = 1
            qreg = output_qreg(plan, self.parts[dp]["type"], db)   # CLAND-QREG-1: +1 data cycle on q
            if "QREG" in rpar and int(rpar["QREG"]) != int(qreg):
                self._collect_err(None, None, None, None, LandingError(f"{pid}: ring QREG parameter must match its explicit plan selection"))   # BIND-ALL-ERRORS: table, collect
                continue
            if qreg and not rca:
                rpar["QREG"] = 1
            cycles = (ring_cycles(self.ca, pid) if self.ca and not rca else 3) + int(capture) + int(qreg)
            # QC-PLAN-R3 11-19: the legacy ring price (3 + FREG + QREG) applies to legacy landings only; a count-aligned
            # landing is priced by its sidecar sched_lat below (QC N46R fall-aware re-plan: QREG port at sched_lat 3 was
            # refused as must be 4 although the CA branch then sets added_cycles = sched_lat).
            if not rca and (capture or qreg) and int(r.get("added_cycles", cycles)) != cycles:
                self._collect_err(None, None, None, None, LandingError(f"{pid}: legacy landing added_cycles must be {cycles}"))   # BIND-ALL-ERRORS: table, collect
                continue
            row = dict(r, src_bus=sb, dst_bus=db, added_cycles=cycles,
                       module=rmod, ring_params=rpar, ring_ports=rports,
                       ring_depth=int(rpar.get("DEPTH", 4)), ring_offset=int(rpar.get("K", 2)),
                       ring_read_registered=True)
            if self.mixed:
                row["landing_form"] = "count_aligned" if rca else "ring"
            if rca:
                if "ring_module" in r or "ring_params" in r or "ring_ports" in r:
                    self._collect_err(None, None, None, None, LandingError(f"clock landing {pid}: per-row ring_module/params/ports and the table "
                                       "count_aligned form are exclusive"))   # BIND-ALL-ERRORS: table, collect
                    continue
                c = self.ca["ports"].get(pid)
                if c is None:
                    self._collect_err(None, None, None, None, LandingError(f"count-aligned landing {pid}: no K/DEPTH/latency in the bind table"))   # BIND-ALL-ERRORS: table, collect
                    continue
                if int(c["depth"]) not in (4, 8, 16):
                    self._collect_err(None, None, None, None, LandingError(f"count-aligned landing {pid}: DEPTH {c['depth']} not 4/8/16"))   # BIND-ALL-ERRORS: table, collect
                    continue
                import count_align_bind as CAB
                reader_depth = CAB.reader_start_depth(plan, self.parts[dp]["type"], strap=self.strap)
                v = self.via.get(pid)
                writer_depth = (CAB.writer_start_depth(plan, self.parts[v["src"]]["type"], v["src_bus"]) + v["stages"] if v else
                                CAB.writer_start_depth(plan, self.parts[sp]["type"], sb))
                check_ca_freg_declared(plan, self.parts[dp]["type"], db, c, pid)   # FREG-DECL-1
                if bool(qreg) != bool(c.get("output_qreg")):
                    self._collect_err(None, None, None, None, LandingError(f"count-aligned landing {pid}: plan landing_output_qreg and the bind sidecar "
                                       "output_qreg disagree (the event must raise sched_lat and K by 1 and mark the port)"))   # BIND-ALL-ERRORS: table, collect
                    continue
                # HEAD-CROSSING-1119: only a QREG row's price is checked (it replaces the legacy 3+QREG check above).
                # Other count-aligned rows keep the earlier rule: sched_lat is the price and overrides a stale sidecar
                # ports[].added_cycles (s81_head NF15: 81 of 427 CA rows differ; the unguarded check failed every HEAD
                # kit_rtl bootstrap GEN from 11-19 on chE0_o0__0).
                if qreg and "added_cycles" in r and int(r["added_cycles"]) != int(c["sched_lat"]):
                    self._collect_err(None, None, None, None, LandingError(f"count-aligned landing {pid}: row added_cycles {r['added_cycles']} != bind sidecar "
                                       f"sched_lat {c['sched_lat']}"))   # BIND-ALL-ERRORS: table, collect
                    continue
                row.update(added_cycles=int(c["sched_lat"]), module="ot_dp_clk_landing_cas" if self.strap else
                           "ot_dp_clk_landing_ca", ring_depth=int(c["depth"]),
                           ring_offset=None, ring_k=int(c["K"]) - reader_depth + writer_depth - int(qreg),
                           start_tree_port=bool(c["tree"]))
                if reader_depth:
                    row.update(reader_start_depth=reader_depth, logical_ring_k=int(c["K"]),
                               boot_extra_cycles=reader_depth, steady_data_cycles_added=0)
                if writer_depth:
                    row.update(writer_start_depth=writer_depth, logical_ring_k=int(c["K"]),
                               boot_extra_cycles=reader_depth + writer_depth, steady_data_cycles_added=0)
            if capture:
                row["input_capture_cycles"] = 1
            if qreg:
                row["output_qreg_cycles"] = 1
            self.rows.append(row)
            self.ins[dp][db] = row
            self.outs[sp].add(sb)
            if rca:
                self.ca_ins[dp].add(db)
                self.ca_outs[sp].add(sb)
        if self.mixed:
            stale = sorted(set(self.ca["ports"]) - seen)
            if stale:
                raise LandingError(f"mixed count-aligned table: {len(stale)} bind crossings are not landed rows: {stale[:3]}")
        # All copies of a type must expose identical hardware. Re-plan a type
        # split rather than changing only the first bound replica's wrapper.
        masks = defaultdict(dict)
        self._dormant_fill()
        for pn, p in self.parts.items():
            ins = dict(self.ins[pn]); ins.update({b: self.type_row[p["type"]][b] for b in self.dormant_ins[pn]})
            form = tuple((b, r["module"], tuple(sorted(r["ring_params"].items())), tuple(sorted(r["ring_ports"].items())))
                         for b, r in sorted(ins.items()))
            # CA-MIXED-1: which output buses forward a start (cland_fstart_out) is part of the type's hardware too
            outs = set(self.outs[pn]) | self.dormant_outs[pn]
            mask = (tuple(sorted(ins)), tuple(sorted(outs)), form,
                    tuple(sorted(set(self.ca_outs[pn]) | (self.dormant_outs[pn] & self.type_ca_outs[p["type"]]))),
                    tuple(sorted((b, v["slot"], v["stages"]) for b, v in self.legs[pn].items())))
            masks[p["type"]].setdefault(mask, []).append(pn)
        bad = {tn: list(ms.values()) for tn, ms in masks.items() if len(ms) > 1}
        if bad:
            raise LandingError(f"clock landing TYPE_SPLIT required: {bad}")
        self.intra_in, self.intra_out, self.intra_links = defaultdict(set), defaultdict(set), []
        if self.region_monitor:
            self._region_links(ports)
        self.ca_type = self._count_aligned_types() if self.ca else {}
        self.by_type = {}
        self.ca_by_type = {}
        self.legs_by_type = {}
        for tn, ms in masks.items():
            mask = next(iter(ms))
            if mask[4]:
                q = ms[mask][0]
                if set(mask[1]) - {v["out_bus"] for v in self.legs[q].values()} or mask[0]:
                    raise LandingError(f"clock landing {tn}: a street type forwards the landed lanes of its legs only")
                self.legs_by_type[tn] = [self.legs[q][b] for b, _s, _n in mask[4]]
            self.by_type[tn] = dict(inputs=mask[0], outputs=mask[1])
            pn0 = ms[mask][0]
            self.ca_by_type[tn] = dict(inputs=tuple(sorted(set(self.ca_ins[pn0]) | self.dormant_ins[pn0])), outputs=mask[3])
            if not require_geometry:
                continue
            declared = {b["name"]: b for b in self.types[tn].get("buses", [])}
            contract=self.types[tn].get("clock",{}).get("landing_contract",{})
            for pin in contract.get("pins",[]):
                declared[pin["name"]]=dict(pin,width=1,face="interior",window_um=[0,1],layers=[pin["layer"]])
            required = {f"fclk_out_{b}": "out" for b in mask[1]}
            if self.ca:
                cm = _cam(self, tn)
                required.update({f"cland_fstart_out_{b}": "out" for b in cm["outputs"]})
                required.update({f"cland_fstart_in_{b}": "in" for b in cm["inputs"]})
                cat = self.ca_type.get(tn)
                if self.tstart:
                    required.update({pin: d for pin, d in self.tstart["type_pins"].get(tn, {}).items()})
                if cat and cat["relay_tx"]:
                    required["cland_rstart_out"] = "out"
                if cat and cat["role"][0] in ("relay", "rolestrap"):
                    required["cland_rstart_in"] = "in"
                if cat and cat.get("straps"):
                    # strap pins: types[].count_straps of the declared width (like id_straps: no plan bus; the parent
                    # ties each bit with its own TIEHI/TIELO next to the pin)
                    cs = {x["name"]: int(x["width"]) for x in self.types[tn].get("count_straps", [])}
                    for sp, w in cat["straps"].items():
                        if cs.get(sp) != int(w):
                            self._collect_err(None, None, None, None, LandingError(f"clock landing {tn}: declare count strap {sp}[{w}] in types[].count_straps"))   # BIND-ALL-ERRORS: table, collect
                            continue
                        if sp in declared:
                            self._collect_err(None, None, None, None, LandingError(f"clock landing {tn}.{sp}: a count strap is not a plan bus (types[].count_straps)"))   # BIND-ALL-ERRORS: table, collect
                            continue
            for b, _s, _n in mask[4]:
                required.update({f"fclk_in_{b}": "in", f"cland_fstart_in_{b}": "in"})
            for b in mask[0]:
                required.update({f"fclk_in_{b}": "in"})
                if not self.collector:
                    required.update({f"landing_ready_{b}": "out", f"landing_fault_{b}": "out"})
            if self.dataflow:
                # monitor="dataflow" (FALLBACK-HEAD-2, opt-in): status rides each landed data crossing; every
                # pin is named by its DATA bus, so all instances of a type expose identical ports.
                info=self.collector["types"][tn]
                if sorted(info["mask"]["inputs"])!=sorted(mask[0]) or sorted(info["mask"]["outputs"])!=sorted(mask[1]):
                    self._collect_err(None, None, None, None, LandingError(f"clock landing {tn}: dataflow monitor mask differs from the landed buses"))   # BIND-ALL-ERRORS: table, collect
                    continue
                for b in mask[1]:
                    required.update({f"cland_up_ready_{b}":"out",f"cland_up_fault_{b}":"out"})
                for b in mask[0]:
                    required.update({f"cland_dn_ready_{b}":"in",f"cland_dn_fault_{b}":"in"})
                tb=info["mask"].get("tree_bus")
                tree_outs=set(mask[1])
                if self.region_monitor:
                    ii,io=self._region_type_mask(tn,info,ms)
                    for b in ii:required.update({f"cland_dn_ready_{b}":"in",f"cland_dn_fault_{b}":"in"})
                    for b in io:required.update({f"cland_up_ready_{b}":"out",f"cland_up_fault_{b}":"out"})
                    tree_outs|=set(io)
                if (tb is None)!=bool(info["mask"].get("observer")) or (tb is not None and tb not in tree_outs):
                    self._collect_err(None, None, None, None, LandingError(f"clock landing {tn}: dataflow tree bus {tb} is not one of its landed outputs"))   # BIND-ALL-ERRORS: table, collect
                    continue
                if not mask[0] and not self.region_monitor:
                    self._collect_err(None, None, None, None, LandingError(f"clock landing {tn}: dataflow monitor needs a landed input (ring reset)"))   # BIND-ALL-ERRORS: table, collect
                    continue
            elif self.collector:
                info=self.collector["types"][tn]
                if info["mask"]["active"]:
                    if not info["mask"].get("observer"):
                        required.update(cland_up_ready="out",cland_up_fault="out")
                    if info["mask"]["up_seam"]:required["fclk_out_cland_up"]="out"
                    import landing_tie_children as LTC
                    lc = self.types[tn].get("clock", {}).get("landing_contract", {})
                    use_ports = LTC.seam_use_ports(lc.get("tieable_children"))
                    for c in info["children"]:
                        required[c["ready"]]="in";required[c["fault"]]="in"
                        if c["seam"]:required[f"fclk_in_cland_dn_{c['index']}"]="in"
                        if c["index"] in use_ports:
                            if not c["seam"]:
                                self._collect_err(None, None, None, None, LandingError(f"{tn}: use strap on non-seam monitor child {c['index']}"))   # BIND-ALL-ERRORS: table, collect
                                continue
                            required[use_ports[c["index"]]] = "in"
                    if use_ports.keys() - {c["index"] for c in info["children"]}:
                        self._collect_err(None, None, None, None, LandingError(f"{tn}: use strap without a collector child"))   # BIND-ALL-ERRORS: table, collect
                        continue
            for name, direction in required.items():
                b = declared.get(name)
                if not b or b.get("dir") != direction or int(b.get("width", 0)) != 1:
                    self._collect_err(None, None, None, None, LandingError(f"clock landing {tn}: declare placed scalar {direction} pin {name}"))   # BIND-ALL-ERRORS: table, collect
                    continue
                if not all(k in b for k in ("face", "window_um", "layers")):
                    self._collect_err(None, None, None, None, LandingError(f"clock landing {tn}.{name}: missing physical pin geometry"))   # BIND-ALL-ERRORS: table, collect
                    continue

    def _dormant_fill(self):
        """UNIFY-TOOLS-R3 DORMANT: per copy, the landed buses of its type it leaves SPARE (partitions[].spare_ends) in
        the count-aligned strap form: dormant_ins (receiver ring present, strap_ca_off_<b> = 1, fclk / fstart tied 0 at
        the parent) and dormant_outs (forwarded clock / start outputs present, left open).  type_row[tn][b]: one landed
        row per type bus (ring module / params are type hardware, identical on every copy that lands it)."""
        import count_align_bind as CAB
        self.type_row, type_outs, self.type_ca_outs = defaultdict(dict), defaultdict(set), defaultdict(set)
        for pn, p in self.parts.items():
            for b, r in sorted(self.ins[pn].items()):
                self.type_row[p["type"]].setdefault(b, r)
            type_outs[p["type"]] |= set(self.outs[pn])
            self.type_ca_outs[p["type"]] |= set(self.ca_outs[pn])
        self.dormant_ins, self.dormant_outs = defaultdict(set), defaultdict(set)
        if not (self.ca and self.ca.get("strap_form")):
            return
        for pn, p in self.parts.items():
            sp_in = CAB.dormant_ends(self.plan, p)
            sp_out = {b[:-2] + "_o" for b in sp_in}
            self.dormant_ins[pn] = {b for b in self.type_row[p["type"]] if b not in self.ins[pn] and b in sp_in}
            self.dormant_outs[pn] = {b for b in type_outs[p["type"]] if b not in self.outs[pn] and b in sp_out}

    def _region_links(self, ports):
        """monitor="region": the composed plan's same-region status ports cland_mon_{ready,fault}__<pid> whose pid is a
        plan port that is NOT a landed row (both ends in one clock region).  Fails closed on a half pair, a landed pid,
        a region-crossing pid or a pin name that does not follow the data bus."""
        rows = {r["port"] for r in self.rows}
        seen = defaultdict(set)
        # compose moves its cland_* pins to clock.landing_network.edges (infra edges); a hand plan may keep them as ports
        for p in list(self.plan["ports"]) + list(self.plan.get("clock", {}).get("landing_network", {}).get("edges", [])):
            m = re.fullmatch(r"cland_mon_(ready|fault)__(.+)", p["id"])
            if not m or m.group(2) in rows:
                continue
            kind, pid = m.groups()
            d = ports.get(pid)
            if d is None:
                raise LandingError(f"clock landing region monitor: {p['id']} names no plan port {pid}")
            sp, sb, dp, db = d["src"]["part"], d["src"]["bus"], d["dst"]["part"], d["dst"]["bus"]
            if (p["src"]["part"], p["src"]["bus"], p["dst"]["part"], p["dst"]["bus"]) != (sp, f"cland_up_{kind}_{sb}", dp, f"cland_dn_{kind}_{db}"):
                raise LandingError(f"clock landing region monitor: {p['id']} pins do not follow data port {pid}")
            if int(p.get("width", 1)) != 1:
                raise LandingError(f"clock landing region monitor: {p['id']} is not scalar")
            if sp not in self.parts or dp not in self.parts or self.region.get(sp) != self.region.get(dp):
                raise LandingError(f"clock landing region monitor: {pid} is not a same-region partition link")
            if db in self.ins[dp]:
                raise LandingError(f"clock landing region monitor: {dp}.{db} is both landed and same-region")
            seen[(pid, sp, sb, dp, db)].add(kind)
        for key, kinds in sorted(seen.items()):
            if kinds != {"ready", "fault"}:
                raise LandingError(f"clock landing region monitor: {key[0]} lacks a ready/fault pair")
            pid, sp, sb, dp, db = key
            self.intra_links.append(key)
            self.intra_out[sp].add(sb)
            self.intra_in[dp].add(db)

    def _region_type_mask(self, tn, info, ms):
        """Same-region monitor pins of type tn: identical on every instance and equal to the sidecar mask."""
        ii, io = info["mask"].get("intra_inputs", []), info["mask"].get("intra_outputs", [])
        for names in ms.values():
            for pn in names:
                got_i, got_o = sorted(self.intra_in[pn]), sorted(self.intra_out[pn] - self.outs[pn])
                if got_i != sorted(ii) or got_o != sorted(b for b in io if b not in self.outs[pn]):
                    raise LandingError(f"clock landing {tn}: region monitor pins of {pn} {got_i}/{got_o} differ from the sidecar {ii}/{io}")
        return sorted(ii), sorted(b for b in io if b not in set(next(iter(ms))[1]))

    def _region_reset(self, tn, key, body, logic, xy):
        """Raw (pre-START) reset for a region-monitor type WITHOUT a landed input: the nearest tap's timed wavefront
        relay copied at the same parent/depth (as the ring resets), or the delivered rst_n of a hard wrapper."""
        info = self.collector["types"][key]
        if (info.get("tree") or {}).get("hard"):
            if not re.search(r"\bwire rst_n = arst_n;", body):
                raise LandingError(f"{tn}: hard wrapper delivered reset rst_n not found (region monitor)")
            # AUTOBUILD-PIPE-5 10-31: one local pin register on clk (HARD_DEPTH = 1), never the raw arst_n port
            logic += ["    wire cland_reset_monitor;",
                      "    ot_dp_rrelay u_cland_rst_monitor (.clk(clk), .d(rst_n), .q(cland_reset_monitor));"]
            return "cland_reset_monitor", dict(net="cland_reset_monitor", xy_um=xy, copied_raw_parent="arst_n (delivered)",
                                               extra_control_flops=1, hard_wrapper=True)
        taps = ring_taps(self.plan, key)
        tap = min(range(len(taps)), key=lambda i: abs(taps[i][0]-xy[0]) + abs(taps[i][1]-xy[1])) if taps else 0
        reset = f"rst_n_t{tap}"
        relay = re.search(r"ot_dp_(?:r(gate|relay)(?:_nl)?|head_raw_export_pair)\s+\w+\s*\([^;]*?\.d\(([^)]+)\)[^;]*?\.q\(" + reset +
                          r"\)(?:,\s*\.export_q\(\w+\))?\);", body)
        if relay is None:
            raise LandingError(f"{tn}: timed local wavefront reset relay {reset} not found (region monitor)")
        if relay.group(1) == "gate":
            reset = "cland_reset_monitor"
            logic += [f"    wire {reset};", f"    ot_dp_rrelay u_cland_rst_monitor (.clk(clk), .d({relay.group(2)}), .q({reset}));"]
        return reset, dict(net=reset, xy_um=list(taps[tap]) if taps else xy, copied_raw_parent=relay.group(2),
                           extra_control_flops=int(relay.group(1) == "gate"), must_be_ready_before_start=True)
    def _role_strap(self, tn):
        """UNIFY-TOOLS ROLE-STRAP (strap form only): partition_types[tn].landing_role_strap"""
        v = (getattr(self, "types", {}).get(tn) or {}).get("landing_role_strap", False)
        if not isinstance(v, bool):
            raise LandingError(f"{tn}: landing_role_strap must be a boolean")
        if v and not self.strap:
            raise LandingError(f"{tn}: landing_role_strap needs the count-strap form")
        return v

    def _count_aligned_types(self, raise_split=True):
        """Count-aligned form (opt-in): one count origin per region; every copy of a type gets identical ring parameters
        and origin role, else TYPE_SPLIT.  Without a bind "parts" block (MESO-INTEG-1) a region must hold one landed
        partition.  With it (DIE-KV-3/CAORIGIN, COORD 21:14 ASK 3) the region's origin partition hosts the origin and a
        tx relay flop driving cland_rstart_out; every other landed partition of the region is a relay: rx flop on
        cland_rstart_in = its start (count_align_bind RELAY_STAGES = 2 = tx + rx)."""
        ca = self.ca
        regs = defaultdict(list)
        frames = ca.get("frame_clock_regions")
        if frames is not None:
            # Optional independent count origins on one physical clock group.
            # Physical clocks, masks and same-region data/status links continue
            # to use self.region; only START origin/count-frame grouping changes.
            if not ca.get("parts"):
                raise LandingError("count frame clock map requires explicit partition roles")
            for pn, pi in ca["parts"].items():
                if pn in self.parts and frames.get(pi["region"]) != self.region[pn]:
                    raise LandingError(f"count frame clock mismatch for {pn}")
        import count_align_bind as CAB
        active = {pn for pn in self.parts if (_ca_in(self, pn) or _ca_out(self, pn)) and not self.legs.get(pn)}
        active.update(CAB.seam_relay_parts(ca, self.plan, active))
        for pn in self.parts:
            # Ring-only partitions stay outside the count frame. A physical
            # split START receiver inherits its origin even without a data ring.
            if pn in active:
                frame = ca["parts"][pn]["region"] if frames is not None else self.region[pn]
                regs[frame].append(pn)
        cparts = ca.get("parts")
        multi = {r: ps for r, ps in regs.items() if len(ps) > 1}
        if multi and cparts is None:
            raise LandingError("count-aligned landing needs one partition per region (intra-region start distribution "
                               f"is not built): {dict(list(multi.items())[:3])}")
        ports = {r["port"]: r for r in self.rows}
        out, per_type = {}, defaultdict(dict)
        self.ca_part_role = {}
        self.ca_part_cat = {}
        for reg, ps in sorted(regs.items()):
            rg = ca["regions"].get(reg)
            if rg is None:
                raise LandingError(f"count-aligned landing: region {reg} ({ps[0]}) not in the start tree")
            if cparts is None:
                org = ps[0]
            else:
                org = rg.get("origin_part")
                bad = [q for q in ps if q not in cparts or cparts[q]["region"] != reg]
                if bad or org not in ps or cparts[org]["role"] != "origin":
                    raise LandingError(f"count-aligned landing: region {reg} partitions {sorted(ps)} do not match the bind "
                                       f"roles (origin {org}, unknown {bad})")
                if sorted(q for q in ps if cparts[q]["role"] == "origin") != [org]:
                    raise LandingError(f"count-aligned landing: region {reg} needs exactly one origin partition")
            for pn in ps:
                if pn != org:
                    c = cparts[pn]
                    # RELAY-TX-STAGES: the origin TYPE's declared extra tx stages (count_align_bind.relay_tx_stages; absent = 0)
                    rst_n = RELAY_STAGES + _relay_tx_extra_stages(getattr(self, "types", {}).get(self.parts[org]["type"]))
                    rst_n += _relay_rx_extra_stages(getattr(self, "types", {}).get(self.parts[pn]["type"]))   # RELAY-RX-STAGES
                    if c["role"] != "relay" or c["src"] != org or int(c["stages"]) != rst_n:
                        raise LandingError(f"count-aligned landing: {pn} relay role {c} != relay({org}, {rst_n})")
                    role = ("relay", org, rst_n)
                elif rg["parent"] is None:
                    role = ("root", self._root_settle(ca))
                elif self.tstart and rg["tree_port"] in self.tstart["ports"]:
                    sp = self.tstart["ports"][rg["tree_port"]]
                    if sp["dst_part"] != pn or sp["src"] != rg["parent"]:
                        raise LandingError(f"count-aligned landing: start port {rg['tree_port']} does not start "
                                           f"{rg['parent']} -> {pn}")
                    role = ("child", START_PIN_IN, bool(rg["edge_fall"]), int(rg["pad"]))
                else:
                    r = ports.get(rg["tree_port"])
                    if r is None or r["dst"] != pn or r["src_region"] != rg["parent"]:
                        raise LandingError(f"count-aligned landing: tree port {rg['tree_port']} does not land {rg['parent']} -> {pn}")
                    role = ("child", r["dst_bus"], bool(rg["edge_fall"]), int(rg["pad"]))
                tx = pn == org and len(ps) > 1
                self.ca_part_role[pn] = dict(region=reg, role=role[0], origin=org, relay_tx=tx)
                sig = (tuple((b, r["ring_k"], r["ring_depth"]) for b, r in sorted(self.ins[pn].items())
                             if b in _ca_in(self, pn)),
                       role if role[0] != "relay" else role[::2], tx)
                self.ca_part_cat[pn] = dict(rings={b: dict(K=k, depth=d) for b, k, d in sig[0]}, role=sig[1], relay_tx=tx)
                if self.strap:
                    # strap form: K, PAD, EDGE_FALL, tree select and root/child are strap values, not type identity;
                    # only the relay pin list (rx in / tx out) still separates copies (residual TYPE_SPLIT)
                    sig = (tuple(sorted(set(_ca_in(self, pn)) | self.dormant_ins.get(pn, set()))), role[0] == "relay", tx)
                    if self._role_strap(self.parts[pn]["type"]):
                        # UNIFY-TOOLS ROLE-STRAP: relay rx vs origin (and tx out present vs absent) is strap_ca_relay
                        sig = (sig[0],)
                per_type[self.parts[pn]["type"]].setdefault(sig, []).append(pn)
        bad = {tn: [ps for ps in sigs.values()] for tn, sigs in per_type.items() if len(sigs) > 1}
        self.ca_type_split = dict(types_needing_split=len(bad), type_count_before=len(per_type),
                                  type_count_after=sum(len(s) for s in per_type.values()))
        if bad and raise_split and not self.ca_variants:
            what = "relay rx/tx pins differ between copies" if self.strap else "K/DEPTH/origin differ between copies"
            raise LandingError(f"count-aligned landing TYPE_SPLIT required ({what}): "
                               f"{len(bad)} types, e.g. {dict(list(bad.items())[:2])}")
        for tn, sigs in per_type.items():
            pn0 = next(iter(sigs.values()))[0]
            out[tn] = dict(self.ca_part_cat[pn0])
            if self.strap:
                st = self.strap["types"][tn]
                o = st["origin"]
                role = out[tn]["role"]
                if o.get("role_strap"):
                    # UNIFY-TOOLS ROLE-STRAP: the origin form of the origin copies + the relay rx of the relay copies
                    pns = [q for ps in sigs.values() for q in ps]
                    org_roles = [self.ca_part_cat[q]["role"] for q in pns if self.ca_part_cat[q]["role"][0] != "relay"]
                    rel_roles = {self.ca_part_cat[q]["role"] for q in pns if self.ca_part_cat[q]["role"][0] == "relay"}
                    if len(rel_roles) != 1 or not org_roles:
                        raise LandingError(f"clock landing {tn}: role strap needs relay copies with one stage count and "
                                           f"origin copies (relay {sorted(rel_roles)}, origins {len(org_roles)})")
                    if o["form"] == "strap":
                        org_role = ("strap", tuple(o["tree_buses"]), o["padw"], self._root_settle(self.ca),
                                    bool(o["root"]))
                    elif len({r for r in org_roles}) == 1:
                        org_role = org_roles[0]
                    else:
                        raise LandingError(f"clock landing {tn}: role strap origin copies differ: {sorted(set(org_roles))}")
                    role = ("rolestrap", org_role, next(iter(rel_roles))[-1])
                    out[tn]["relay_tx"] = any(self.ca_part_cat[q]["relay_tx"] for q in pns)
                elif role[0] != "relay" and o["form"] == "strap":
                    role = ("strap", tuple(o["tree_buses"]), o["padw"], self._root_settle(self.ca),
                            bool(o["root"]))
                out[tn] = dict(rings={b: dict(K=None, depth=v["depth"], kw=v["kw"]) for b, v in st["buses"].items()},
                               role=role, relay_tx=out[tn]["relay_tx"], straps=dict(st["straps"]))
        return out

    def _root_settle(self, ca):
        """root SETTLE of the bind table; a die in root_settle.REQUIRED never falls back to 64"""
        import root_settle as RS
        try:
            return RS.resolve(ca.get("root_settle_cycles"), RS.die_of(self.plan), 64, "clock landing table")
        except RS.RootSettleMissing as exc:
            raise LandingError(str(exc)) from None

    def _start_pins(self, plan):
        return start_pins(plan, self.ca)

    def validate_observer(self,binder):
        if not self.collector or not self.collector.get("observer"):return
        spec=self.collector["observer"];pn=spec["part"]
        if "OPEN" in (spec.get("module"),spec.get("instance_suffix"),spec.get("fault_port"),spec.get("ready_port")):
            raise LandingError(f"clock landing observer on {pn}: RTL module/instance/ports still OPEN in the sidecar")
        # The sidecar names the emitted wrapper member. Original ELAB paths
        # can be root-relative ("sys_face"), so use the exact binder emitter's
        # name transformation and still require one actual module/input pair.
        from bind import short_id
        matches=[ci for ci in binder.members.get(pn,[]) if binder.F.cells[ci].module==spec["module"]
                 and short_id("u_"+binder.rel_of(ci),90)==spec["instance_suffix"]]
        if len(matches)!=1:raise LandingError(f"clock landing observer: expected unique actual {pn}.{spec['module']}.{spec['instance_suffix']}")
        ci=matches[0];cell=binder.F.cells[ci]
        for port in (spec["fault_port"],spec["ready_port"]):
            if binder.G.dirs[ci].get(port)!="input" or len(cell.ports.get(port,[]))!=1:
                raise LandingError(f"clock landing observer {cell.path}.{port}: actual one-bit input required")
        self.observer_source=dict(path=cell.path,emitted_instance=spec["instance_suffix"],module=cell.module,ports=[spec["fault_port"],spec["ready_port"]],
                                  added_data_cycles=0,added_external_ports=0,**_relay_source(spec))

    def validate_observer_native(self, leaf_text, parse_ports):
        """gen_rtl (native, generated top) form of validate_observer: the observer module must be a declared leaf of
        the observer partition's type and expose the two named ports as ONE-BIT INPUTS in its actual header.  The
        unique instance / single existing connection is then enforced by gate_observer on the emitted body."""
        if not self.collector or not self.collector.get("observer"):return
        spec=self.collector["observer"];pn=spec["part"]
        if "OPEN" in (spec.get("module"),spec.get("instance_suffix"),spec.get("fault_port"),spec.get("ready_port")):
            raise LandingError(f"clock landing observer on {pn}: RTL module/instance/ports still OPEN in the sidecar")
        if pn not in self.parts:raise LandingError(f"clock landing observer partition {pn} missing")
        tn=self.parts[pn]["type"]
        if sum(p["type"]==tn for p in self.parts.values())!=1:
            raise LandingError(f"clock landing observer type {tn} is replicated")
        leaves=[c for c in self.types[tn].get("contents",[]) if c.get("module")==spec["module"]]
        if len(leaves)!=1:raise LandingError(f"clock landing observer: expected one {spec['module']} leaf in {tn}, found {len(leaves)}")
        ports=parse_ports(leaf_text(tn),spec["module"])
        if ports is None:raise LandingError(f"clock landing observer: module {spec['module']} not found in {tn} sources")
        for port in (spec["fault_port"],spec["ready_port"]):
            d,w=ports.get(port,(None,None))
            if d!="input" or w.replace(" ","") not in ("","[0:0]"):
                raise LandingError(f"clock landing observer {spec['module']}.{port}: actual one-bit input required (found {d} {w})")
        self.observer_source=dict(part=pn,type=tn,module=spec["module"],emitted_instance=spec["instance_suffix"],
                                  ports=dict(ready=spec["ready_port"],fault=spec["fault_port"]),gating="ready AND, fault OR",
                                  added_data_cycles=0,added_external_ports=0,check="native leaf header (gen_rtl)")

    collect = False      # BIND-ALL-ERRORS: set by bind for strict / --all-gaps binds (type_rtl collects per type)

    @staticmethod
    def _stage_checks(tn, bus, side, i, xy, raw):
        if (not isinstance(xy, list) or len(xy) != 2 or
                any(isinstance(x, bool) or not isinstance(x, (float, int)) or not math.isfinite(x) for x in xy)):
            raise LandingError(f"{tn}.{bus}: {side} START stage {i} needs finite xy_um")
        if not isinstance(raw, str) or not re.fullmatch(r"[A-Za-z_]\w*", raw):
            raise LandingError(f"{tn}.{bus}: {side} START stage {i} needs a local registered raw reset")

    def _collect_err(self, tn, bus, side, stage, exc):
        """BIND-ALL-ERRORS 11-23: inside type_rtl with collect on, record one stage / bus plan error and go on (the
        type is then refused with every error listed); otherwise raise it unchanged (first-error behaviour)."""
        errs = getattr(self, "_type_errs", None)
        if errs is None:
            raise exc
        if isinstance(exc, LandingErrors):
            errs.extend(exc.errors)
        else:
            msg = str(exc) if stage is None or f"stage {stage} " in str(exc) else f"{exc} [stage {stage}]"
            errs.append(dict(type=tn, bus=bus, side=side, stage=stage, error=msg))

    def _branch_raw(self, tn, role, default):
        graph = getattr(self, "_raw_graphs", {}).get(tn)
        return graph.raw_for(role, default) if graph is not None else default

    def _reader_start_rtl(self, tn, bus, body, logic, type_key=None, head="", default_raw=None, default_xy=None):
        """Transport the mature origin to one reader; mission/writer START stay unchanged. Returns (ring reset, body)."""
        key = type_key or tn
        cfg = self.types[key].get("clock", {}).get("landing_reader_start")
        if cfg is None:
            if not (self.strap and reader_start_reach(self.plan, key)):
                return "cland_start", body
            # CLAND-RING-LOCALITY reach default: one stage at the ring's own registered reset relay site, on that relay
            if not default_raw or default_xy is None:
                raise LandingError(f"{tn}.{bus}: reach reader START needs the ring reset relay and its site")
            cfg = dict(depth=1, branches={bus: dict(stages=[dict(xy_um=list(default_xy), raw_reset=default_raw)])},
                       reach=True)
        # FLOW-6 10-30 (DIE-HEAD-37 R2 attempt 1, st_str u_rrl_42 / n3_transit u_rrl_38 / st_m u_rrl_18): a plan raw
        # reset whose relay Q also drives an output port (assign rst_o_0 = rr_t7) makes that port flop feed internal
        # logic, which face_guard FAILs as 'shared' at kit synth. Such a relay becomes the existing private-RAW cell
        # ot_dp_head_raw_export_pair (same clk/D/Q, export_q <= D: same cycle, +1 flop, same site) and the reader
        # stage takes export_q; relays that drive no port are unchanged.
        outputs = set(re.findall(r"\boutput\s+(?:wire\s+|reg\s+)?(?:\[[^\]]*\]\s*)?(\w+)", head))
        private = {}
        import count_align_bind as CAB
        depth = CAB.reader_start_depth(self.plan, key, strap=self.strap)
        branch = cfg["branches"][bus]
        stages = branch.get("stages", []) if isinstance(branch, dict) else []
        if len(stages) != depth:
            raise LandingError(f"{tn}.{bus}: reader START needs exactly {depth} physical stages")
        records = []
        prev = "cland_start"
        # R-REACH-1 share_trunk: a stage whose prefix equals another branch's is that branch's relay (one instance)
        owners = reader_start_owners(cfg).get(bus) if cfg.get("share_trunk") else None
        if not hasattr(self, "_reader_shared"):
            self._reader_shared = {}
        emitted = self._reader_shared.setdefault(tn, set())
        for i, stage in enumerate(stages):
            xy, raw = stage.get("xy_um"), stage.get("raw_reset")
            ob = owners[i] if owners else bus
            raw = self._branch_raw(tn, f"reader:{ob}:{i}", raw)
            try:                     # BIND-ALL-ERRORS: collect mode records a bad stage and checks the next one
                self._stage_checks(tn, bus, "reader", i, xy, raw)
                # Existing wavefront relays, not an invented/resetless control net.
                done, body = _private_raw_copy(tn, bus, "reader", raw, outputs, body, logic)
            except LandingError as exc:
                self._collect_err(tn, bus, "reader", i, exc)
                continue
            if done is not None:
                private[raw] = done
                raw = done["net"]
            name = f"u_cland_reader_start_{ident(ob)}_{i}"
            net = f"cland_reader_start_{ident(ob)}_{i}"
            if not (owners and name in emitted):
                logic += [f"    wire {net};",
                          f'    (* keep = "true" *) ot_dp_landing_relay {name} (.clk(clk), .rst_raw_n({raw}), '
                          f".d({prev}), .q({net}));"]
            if owners:
                emitted.add(name)
            records.append(dict(instance=name, net=net, d=prev, xy_um=list(xy), raw_reset=raw,
                                stage=i, control_cycles_added=depth, steady_data_cycles_added=0,
                                **({"shared_trunk_owner": ob} if ob != bus else {})))
            prev = net
        self.reset_placements.setdefault(tn, {})[bus]["reader_start"] = dict(
            depth=depth, stages=records, ring_reset=prev, K_adjustment=-depth, **({"reach": True} if cfg.get("reach") else {}),
            boot_extra_cycles=depth, steady_data_cycles_added=0,
            qualification="local raw-reset release and actual placed hops require plan timing",
            **({"private_raw_copies": private} if private else {}))
        return prev, body

    def _writer_start_rtl(self, tn, bus, head, body, logic, type_key=None):
        """W1 (DIE-HEAD-38): transport the sender's SAFE start_d (second sampler, never the first synchroniser
        stage) through W kept relays to the FSTART face flop of one output bus. Returns (the face flop's D net, body):
        body changes only when a stage raw relay drives an output port (FLOW-6 private raw-export pair)."""
        key = type_key or tn
        cfg = self.types[key].get("clock", {}).get("landing_writer_start")
        if cfg is None or bus not in cfg.get("branches", {}):
            return "cland_start_d", body
        import count_align_bind as CAB
        depth = CAB.writer_start_depth(self.plan, key)
        branch = cfg["branches"][bus]
        stages = branch.get("stages", []) if isinstance(branch, dict) else []
        reuse = cfg.get("reuse_relay_origin", False)
        if not isinstance(reuse, bool):
            raise LandingError(f"{tn}: reuse_relay_origin must be boolean")
        if reuse and (self.ca_type.get(key, {}).get("role", (None,))[0] != "relay" or
                      not self.types[key].get("landing_relay_start_copy", False)):
            raise LandingError(f"{tn}: writer origin reuse requires the actual registered relay origin")
        if reuse and depth < 2:
            raise LandingError(f"{tn}: relay-origin writer reuse needs phase >= 2")
        physical_depth = depth - int(reuse)
        if len(stages) != physical_depth:
            raise LandingError(f"{tn}.{bus}: writer START needs exactly {physical_depth} physical stages (new stages for phase {depth})")
        outputs = set(re.findall(r"\boutput\s+(?:wire\s+|reg\s+)?(?:\[[^\]]*\]\s*)?(\w+)", head))
        records = []
        private = {}
        prev = "cland_start" if reuse else "cland_start_d"
        # R-REACH-1 share_trunk (writer side): equal stage prefixes are one kept relay (reader_start_owners)
        owners = reader_start_owners(cfg).get(bus) if cfg.get("share_trunk") else None
        if not hasattr(self, "_writer_shared"):
            self._writer_shared = {}
        emitted = self._writer_shared.setdefault(tn, set())
        for i, stage in enumerate(stages):
            xy, raw = stage.get("xy_um"), stage.get("raw_reset")
            ob = owners[i] if owners else bus
            raw = self._branch_raw(tn, f"writer:{ob}:{i}", raw)
            try:                     # BIND-ALL-ERRORS: collect mode records a bad stage and checks the next one
                self._stage_checks(tn, bus, "writer", i, xy, raw)
                # LANDING-WRAP-TOOL 11-23 (QC C1b sle_su_c rr_t85, EMIT refusal after 3628 s): a port flop must feed only
                # its port (face_guard 'shared'), so a raw relay that drives an output port becomes the same FLOW-6 private
                # raw-export pair the reader side uses (same clk/D, export_q <= D: same release edge, +1 flop, 0 cycles)
                done, body = _private_raw_copy(tn, bus, "writer", raw, outputs, body, logic)
            except LandingError as exc:
                self._collect_err(tn, bus, "writer", i, exc)
                continue
            if done is not None:
                private[raw] = done
                raw = done["net"]
            name = f"u_cland_writer_start_{ident(ob)}_{i}"
            net = f"cland_writer_start_{ident(ob)}_{i}"
            if not (owners and name in emitted):
                logic += [f"    wire {net};",
                          f'    (* keep = "true" *) ot_dp_landing_relay {name} (.clk(clk), .rst_raw_n({raw}), '
                          f".d({prev}), .q({net}));"]
            if owners:
                emitted.add(name)
            records.append(dict(instance=name, net=net, d=prev, xy_um=list(xy), raw_reset=raw,
                                stage=i, control_cycles_added=depth, steady_data_cycles_added=0,
                                **({"shared_trunk_owner": ob} if ob != bus else {})))
            prev = net
        self.reset_placements.setdefault(tn, {}).setdefault(bus, {})["writer_start"] = dict(
            depth=depth, stages=records, fstart_d=prev, K_adjustment_at_receiver=depth,
            **(dict(reused_origin_stage=1, added_flops=len(records)) if reuse else {}),
            boot_extra_cycles=depth, steady_data_cycles_added=0,
            qualification="local raw-reset release and actual placed hops require plan timing",
            **({"private_raw_copies": private} if private else {}))
        return prev, body

    def _ring_lite(self, tn, key, head, cat, cmask, status_copy):
        """RING-LITE-1: {bus: dict(lite, monitors, group)} for the grouped narrow rings of type `key` (see ring_lite_cfg).
        Candidates: soft count-aligned rings (no signed hard child, no dataflow status bits, not a start-tree port, no
        private status bank) of bound width <= max_width.  A group = the buses whose (source partition, K, depth, reader
        and writer start depth) agree on EVERY instance of the type; groups of one stay full.  The monitors are spread
        evenly over the group in natural name order.  Empty without the key."""
        cfg = ring_lite_cfg(self.types[key], tn)
        if cfg is None or not cat or self.dataflow or (status_copy and not ring_lite_status_copy(self.types[key])):
            return {}
        mw, mon = cfg
        parts = sorted(p for p, v in self.parts.items() if v["type"] == key)
        groups = defaultdict(list)
        for b in mask_inputs(cmask):
            decl = re.search(r"input\s+wire\s*\[(\d+):0\]\s+" + re.escape(b) + r"\b", head)
            if not decl or int(decl.group(1)) + 1 > mw or hard_ring_params(self.plan, tn, b, key) is not None:
                continue
            rows = [self.ins[p].get(b) for p in parts]
            if any(r is None or r.get("start_tree_port") or r.get("module") not in
                   ("ot_dp_clk_landing_ca", "ot_dp_clk_landing_cas") for r in rows):
                continue
            groups[tuple((r["src"], r.get("ring_k"), r.get("ring_depth"), r.get("reader_start_depth"),
                          r.get("writer_start_depth")) for r in rows)].append(b)
        out = {}
        for sig, buses in groups.items():
            buses.sort(key=_natural)
            n, m = len(buses), min(mon, len(buses))
            if n < 2:
                continue
            keep = {buses[((2 * i + 1) * n) // (2 * m)] for i in range(m)}
            for b in buses:
                out[b] = dict(lite=b not in keep, monitors=sorted(keep, key=_natural), group=n)
        return out

    def type_rtl(self, tn, text, base=None, inst=None, depth=None):
        """BIND-ALL-ERRORS 11-23: _type_rtl; with self.collect every START stage / bus plan error of the type is
        recorded and the type raises ONE LandingErrors listing all of them (plus the error that stopped it, if any),
        instead of the first one only.  collect off (default): exactly _type_rtl."""
        if not self.collect:
            return self._type_rtl(tn, text, base=base, inst=inst, depth=depth)
        self._type_errs = errs = []
        try:
            out = self._type_rtl(tn, text, base=base, inst=inst, depth=depth)
        except Exception as exc:       # also a non-landing plan error: never lose what was collected before it
            if not errs and not isinstance(exc, ValueError):
                raise              # a tool bug with nothing collected: unchanged
            if not isinstance(exc, ValueError):
                exc = ValueError(f"after {len(errs)} collected error(s), {type(exc).__name__}: {exc}")
            if isinstance(exc, LandingErrors):
                errs.extend(exc.errors)
            else:
                errs.append(dict(type=tn, bus=None, side=None, stage=None, error=str(exc)))
            out = None
        finally:
            self._type_errs = None
        if errs:
            raise LandingErrors(errs)
        return out

    def _expose_planned_tap(self, tn, key, name, port, extra):
        """A forwarded clock leaves on a tap the bound leaf module does not have as a port yet.  The logical leaf may have one
        clock while its physical wrapper has several planned tap inputs.  Expose ONLY a tap already in that physical interface,
        used by an actual clock export.  Do not remap any data or leaf clock.  True = the port is (now) an input of tn."""
        contract = self.types[key].get("clock", {}).get("landing_contract", {})
        if contract.get("forwarded_clock_only_inputs") is not True:
            self._collect_err(tn, None, None, None, LandingError(f"{tn}: {name} contract source_clock_port {port} is not an input port of the type"))   # BIND-ALL-ERRORS: type-level, collect
        import schema
        if not hasattr(self, "_physical_clock_plan"):
            self._physical_clock_plan = schema.Plan(self.plan, getattr(self, "plan_path", None))
        if port not in {n for n, _x, _y in schema.tap_grid(self._physical_clock_plan, key)}:
            self._collect_err(tn, None, None, None, LandingError(f"{tn}: forwarded clock source {port} is not a planned physical tap input"))   # BIND-ALL-ERRORS: type-level, collect
            return False
        needed = self.forwarded_clock_only_inputs.setdefault(tn, [])
        if port not in needed:
            needed.append(port)
            extra.append(f"    input wire {port}  /* planned physical tap: forwarded-clock export only */")
        return contract.get("forwarded_clock_only_inputs") is True

    def _street_rtl(self, tn, text, key):
        """STREET-LEG: the landing pins of a street.  Per lane the start runs through one ot_dp_landing_relay per data station (START-STATIONS: the
        slot's start_stations, a part of them; count_align_bind.street_legs), each on
        the local reset of the tap nearest to that station; the clock beside the output is the street's own (the data leaves on it).
        The arriving forwarded clock has no load: the leg is captured on the street's clock, there is no ring."""
        marker = "\n);\n"
        if marker not in text:
            raise LandingError(f"{tn}: binder ANSI module header not found")
        head, body = text.split(marker, 1)
        from origin_raw import nearest_tap
        t = self.types[key]
        src = {q["name"]: q.get("source_clock_port") or "clk" for q in t.get("clock", {}).get("landing_contract", {}).get("pins", [])
               if q.get("kind") == "clock" and q.get("dir") == "out"}
        taps = ring_taps(self.plan, key)
        extra, logic, sites = [], [], []
        for v in self.legs_by_type[key]:
            i, o, n = v["in_bus"], v["out_bus"], v["stages"]
            if not re.search(r"\binput\s+wire\s*(?:\[[^\]]*\]\s*)?" + re.escape(i) + r"\b", head):
                self._collect_err(tn, i, None, None, LandingError(f"{tn}: actual bound input {i} not found (unused/stale physical hop)"))
                continue
            if len(v["sites_um"]) != n:
                self._collect_err(tn, i, None, None, LandingError(f"{tn}.{i}: {len(v['sites_um'])} station site(s) for {n} start relays"))
                continue
            clk = src.get(f"fclk_out_{o}", "clk")
            if clk != "clk" and not re.search(r"\binput\s+(?:wire\s+)?" + re.escape(clk) + r"\b", head):
                if not self._expose_planned_tap(tn, key, f"fclk_out_{o}", clk, extra):   # STREET-FWD-TAP 12-25: as for every other type
                    continue
            extra += [f"    input wire fclk_in_{i}  /* street leg: no load, the data is captured on the street clock */",
                      f"    input wire cland_fstart_in_{i}", f"    output wire fclk_out_{o}", f"    output wire cland_fstart_out_{o}"]
            logic.append(f"    assign fclk_out_{o} = {clk};")
            logic.append(f"    wire [{n}:0] cland_leg_{v['slot']};  // start beside the data, one relay per station")
            logic.append(f"    assign cland_leg_{v['slot']}[0] = cland_fstart_in_{i};")
            for k, (x, y) in enumerate(v["sites_um"]):
                tap, _xy = nearest_tap(t, taps, x, y)
                rst = f"rst_n_t{tap}"
                if not re.search(r"\b" + rst + r"\b", body):
                    self._collect_err(tn, i, None, None, LandingError(f"{tn}.{i}: local reset {rst} of station {k} not found"))
                    continue
                logic.append(f"    ot_dp_landing_relay u_cland_leg_{v['slot']}_{k} (.clk(clk), .rst_raw_n({rst}), "
                             f".d(cland_leg_{v['slot']}[{k}]), .q(cland_leg_{v['slot']}[{k + 1}]));")
                sites.append(dict(instance=f"u_cland_leg_{v['slot']}_{k}", xy_um=[x, y], reset=rst))
            logic.append(f"    assign cland_fstart_out_{o} = cland_leg_{v['slot']}[{n}];")
        self.emitted_types.add(tn)
        if not hasattr(self, "leg_sites"):
            self.leg_sites = {}
        self.leg_sites[tn] = sites
        return _append_ports(tn, head, extra) + marker + "\n".join(logic) + "\n" + body

    def _type_rtl(self, tn, text, base=None, inst=None, depth=None):
        """Emit actual landing hardware before each incoming boundary/station.

        Existing data/epoch buses and their station chains stay intact. The
        landing streams ALL bits before the original capture, including epoch.
        """
        # A binder type split (T__vN, split_of=T) copies plan type T with different R8 pad depths only; the landing
        # hardware is per plan type (mask uniformity over all T instances is checked in __init__).
        key = base or tn
        mask = self.by_type[key]
        if self.legs_by_type.get(key):
            return self._street_rtl(tn, text, key)
        # CA-MIXED-1: the count-aligned subset of the type's landed buses (all of them without count_aligned.mixed)
        cmask = _cam(self, key)
        reader_cfg = self.types[key].get("clock", {}).get("landing_reader_start")
        if reader_cfg is not None:
            if not self.ca:
                self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_reader_start requires count-aligned rings"))   # BIND-ALL-ERRORS: type-level, collect
            if set(reader_cfg.get("branches", {})) != set(cmask["inputs"]):
                self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_reader_start branches must cover exactly every input ring"))   # BIND-ALL-ERRORS: type-level, collect
        writer_cfg = self.types[key].get("clock", {}).get("landing_writer_start")
        if writer_cfg is not None:
            if not self.ca or not self.strap:
                self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_writer_start requires strap-form count-aligned rings"))   # BIND-ALL-ERRORS: type-level, collect
            if not writer_cfg.get("branches") or not set(writer_cfg["branches"]) <= set(cmask["outputs"]):
                self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_writer_start branches must name output rings of the type"))   # BIND-ALL-ERRORS: type-level, collect
        collector_info=self.collector["types"][key] if self.collector else None
        active_collector=collector_info and collector_info["mask"]["active"]
        raw_hb = raw_landing_hold_hb4(self.plan, key)
        if raw_hb and (not self.dataflow or not self.strap or key not in self.ca_type
                       or set(mask["inputs"]) != {"link_i"}):
            raise LandingError(f"{tn}: raw landing hold pads require the single count-aligned dataflow link_i ring")
        if not mask["inputs"] and not mask["outputs"] and not active_collector and key not in self.ca_type:
            if self.types[key].get('clock', {}).get('landing_origin_clock_port') is not None:
                self._collect_err(tn, None, None, None, LandingError(f'{tn}: landing_origin_clock_port needs active dedicated START origin hardware'))   # BIND-ALL-ERRORS: type-level, collect
            self.emitted_types.add(tn)
            return text
        marker = "\n);\n"
        if marker not in text:
            raise LandingError(f"{tn}: binder ANSI module header not found")
        head, body = text.split(marker, 1)
        extra, logic = [], []
        cat = self.ca_type.get(key) if self.ca else None
        status_copy = self.types[key].get("landing_control_status_copy", False)
        if not isinstance(status_copy, bool):
            self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_control_status_copy must be a boolean"))   # BIND-ALL-ERRORS: type-level, collect
        if status_copy and not cat:
            self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_control_status_copy needs count-aligned rings"))   # BIND-ALL-ERRORS: type-level, collect
        # QC-PIPE-RTL 12-22 (opt-in, default absent = byte-identical emission): landed buses whose count-aligned ring reads
        # out through per-slot capture flops (ot_meso_dsel RCAP: slot flop -> capture flop, the one-hot select after it).
        # Same cycles as the default readout; it only shortens the half-period crossing arc.
        rcap_buses = self.types[key].get("landing_ring_slot_capture", [])
        if (not isinstance(rcap_buses, list) or not all(isinstance(x, str) for x in rcap_buses)
                or len(set(rcap_buses)) != len(rcap_buses)):
            self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_ring_slot_capture must be a list of distinct landed bus names"))   # BIND-ALL-ERRORS: type-level, collect
            rcap_buses = []
        if rcap_buses and not cat:
            self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_ring_slot_capture needs count-aligned rings"))   # BIND-ALL-ERRORS: type-level, collect
        # STATUS-REG-1 (KV-SLGLAND-2 11-07, opt-in): ring status crossings end at private per-slot flops; no data cycle
        status_reg = self.types[key].get("landing_status_reg", False)
        if not isinstance(status_reg, bool):
            self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_status_reg must be a boolean"))   # BIND-ALL-ERRORS: type-level, collect
        # DIE-QC-97 (c): die-wide STATUS_REG on every count-aligned ring (plan clock.landing_ring_status_reg)
        if cat and ring_status_reg_all(self.plan.get("clock")):
            status_reg = True
        # GUARD-REG-1 (CLAND-RING-NEGEDGE): guard compare off the half-cycle path; needs (and turns on) STATUS_REG
        guard_reg = self.types[key].get("landing_guard_reg", False)
        if not isinstance(guard_reg, bool):
            self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_guard_reg must be a boolean"))   # BIND-ALL-ERRORS: type-level, collect
        if cat and ring_guard_reg_all(self.plan.get("clock")):
            guard_reg = True
        if guard_reg and not cat:
            self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_guard_reg needs count-aligned rings"))   # BIND-ALL-ERRORS: type-level, collect
        # An explicit bus set enables the existing fault-observation retime only on priced input rings.
        guard_buses = self.types[key].get("landing_guard_reg_buses", [])
        if (not isinstance(guard_buses, list) or any(not isinstance(b, str) or not b for b in guard_buses)
                or len(guard_buses) != len(set(guard_buses))):
            self._collect_err(tn, None, None, None, LandingError(
                f"{tn}: landing_guard_reg_buses must be a list of distinct nonempty bus names"))
            guard_buses = []
        invalid_buses = set(guard_buses) - set(cmask["inputs"]) if cat else set(guard_buses)
        if invalid_buses:
            self._collect_err(tn, None, None, None, LandingError(
                f"{tn}: landing_guard_reg_buses selects non-count-aligned input rings {sorted(invalid_buses)}"))
        status_reg = status_reg or guard_reg
        if status_reg and not cat:
            self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_status_reg needs count-aligned rings"))   # BIND-ALL-ERRORS: type-level, collect
        # WEN-LOCAL-1 (HEAD-W-SETUP 11-24, opt-in): each write chunk of a soft WREG ring rotates its own enables; no cycle, no flop
        wen_local = self.types[key].get("landing_wen_local", False)
        if not isinstance(wen_local, bool):
            self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_wen_local must be a boolean"))   # BIND-ALL-ERRORS: type-level, collect
        if wen_local and not cat:
            self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_wen_local needs count-aligned rings"))   # BIND-ALL-ERRORS: type-level, collect
        if inst is not None:
            # MESO-STRAP-1 LEC reference: the parameter wrapper of ONE copy (ca_variants), ring DEPTH from `depth`
            # (the strap master's per-bus DEPTH) so the two forms differ only in parameters vs tied straps
            if self.strap or not self.ca_variants:
                raise LandingError("type_rtl(inst=...) needs the parameter form with ca_variants=True")
            cat = json.loads(json.dumps(self.ca_part_cat[inst]))
            cat["role"] = tuple(cat["role"])
            for b, d in (depth or {}).items():
                cat["rings"][b]["depth"] = int(d)
        if self.types[key].get('clock', {}).get('landing_origin_clock_port') is not None and not cat:
            self._collect_err(tn, None, None, None, LandingError(f'{tn}: landing_origin_clock_port needs count-aligned START origin hardware'))   # BIND-ALL-ERRORS: type-level, collect
        # DIE-HEAD-10 FSTART out (strap form, every origin but an intra-region relay rx): each forwarded start pin
        # cland_fstart_out_<b> is the Q of its OWN face flop u_cland_fstart_<b> (ot_dp_landing_relay on the region
        # start's raw reset, d = the start's D-side), equal to cland_start every cycle (0 added cycles); internal
        # loads keep cland_start.  Parameter forms and relay rx partitions keep the shared start.
        relay_copy = self.types[key].get("landing_relay_start_copy", False)
        if not isinstance(relay_copy, bool):
            self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_relay_start_copy must be a boolean"))   # BIND-ALL-ERRORS: type-level, collect
        if relay_copy and (not cat or not self.strap or cat["role"][0] != "relay"):
            self._collect_err(tn, None, None, None, LandingError(f"{tn}: landing_relay_start_copy needs a strap-form relay origin"))   # BIND-ALL-ERRORS: type-level, collect
        face_start = bool(cat) and bool(self.strap) and (cat["role"][0] != "relay" or relay_copy)
        raw_graph = None
        raw_cfg = self.types[key].get("clock", {}).get("landing_raw_branches")
        if raw_cfg is not None:
            # DIE-KV-58 10-31: also a strap-form origin with FSTART face flops (face_start), whose START-TREE origin
            # and face flops take the same literal copies (consumers origin / fstart:<bus>)
            if not cat or not face_start:
                self._collect_err(tn, None, None, None, LandingError(f"{tn}: literal START raw branches require a registered relay origin or a strap origin with FSTART face flops"))   # BIND-ALL-ERRORS: type-level, collect
            from landing_raw_branches import RawBranches
            type_spec = self.types[key]
            hard_entry = type_spec.get("reset", {}).get("tap_um") if type_spec.get("hard") else None
            raw_graph = RawBranches(tn, raw_cfg, body, type_spec.get("outline_um"), hard_entry_um=hard_entry)
            if not hasattr(self, "_raw_graphs"):
                self._raw_graphs = {}
            self._raw_graphs[tn] = raw_graph
            logic.extend(raw_graph.rtl)
            self.reset_placements.setdefault(tn, {})["local_resets"] = raw_graph.hard_prefixes + raw_graph.rows
        if cat:
            logic.append("    wire cland_start;  // count origin of this region (count-aligned landings)")
            if face_start:
                logic.append("    wire cland_start_d, cland_start_raw;  // D-side + raw reset of cland_start (FSTART face flops)")
        ca_raw = {}
        # DIE-HEAD-9 FACE (c): a forwarded clock output is sourced in RTL from the SAME port its landing contract
        # declares (source_clock_port, which also feeds create_generated_clock -source and export_tcl); default clk.
        exp_src = {q["name"]: q["source_clock_port"]
                   for q in self.types[key].get("clock", {}).get("landing_contract", {}).get("pins", [])
                   if q.get("kind") == "clock" and q.get("dir") == "out" and q.get("source_clock_port")}

        def _exp(name):
            s_ = exp_src.get(name, "clk")
            if s_ != "clk" and not re.search(r"\binput\s+(?:wire\s+)?" + re.escape(s_) + r"\b", head):
                self._expose_planned_tap(tn, key, name, s_, extra)
            return s_
        for b in mask["outputs"]:
            extra.append(f"    output wire fclk_out_{b}")
            logic.append(f"    assign fclk_out_{b} = {_exp(f'fclk_out_{b}')};")
            if cat and b in cmask["outputs"]:
                # the sender's start, forwarded beside its bus with fclk: resets the receiver ring's write count
                extra.append(f"    output wire cland_fstart_out_{b}")
                if face_start:
                    try:
                        fstart_d, body = self._writer_start_rtl(tn, b, head, body, logic, type_key=key)
                    except LandingError as exc:      # BIND-ALL-ERRORS: collect mode records it, checks the next bus
                        self._collect_err(tn, b, "writer", None, exc)
                        fstart_d = "cland_start_d"
                    fstart_raw = self._branch_raw(tn, f"fstart:{b}", "cland_start_raw")
                    logic.append(f"    ot_dp_landing_relay u_cland_fstart_{b} (.clk(clk), .rst_raw_n({fstart_raw}), "
                                 f".d({fstart_d}), .q(cland_fstart_out_{b}));")
                elif (self.types[key].get("clock", {}).get("landing_writer_start") or {}).get("branches", {}).get(b):
                    self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: landing_writer_start needs an FSTART face flop (strap-form origin)"))   # BIND-ALL-ERRORS: collect, next item
                    continue
                else:
                    logic.append(f"    assign cland_fstart_out_{b} = cland_start;")
        lite = self._ring_lite(tn, key, head, cat, cmask, status_copy)
        for b in mask["inputs"]:
            r = self.type_row[key][b]
            # Plan width excludes the in-band epoch bit; physical binding has
            # the complete width+1 bundle, just like the original station.
            input_decl = re.search(r"input\s+wire\s*\[(\d+):0\]\s+" + re.escape(b) + r"\b", head)
            if not input_decl:
                self._collect_err(tn, b, None, None, LandingError(f"{tn}: actual bound input {b} not found (unused/stale physical hop)"))   # BIND-ALL-ERRORS: collect, next item
                continue
            w = int(input_decl.group(1)) + 1
            if w > int(r["width"]) + 1:
                self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: bound width {w} exceeds planned bundle capacity"))   # BIND-ALL-ERRORS: collect, next item
                continue
            # START must remain low while the rings train. Reusing the usual
            # START-gated rst_n would start training AFTER mission launch.
            # Copy the nearest tap's raw reset relay at the SAME parent/depth.
            # This is a timed local data relay, never another synchronizer.
            t = self.types[key]
            # A bus declaration without face/window is not physical geometry.
            # KV-SINKBINS 11-25: face centre / nearest tap live in origin_raw (shared with landing_remap), unchanged
            from origin_raw import band_face_xy, nearest_tap
            _f = band_face_xy(t, b, collector_info.get("bus_geometry", {}) if collector_info else None)
            if _f is None:
                self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: receiver face geometry not found"))   # BIND-ALL-ERRORS: collect, next item
                continue
            x, y = _f
            hard_tree = collector_info and (collector_info.get("tree") or {}).get("hard")
            taps = ring_taps(self.plan, key)
            if hard_tree:
                tap, xy = None, [x, y]
            else:
                tap, xy = nearest_tap(t, taps, x, y)
            if hard_tree:
                # Hard partition (no generated reset tree): the ring sits in the
                # soft wrapper at the received window, on the delivered reset
                # that the wrapper's own boundary/ft stations already use.
                if not re.search(r"\bwire rst_n = arst_n;", body):
                    self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: hard wrapper delivered reset rst_n not found"))   # BIND-ALL-ERRORS: collect, next item
                    continue
                # AUTOBUILD-PIPE-5 10-31 (KV kv3_phy hard wrapper): the delivered rst_n is the raw arst_n PORT; the
                # ring / count origin take it through one local pin register on clk (the hard partition's reset depth
                # HARD_DEPTH = 1, "its pin register only"; same form as the START-gated tap case below), so the origin
                # sampler's D cone sees a clk flop Q, never the asynchronous port (face_guard land_slot).
                reset = f"cland_reset_{b}"
                logic += [f"    wire {reset};", f"    ot_dp_rrelay u_cland_rst_{b} (.clk(clk), .d(rst_n), .q({reset}));"]
                if raw_graph is not None:
                    raw_graph.baseline_relay(logic[-1])
                self.reset_placements.setdefault(tn, {})[b] = dict(net=reset, xy_um=xy, copied_raw_parent="arst_n (delivered)",
                    extra_control_flops=1, must_be_ready_before_start=True, boot_settle_cycles=21, hard_wrapper=True)
                relay = None
            else:
                reset = f"rst_n_t{tap}"
            # a relay already turned raw-export pair (_private_raw_copy) is still the same plain relay (group 1 None)
            relay = None if hard_tree else re.search(r"ot_dp_(?:r(gate|relay)|head_raw_export_pair)\s+\w+\s*\([^;]*?\.d\(([^)]+)\)"
                                                     r"[^;]*?\.q\(" + reset + r"\)(?:,\s*\.export_q\(\w+\))?\);", body)
            if relay is None and not hard_tree:
                self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: timed local wavefront reset relay {reset} not found"))   # BIND-ALL-ERRORS: collect, next item
                continue
            if hard_tree:
                pass
            elif relay.group(1) == "gate":
                reset = f"cland_reset_{b}"
                logic += [f"    wire {reset};",
                          f"    ot_dp_rrelay u_cland_rst_{b} (.clk(clk), .d({relay.group(2)}), .q({reset}));"]
                if raw_graph is not None:   # default landing ring reset relay: pre-existing state for literal raw branches
                    raw_graph.baseline_relay(logic[-1])
            if not hard_tree:
                self.reset_placements.setdefault(tn, {})[b] = dict(net=reset, xy_um=xy,
                    copied_raw_parent=relay.group(2), extra_control_flops=int(relay.group(1) == "gate"),
                    must_be_ready_before_start=True, boot_settle_cycles=21)
            extra += [f"    input wire fclk_in_{b}"]
            if cat and b in cmask["inputs"]:
                extra += [f"    input wire cland_fstart_in_{b}"]
                ca_raw[b] = reset
                try:
                    reader_start, body = self._reader_start_rtl(tn, b, body, logic, type_key=key, head=head,
                        default_raw=reset, default_xy=self.reset_placements.get(tn, {}).get(b, {}).get("xy_um"))
                except LandingError as exc:          # BIND-ALL-ERRORS: collect mode records it, checks the next bus
                    self._collect_err(tn, b, "reader", None, exc)
                    reader_start = "cland_start"
                # QC-PARAMWRAP 11-12: a ring realised by a signed hard child keeps the child's exact parameters; the
                # die-wide STATUS_REG / GUARD_REG / RSTREP / PLACEREP knobs only re-parameterise soft rings
                hard = hard_ring_params(self.plan, tn, b, key)
                b_guard = guard_reg or b in guard_buses
                b_status = status_reg or b_guard
                if hard is not None:
                    b_status, b_guard = bool(hard.get("STATUS_REG")), bool(hard.get("GUARD_REG"))
                    for flag, on in (("landing_status_reg", b_status), ("landing_guard_reg", b_guard)):
                        if self.types[key].get(flag, False) and not on:
                            raise LandingError(f"{tn}.{b}: {flag} asks for a ring parameter the signed hard child "
                                               f"u_cland_{b} does not carry (param_wrap {hard})")
                    if b in guard_buses and not (b_status and b_guard):
                        raise LandingError(f"{tn}.{b}: landing_guard_reg_buses asks for STATUS_REG and GUARD_REG "
                                           f"the signed hard child u_cland_{b} does not carry (param_wrap {hard})")
                if cat.get("straps"):
                    kw = cat["rings"][b]["kw"]
                    extra += [f"    input wire [{kw-1}:0] strap_ca_k_{b}"]
                    if f"{DORMANT_PREFIX}{b}" in cat["straps"]:
                        extra += [f"    input wire [0:0] {DORMANT_PREFIX}{b}"]
                    ring_mod = f"ot_dp_clk_landing_cas #(.W({{w}}), .DEPTH({cat['rings'][b]['depth']}))"
                    ring_rst = (f".t_rst_n(cland_fstart_in_{b}), .clk(clk), .rst_n({reader_start}), "
                                f".strap_k(strap_ca_k_{b})")
                else:
                    ring_mod = (f"ot_dp_clk_landing_ca #(.W({{w}}), .DEPTH({cat['rings'][b]['depth']}), "
                                f".K({cat['rings'][b]['K']}))")
                    ring_rst = f".t_rst_n(cland_fstart_in_{b}), .clk(clk), .rst_n({reader_start})"
                # RING-LITE-2: a LITE ring builds no status flags, so it takes no private status bank (the RTL refuses
                # LITE with CONTROL_STATUS_COPY); only reachable with landing_ring_lite.status_copy
                if status_copy and not (hard is None and b in lite and lite[b]["lite"]):
                    ring_mod = ring_mod[:-1] + ", .CONTROL_STATUS_COPY(1))"
                    self.reset_placements[tn][b].update(control_status_copy=True,
                        status_copy_flops=2 * int(cat["rings"][b]["depth"]), status_copy_added_cycles=0)
                if output_qreg(self.plan, key, b) or output_qreg(self.plan, tn, b):
                    ring_mod = ring_mod[:-1] + ", .QREG(1))"   # CLAND-QREG-1: +1 data cycle (row output_qreg_cycles)
                    self.reset_placements[tn][b].update(output_qreg=True, output_qreg_added_data_cycles=1)
                if b_status:
                    ring_mod = ring_mod[:-1] + ", .STATUS_REG(1))"
                    self.reset_placements[tn][b].update(status_reg=True, status_reg_added_data_cycles=0,
                                                        status_reg_added_fault_cycles=1)
                if b_guard:
                    ring_mod = ring_mod[:-1] + ", .GUARD_REG(1))"
                    self.reset_placements[tn][b].update(guard_reg=True, guard_reg_added_cycles=0)
                # HEAD-RINGHOLD-1 (COORD 10-31 14:4x (3), option A): write_edge "fall" -> the count-aligned writer
                # (slots, count, tags, t_rst_n) on the falling fclk edge (ot_dp_clk_landing_ca/_cas WFALL, DIE-HEAD-48)
                if ring_write_fall(self.plan, key) or ring_write_fall(self.plan, tn):
                    ring_mod = ring_mod[:-1] + ", .WFALL(1))"
                # SELLK-1: read-select launch-side lockup (0 added cycles)
                if ring_read_lockup(self.plan, key) or ring_read_lockup(self.plan, tn):
                    ring_mod = ring_mod[:-1] + ", .SELLK(1))"
                    self.reset_placements[tn][b].update(read_lockup=True, read_lockup_added_cycles=0)
                # QC-PIPE-RTL: per-slot capture readout of this landed bus (0 added cycles)
                if b in rcap_buses:
                    ring_mod = ring_mod[:-1] + ", .RCAP(1))"
                    self.reset_placements[tn][b].update(ring_slot_capture=True, slot_capture_added_cycles=0)
                # WREG-1 (DIE-HEAD-58 TURNB): registered writer start + per-(slot, chunk) write-enable flops; strap form
                # only (the strap K carries the +1, count_align_bind.strap_ties)
                # a hard child's ring is built without the die-wide fanout knobs (DSREP / WRITE_CHUNK raise)
                wplan = self.plan if hard is None else dict(self.plan, clock={
                    k: v for k, v in (self.plan.get("clock") or {}).items() if k not in RING_FANOUT_KNOBS})
                wreg = ring_write_reg(wplan, key, b) or ring_write_reg(wplan, tn, b)
                if wreg and wreg.get("reach") and not cat.get("straps"):
                    wreg = None          # CLAND-RING-LOCALITY reach default: strap form only (no K carrier otherwise)
                band = self.types[key].get("clock", {}).get("landing_contract", {}).get("bands", {}).get(b, {})
                local_write = band.get("write_select_local", False)
                if not isinstance(local_write, bool):
                    self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: write_select_local must be a boolean"))
                    continue
                if band.get("write_select_bank") and not local_write:
                    self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: write_select_bank needs write_select_local"))
                    continue
                if local_write:
                    ring_width = w + 2 if self.dataflow else w
                    if (not cat.get("straps") or hard is not None or wreg or status_copy
                            or lite.get(b, {}).get("lite") or cat["rings"][b]["depth"] != 4 or ring_width > 64):
                        self._collect_err(tn, b, None, None, LandingError(
                            f"{tn}.{b}: write_select_local requires a full narrow soft legacy strap ring of depth four"))
                        continue
                    ring_mod = ring_mod[:-1] + ", .WRITE_SELECT_LOCAL(1))"
                    self.reset_placements[tn][b].update(write_select_local=True, write_select_local_added_cycles=0)
                    # HIFANOUT-1 (HEAD-INT-R2 11-26, C-HIFANOUT-SELECT): band write_select_bank = N -> one slot decode per N data bits
                    # (hd_lep0N u_cland_unit_i0: one decode net of 64 sinks, 2132 ps slew).  Same enables, 0 added cycles, 0 added
                    # registers: LATCHECK sees the ring unchanged (latency / producer / consumer carry no new cycle).
                    bank = band.get("write_select_bank", 0)
                    if type(bank) is not int or bank < 0 or (bank and not 4 <= bank <= 32):
                        self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: write_select_bank must be 0 or an integer 4..32"))
                        continue
                    if bank:
                        ring_mod = ring_mod[:-1] + f", .WRITE_SELECT_BANK({bank}))"
                        self.reset_placements[tn][b].update(write_select_bank=bank, write_select_bank_added_cycles=0)
                dsrep = ring_read_select_copies(self.plan, key, b)
                if dsrep is None:
                    dsrep = ring_read_select_copies(self.plan, tn, b)
                if dsrep is not None and not cat.get("straps"):
                    self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: landing_ring_dsrep needs the count-aligned strap form"))   # BIND-ALL-ERRORS: collect, next item
                    continue
                # Signed hard children own their replication hardware. Die-wide
                # fanout knobs are stripped above, but the child's signed DSREP
                # must not fall back to the soft WREG default of one copy.
                if hard is not None and "DSREP" in hard:
                    if wreg:
                        wreg = dict(wreg, dsrep=int(hard["DSREP"]))
                    else:
                        dsrep = int(hard["DSREP"])
                    if dsrep is not None:
                        dsrep = int(hard["DSREP"])
                # Chunk width is signed structural metadata too. Preserve it
                # independently of the die-wide soft fanout defaults; the final
                # exact-param guard still checks depth, latency and FREG.
                if hard is not None and "WRITE_CHUNK" in hard and wreg:
                    wreg = dict(wreg, write_chunk=int(hard["WRITE_CHUNK"]))
                if hard is not None and "READ_CHUNK" in hard and wreg:
                    wreg = dict(wreg, read_chunk=int(hard["READ_CHUNK"]))
                # (CLAND-SLEW-1 copies below need no strap: ot_dp_clk_landing_ca carries DSREP too)
                if wreg and dsrep is not None and dsrep != wreg["dsrep"]:
                    self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: conflicting read-select copy counts in dsrep and wreg"))   # BIND-ALL-ERRORS: collect, next item
                    continue
                # CLAND-SLEW-1: reach-based read-select copies on every soft ring (a signed hard child keeps its params)
                reach_ds = 1 if hard is not None else ring_reach_select_copies(
                    w + 2 if self.dataflow else w, (wreg or {}).get("read_chunk", 0))
                if reach_ds > 1:
                    self.reset_placements[tn][b]["ring_dsrep_reach"] = reach_ds
                    if wreg and wreg["dsrep"] < reach_ds:
                        wreg = dict(wreg, dsrep=reach_ds)
                    elif not wreg and (dsrep or 1) < reach_ds:
                        dsrep = reach_ds
                if wreg:
                    if not cat.get("straps"):
                        self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: landing_ring_wreg needs the count-aligned strap form"))   # BIND-ALL-ERRORS: collect, next item
                        continue
                    ring_mod = ring_mod[:-1] + f", .WREG(1), .DSREP({wreg['dsrep']})" + (f", .WRITE_CHUNK({wreg.get('write_chunk', 64)})" if wreg.get("write_chunk", 64) != 64 or (hard is not None and "WRITE_CHUNK" in hard) else "") + (", .WRITE_TAIL(1)" if wreg.get("write_tail") else "") + (f", .READ_CHUNK({wreg['read_chunk']})" if wreg.get("read_chunk") or (hard is not None and "READ_CHUNK" in hard) else "") + (", .FREG(1))" if wreg["freg"] else ")")
                    if wreg.get("start_reg"):        # START-REG-1: falling-edge START flop in front of the ring
                        pin = f".t_rst_n(cland_fstart_in_{b})"
                        if hard is not None or ".WFALL(1)" not in ring_mod or pin not in ring_rst:
                            self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: landing_ring_wreg.start_reg_buses needs a soft ring "
                                               f"with the falling-edge writer (WFALL) fed from cland_fstart_in_{b}"))
                            continue
                        logic += [f"    wire cland_ws_{b};",
                                  f"    (* keep = \"true\" *) ot_meso_wen_ff #(.NEG(1)) u_cland_ws_{b} (.clk(fclk_in_{b}), "
                                  f".d(cland_fstart_in_{b}), .q(cland_ws_{b}));"]
                        ring_rst = ring_rst.replace(pin, f".t_rst_n(cland_ws_{b})")
                        self.reset_placements[tn][b].update(ring_start_reg=1, ring_start_reg_added_data_cycles=0)
                    if wen_local and hard is None:   # a signed hard child keeps its own parameters
                        ring_mod = ring_mod[:-1] + ", .WEN_LOCAL(1))"
                        self.reset_placements[tn][b].update(ring_wen_local=1, ring_wen_local_added_cycles=0)
                    self.reset_placements[tn][b].update(ring_wreg=1, ring_dsrep=wreg["dsrep"], ring_freg=int(wreg["freg"]),
                                                        strap_k_delta=wreg["depth"])
                    if wreg.get("write_chunk", 64) != 64:
                        self.reset_placements[tn][b]["ring_write_chunk"] = wreg["write_chunk"]
                    if wreg.get("freg_numeric_order"):
                        self.reset_placements[tn][b]["ring_freg_numeric_order"] = 1
                elif dsrep is not None:
                    ring_mod = ring_mod[:-1] + f", .DSREP({dsrep}))"
                    self.reset_placements[tn][b].update(ring_dsrep=dsrep, ring_dsrep_added_cycles=0)
                # RSTREP-1 (DIE-QC-97 (d)): the last reader-START stage becomes 1 + N kept same-D relay copies at its
                # site (ot_dp_landing_relay_rep, same instance name, 0 cycles) and the ring splits its reset loads
                if reader_start != "cland_start" and cat.get("straps") and (hard is None or "RSTREP" in hard):
                    nrep = (int(hard["RSTREP"]) if hard is not None else
                            ring_reset_copies(self.plan.get("clock"), w + 2 if self.dataflow else w,
                                              int(cat["rings"][b]["depth"]),
                                              wreg["dsrep"] if wreg else (dsrep or 1), (wreg or {}).get("read_chunk", 0)))
                    if hard is None:   # CLAND-RING-LOCALITY: reach AND explicit chains, one shared rule
                        nrep = max(nrep, reader_reset_copies(self.plan, key, b, w + 2 if self.dataflow else w,
                                                             (wreg or {}).get("read_chunk", 0),
                                                             wreg["dsrep"] if wreg else (dsrep or 1),
                                                             int(cat["rings"][b]["depth"])))
                    if nrep:
                        rx = re.compile(r'^(    \(\* keep = "true" \*\) )ot_dp_landing_relay (u_cland_reader_start_\w+) '
                                        r'(\(.*\.q\(' + re.escape(reader_start) + r'\))\);$')
                        hits = [i for i, ln in enumerate(logic) if rx.match(ln)]
                        if len(hits) != 1:
                            self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: RSTREP needs exactly one last reader START relay "
                                               f"driving {reader_start}"))   # BIND-ALL-ERRORS: collect, next item
                            continue
                        m = rx.match(logic[hits[0]])
                        logic[hits[0]] = (f"{m.group(1)}ot_dp_landing_relay_rep #(.N({nrep})) {m.group(2)} "
                                          f"{m.group(3)}, .qx({reader_start}_x));")
                        logic.insert(hits[0], f"    wire [{nrep - 1}:0] {reader_start}_x;")
                        ring_mod = ring_mod[:-1] + f", .RSTREP({nrep}))"
                        ring_rst += f", .rst_xn({reader_start}_x)"
                        self.reset_placements[tn][b]["reader_start"].update(ring_reset_copies=nrep,
                                                                            ring_reset_copies_added_cycles=0)
                relay = start_relay(self.plan, tn, b)   # START-RELAY-1: flops on the START only, K + N, 0 data cycles
                if relay:
                    if not cat.get("straps"):   # K + N exists only as a strap tie; a parameter ring keeps its .K
                        self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: landing_start_relay needs the count-aligned strap form"))
                        continue
                    pin = f".t_rst_n(cland_fstart_in_{b})"
                    if ".WFALL(1)" not in ring_mod or pin not in ring_rst:
                        self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: landing_start_relay needs a ring with the "
                                           f"falling-edge writer (WFALL) fed from cland_fstart_in_{b}"))
                        continue
                    net = f"cland_fstart_in_{b}"
                    for k in range(len(relay)):
                        logic += [f"    wire cland_fsr{k}_{b}_q;",
                                  f"    (* keep = \"true\" *) ot_meso_wen_ff #(.NEG(1)) u_cland_fsr{k}_{b} (.clk(fclk_in_{b}), "
                                  f".d({net}), .q(cland_fsr{k}_{b}_q));"]
                        net = f"cland_fsr{k}_{b}_q"
                    ring_rst = ring_rst.replace(pin, f".t_rst_n({net})")
                    self.reset_placements[tn][b].update(ring_start_relay=len(relay), ring_start_relay_added_data_cycles=0)
                # PLACEREP-1 (DIE-QC-97): under clock.landing_ring_fanout_max every strap-form ring gets one kept copy of the
                # reader placement value per read chunk (ot_dp_clk_landing_cas PLACEREP; rings with one chunk keep none).
                # The value is 0 - strap_k, read only by the align load inside the held reset: 0 cycles, same q/ready/fault.
                if cat.get("straps") and (bool(hard.get("PLACEREP")) if hard is not None else (ring_place_copies(
                        self.plan.get("clock"), w + 2 if self.dataflow else w, (wreg or {}).get("read_chunk", 0)) or (
                        reader_start_reach(self.plan, key)       # CLAND-RING-LOCALITY: same rule
                        and ring_reach_select_copies(w + 2 if self.dataflow else w, (wreg or {}).get("read_chunk", 0)) > 1))):
                    ring_mod = ring_mod[:-1] + ", .PLACEREP(1))"
                    self.reset_placements[tn][b].update(ring_place_copies=True, ring_place_copies_added_cycles=0)
                # R1-NARROW (KV-PVFIN-1): reduce only soft CA rings selected by
                # their type.  No flag means byte-identical legacy RTL.  Hard
                # children retain their already-signed parameter set.
                narrow_flag = t.get("clock", {}).get("landing_ring_narrow", False)
                if not isinstance(narrow_flag, bool):
                    self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: landing_ring_narrow must be boolean"))   # BIND-ALL-ERRORS: collect, next item
                    continue
                narrow = int((hard or {}).get("NARROW", 0)) if hard is not None else int(narrow_flag)
                if narrow:
                    ring_mod = ring_mod[:-1] + ", .NARROW(1))"
                    self.reset_placements[tn][b].update(ring_narrow=True, ring_narrow_added_cycles=0)
                # RING-LITE-1: a narrow soft ring whose (source, K) group keeps a full monitor ring is the data path only
                if b in lite:
                    if lite[b]["lite"]:
                        ring_mod = ring_mod[:-1] + ", .LITE(1))"
                        self.reset_placements[tn][b].update(ring_lite=True, ring_lite_added_cycles=0,
                                                            ring_lite_monitors=lite[b]["monitors"])
                    else:
                        self.reset_placements[tn][b].update(ring_lite_monitor_of=lite[b]["group"])
                if hard is not None:
                    # fail at bind, not at kit-rtl: the bound ring must be the signed child's exact paramod
                    got = ring_mod.format(w=w + 2 if self.dataflow else w)
                    want = ("ot_dp_clk_landing_cas" if cat.get("straps") else "ot_dp_clk_landing_ca") + " #(" + ", ".join(
                        f".{k}({int(v)})" for k, v in hard.items()) + ")"
                    if paramod_key(got) != paramod_key(want):     # BIND-PARAM-ORDER-1125: named overrides are order-free
                        self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: bound ring {got} differs from its signed hard child param_wrap "
                                           f"{want}: fix the plan param_wrap (re-sign the child) or the ring knobs"))   # BIND-ALL-ERRORS: collect, next item
                        continue
                    self.reset_placements[tn][b].update(hard_child_params=dict(hard))
                self.reset_placements[tn][b].update(ring_rst_n=reader_start, origin_raw_reset=reset)
            else:
                # per-row ring form (main: ring_module/ring_params/ring_ports sidecar); default = today's ring
                rp = dict(r.get("ring_params", {}))
                # S81-RINGHOLD-4 (a): plan clock.ring_hold.write_edge "fall" -> falling-edge ring write on plain rings
                if ring_write_fall(self.plan, key) or ring_write_fall(self.plan, tn):
                    if r["module"] == "ot_dp_clk_landing":
                        rp.setdefault("WNEG", 1)
                    elif r["module"] in ("ot_dp_clk_landing_ca", "ot_dp_clk_landing_cas"):
                        rp.setdefault("WFALL", 1)   # HEAD-RINGHOLD-1: per-row count-aligned ring, same writer edge
                # SELLK-1: the same read-select lockup on a per-row count-aligned ring
                if (ring_read_lockup(self.plan, key) or ring_read_lockup(self.plan, tn)) and \
                        r["module"] in ("ot_dp_clk_landing_ca", "ot_dp_clk_landing_cas"):
                    rp.setdefault("SELLK", 1)
                # CLAND-SLEW-1: the same reach-based read-select copies on a per-row ring (never lowered)
                if r["module"] in RING_SELECT_MODULES and not rp.get("READ_CHUNK"):
                    reach_ds = ring_reach_select_copies(w + 2 if self.dataflow else w)
                    if reach_ds > int(rp.get("DSREP", 1)):
                        rp["DSREP"] = reach_ds
                        self.reset_placements.setdefault(tn, {}).setdefault(b, {})["ring_dsrep_reach"] = reach_ds
                    # CLAND-RING-LOCALITY (GEN-CLASS-1 11-12): the same reach rule localises the WRITE side and training
                    # controls of a plain ring wider than one chunk (ot_dp_clk_landing LOCAL = the S81 CLAND_WCHK +
                    # CLAND_LOCAL_ON pair, per instance): slot-index copy per chunk, one local reset register, per-chunk
                    # on/align copies.  HEAD wshim_rx: tc decode OR3x4 fo 35 -> 67 AO21 slot enables along the ring
                    # column was the 152/131 slew class left after the hop pass.  ready +1 clk; data latency unchanged.
                    if r["module"] == "ot_dp_clk_landing" and reach_ds > 1 and "LOCAL" not in rp:
                        rp["LOCAL"] = 1
                        self.reset_placements.setdefault(tn, {}).setdefault(b, {})["ring_local"] = 1
                rpar = "".join(f", .{k}({v})" for k, v in sorted(rp.items()))
                rpin = "".join(f", .{k}({v})" for k, v in sorted(r.get("ring_ports", {}).items()))
                ring_mod = r["module"] + " #(.W({w})" + rpar.replace("{", "{{").replace("}", "}}") + ")"
                ring_rst = f".clk(clk), .rst_n({reset}){rpin}"
            if self.dataflow:
                extra += [f"    input wire cland_dn_ready_{b}", f"    input wire cland_dn_fault_{b}"]
            if self.collector:
                logic.append(f"    wire landing_ready_{b}, landing_fault_{b};")
            else:
                extra += [f"    output wire landing_ready_{b}",f"    output wire landing_fault_{b}"]
            landed = f"cland_{b}"
            # Rename the local NET only: a `.name(` port reference on a child instance is the child's port, never
            # this wrapper's bus (gen_rtl wrappers bind leaves by name: `.lep_fault_i(lep_fault_i_q)`).
            body = re.sub(r"(?<![.\w])" + re.escape(b) + r"\b", landed, body)
            if self.dataflow and cat and f"{DORMANT_PREFIX}{b}" in (cat.get("straps") or {}):
                self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: DORMANT rings are built for the collector / plain monitor forms, not dataflow"))   # BIND-ALL-ERRORS: collect, next item
                continue
            if self.dataflow:
                # ring W+2: {fault, ready} of the sender's status ride the spare padded ring bits under the same
                # forwarded write clock; no extra data cycle, no die-top status wire beside the bus.
                ring = f"cland_ring_{b}"
                hb_n = ctl_hold_hb4(self.plan, key, b) or ctl_hold_hb4(self.plan, tn, b)
                d_ctl, d_fs = f"cland_dn_fault_{b}, cland_dn_ready_{b}", f"cland_fstart_in_{b}"
                if hb_n:
                    # SEAMHOLD-CTL-K5-DI: pads on the control bits only (never the data bus); the ring still sees the same bits
                    if f".t_rst_n({d_fs})" not in ring_rst:
                        self._collect_err(tn, b, None, None, LandingError(f"{tn}.{b}: landing_ctl_hold_hb4 needs the ring t_rst_n on cland_fstart_in_{b}"))
                        continue
                    logic += [f"    wire [1:0] cland_dn_ctl_hd_{b};  // SEAMHOLD-CTL-K5-DI hold pad: {hb_n} x HB4 per bit",
                              f"    ot_dp_hd #(.W(2), .N({hb_n})) u_hdly_cland_ctl_{b} (.a({{{d_ctl}}}), .y(cland_dn_ctl_hd_{b}));",
                              f"    wire cland_fs_hd_{b};  // SEAMHOLD-CTL-K5-DI hold pad: {hb_n} x HB4",
                              f"    ot_dp_hd #(.W(1), .N({hb_n})) u_hdly_cland_fs_{b} (.a({d_fs}), .y(cland_fs_hd_{b}));"]
                    d_ctl, d_fs = f"cland_dn_ctl_hd_{b}", f"cland_fs_hd_{b}"
                    ring_rst = ring_rst.replace(f".t_rst_n(cland_fstart_in_{b})", f".t_rst_n({d_fs})")
                data_in = b
                if raw_hb:
                    if (w != 566 or not ring_mod.startswith("ot_dp_clk_landing_cas ")
                            or not all(param in ring_mod for param in (".WREG(1)", ".DEPTH(4)"))
                            or any(param in ring_mod for param in (".WFALL(1)", ".WNEG(1)", ".FREG(1)"))
                            or ".t_rst_n(" not in ring_rst):
                        raise LandingError(f"{tn}.{b}: raw hold pads require the priced W568, DEPTH4, rising WREG ring")
                    data_in = f"cland_raw_data_hd_{b}"
                    logic += [f"    wire [{w-1}:0] {data_in};",
                              f"    ot_dp_hd #(.W({w}), .N({raw_hb})) u_hdly_cland_data_{b} (.a({b}), .y({data_in}));"]
                logic += [f"    wire [{w+1}:0] {ring};", f"    wire [{w-1}:0] {landed};",
                          f"    assign {landed} = {ring}[{w-1}:0];",
                          f"    {ring_mod.format(w=w+2)} u_cland_{b} (",
                          f"        .fclk(fclk_in_{b}), {ring_rst}, .d({{{d_ctl}, {data_in}}}), .q({ring}),",
                          f"        .ready(landing_ready_{b}), .fault(landing_fault_{b}));",
                          f"    wire cland_ok_{b} = {ring}[{w}] && landing_ready_{b} && !landing_fault_{b};",
                          f"    wire cland_bad_{b} = landing_fault_{b} || (landing_ready_{b} && {ring}[{w+1}]);"]
                continue
            off = f"{DORMANT_PREFIX}{b}" if cat and f"{DORMANT_PREFIX}{b}" in (cat.get("straps") or {}) else None
            st_r, st_f = (f"landing_ready_raw_{b}", f"landing_fault_raw_{b}") if off else (f"landing_ready_{b}", f"landing_fault_{b}")
            logic += [f"    wire [{w-1}:0] {landed};",
                      f"    {ring_mod.format(w=w)} u_cland_{b} (",
                      f"        .fclk(fclk_in_{b}), {ring_rst}, .d({b}), .q({landed}),",
                      f"        .ready({st_r}), .fault({st_f}));"]
            if off:
                # UNIFY-TOOLS-R3 DORMANT: a copy that leaves this slot spare masks its ring (ready 1, fault 0); 0 cycles,
                # the landed copies (strap 0) see the ring status unchanged
                logic += [f"    wire {st_r}, {st_f};",
                          f"    assign landing_ready_{b} = {st_r} | {off}[0];",
                          f"    assign landing_fault_{b} = {st_f} & ~{off}[0];"]
        if cat:
            logic += self._origin_rtl(tn, cat, ca_raw, body, extra, type_key=key, head=head)
            if self.tstart and self.tstart["type_pins"].get(key, {}).get(START_PIN_OUT):
                # START-TREE: the region start leaves on ONE dedicated pin (fanned out at the die top / to a stage)
                extra.append(f"    output wire {START_PIN_OUT}")
                if face_start:
                    # DIE-KV-32 10-29 face_guard 'shared': cland_start drives the internal ring/landing loads (44-678
                    # on KV io_cor/io_ft/hub_Ei), so the pin takes its OWN face flop u_cland_tstart_o, the same form
                    # as u_cland_fstart_<b> (d = start's D-side, start's raw reset): equal to cland_start every cycle.
                    tstart_raw = self._branch_raw(tn, "tstart", "cland_start_raw")
                    logic.append(f"    ot_dp_landing_relay u_cland_tstart_o (.clk(clk), .rst_raw_n({tstart_raw}), "
                                 f".d(cland_start_d), .q({START_PIN_OUT}));")
                else:
                    logic.append(f"    assign {START_PIN_OUT} = cland_start;")
        if self.dataflow:
            body = self._dataflow_monitor(tn, key, mask, collector_info, extra, logic, body)
        elif active_collector:
            import landing_collector as LC
            # S81-OTHERFAIL-1 11-07: the collector chain walks the plan landing_contract tree (the reset relays' and
            # landing_place.tcl's tree), never a stale landing-table copy (LC.effective_tree)
            collector_info = dict(collector_info, tree=LC.effective_tree(self.types[key], collector_info["tree"]))
            if collector_info["mask"].get("observer"):
                logic.append("    wire cland_up_ready, cland_up_fault;")
            else:extra += ["    output wire cland_up_ready", "    output wire cland_up_fault"]
            if collector_info["mask"]["up_seam"]:
                extra.append("    output wire fclk_out_cland_up")
                logic.append(f"    assign fclk_out_cland_up = {_exp('fclk_out_cland_up')};")
            import landing_tie_children as LTC
            lc = self.types[key].get("clock", {}).get("landing_contract", {})
            use_ports = LTC.seam_use_ports(lc.get("tieable_children"))
            sources, stale_sources = drop_undriven_local_sources(list(collector_info["local_sources"]), logic, extra)
            if stale_sources:
                # C-LANDING-STATUS-UNDRIVEN 11-26: a stale compose-sidecar collector source (bus pruned from the type) has no
                # landed ring here, so its landing_ready_/fault_ wires would be used and never driven (gen_lint rtl_check FAIL)
                self.reset_placements.setdefault(tn, {})["collector_stale_sources"] = stale_sources
                print(f"CLAND-COLLECTOR-STALE {tn}: dropped {len(stale_sources)} sidecar local source(s) without a landed ring: {stale_sources}", flush=True)
            monitor_reset_copies = []
            for ch in collector_info["children"]:
                i=ch["index"]
                extra += [f"    input wire {ch['ready']}", f"    input wire {ch['fault']}"]
                src=dict(ch,name=f"child{i}")
                if ch["seam"]:
                    extra.append(f"    input wire fclk_in_cland_dn_{i}")
                    node=ch.get("node",f"rst_n_t{ch.get('tap',0)}")
                    reset, added, copies = LC.raw_reset(collector_info["tree"], node,
                                                       body+"\n"+"\n".join(logic))
                    logic.extend(added)
                    monitor_reset_copies.extend(copies)
                    mon_p = ", .WNEG(1)" if "fall" in (ring_monitor_edge(self.plan, key),
                                                       ring_monitor_edge(self.plan, tn)) else ""   # QC-SEAMS 12-05
                    logic += [f"    wire [1:0] cland_dn_word_{i};",
                              f"    wire cland_dn_trained_{i}, cland_dn_guard_{i};",
                              f"    ot_dp_clk_landing #(.W(2){mon_p}) u_cland_monitor_{i} (",
                              f"        .fclk(fclk_in_cland_dn_{i}), .clk(clk), .rst_n({reset}),",
                              f"        .d({{{ch['fault']}, {ch['ready']}}}), .q(cland_dn_word_{i}),",
                              f"        .ready(cland_dn_trained_{i}), .fault(cland_dn_guard_{i}));"]
                    use = use_ports.get(i)
                    if use is not None:
                        extra.append(f"    input wire {use}")
                    ready, fault = LTC.qualified_status(
                        f"cland_dn_word_{i}[0] && cland_dn_trained_{i} && !cland_dn_guard_{i}",
                        f"cland_dn_word_{i}[1] || cland_dn_guard_{i}", use)
                    src.update(ready=f"({ready})", fault=f"({fault})")
                else:
                    ready, fault, faces = status_face(logic, i, ch["ready"], ch["fault"], ch.get("xy_um"))
                    monitor_reset_copies.extend(faces)
                    src.update(ready=ready, fault=fault)
                sources.append(src)
            if collector_info["tree"].get("hard"):
                reduction=LC.build_hard_chain(collector_info["tree"],sources)
            else:
                import cbc_rules
                root_node = collector_info.get("collector_root_node", "rst_root_n")
                egress = LC.collector_egress(collector_info["tree"],
                    self.types[key].get("clock", {}).get("landing_contract", {}),
                    root_node, cbc_rules.reset_hop_cap_um())
                reduction=LC.build_local(collector_info["tree"],sources,body+"\n"+"\n".join(logic),
                    root_node=root_node, egress=egress)
            reduction["instances"] = monitor_reset_copies + reduction["instances"]
            logic.extend(reduction["rtl"])
            self.reset_placements.setdefault(tn,{})["collector"]=reduction
            if collector_info["mask"].get("observer"):
                body=gate_observer(body,self.collector["observer"])
                relay=observer_relay(self.collector["observer"])
                if relay:reduction["observer_relay"]=relay
        body, logic = self._local_resets_with_body(tn, key, body, logic)
        # A branch feeding only a local copy does not replace the existing
        # ring-reset fanout implementation or any of its physical sites.
        if raw_graph is None or all(role.startswith("local_reset:") for role in raw_graph.roles):
            self._ring_reset_fan(tn, key, logic, body)
        if raw_graph is not None:
            self.reset_placements[tn]["literal_raw_branches"] = raw_graph.validate(body + "\n" + "\n".join(logic))
        head = _append_ports(tn, head, extra)
        self.emitted_types.add(tn)
        logic_text = "\n".join(logic)

        def landed_ok(m):   # gen_rtl.wrapper landed:<bus>: true only while the bus's own ring is ready and fault-free
            b = m.group(1)
            if not re.search(rf"\.ready\((?:landing_ready_{b}|landing_ready_raw_{b})\)", logic_text):
                raise LandingError(f"{tn}.{b}: landed:{b} is bound, but the bus has no landing ring here")
            return f"    wire landed_ok_{b} = landing_ready_{b} && !landing_fault_{b};"
        body = re.sub(r"^    wire landed_ok_(\w+) = 1'b1;$", landed_ok, body, flags=re.M)
        emitted = head + marker + logic_text + "\n" + body
        return self._regional_origin_source(tn, key, emitted)

    def _regional_origin_source(self, tn, key, text):
        """Default-OFF selected TT_C source event; never grants global/physical credit."""
        cfg = self.types[key].get('clock', {}).get('landing_regional_origin')
        if not cfg or not cfg.get('enabled', False):
            return text
        if tn != 'tt_ctlm' or key != 'tt_ctlm':
            raise LandingError('regional START event supports only the selected existing tt_ctlm type')
        model_path = Path(cfg['model_file'])
        if not model_path.is_absolute():
            raise LandingError('regional START model_file must identify the exact absolute frozen snapshot')
        data = model_path.read_bytes()
        if hashlib.sha256(data).hexdigest() != cfg['model_sha256']:
            raise LandingError('regional START model content differs from its paired source event')
        from tt_regional_origin.generated_adapter import apply_generated_type
        emitted, rec = apply_generated_type(tn, text, json.loads(data), enabled=True)
        placements = self.reset_placements.setdefault(tn, {})
        rec['original_count_origin'] = placements.get('count_origin')
        placements['count_origin'] = rec
        # Existing source verifiers/land_slots must explicitly consume this new
        # kind; retaining pending consumers prevents a local source transform
        # from masquerading as a complete global reset/clock derivation.
        self.__dict__.setdefault('regional_source_pending', {})[tn] = rec['pending_consumers']
        return emitted

    def _origin_clock_port(self, tn, role, head, type_key=None):
        key = type_key or tn
        typ = getattr(self, 'types', {}).get(key, {})
        chosen = typ.get('clock', {}).get('landing_origin_clock_port')
        if chosen is None:
            return 'clk'
        if (not isinstance(chosen, str) or not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', chosen)
                or not getattr(self, 'ca', None) or getattr(self, 'strap', None)
                or role[0] != 'child' or role[1] != START_PIN_IN):
            raise LandingError(f'{tn}: landing_origin_clock_port requires a dedicated parameter START child')
        import schema
        P = schema.Plan(self.plan, getattr(self, "plan_path", None))
        grid = schema.tap_grid(P, key)
        cores = schema.core_taps(P, key)
        canonical = lambda n: re.sub(r'\[0\]$', '', n.lstrip('\\'))
        names = [canonical(n) for n, *_ in grid + cores]
        if len(names) != len(set(names)):
            raise LandingError(f'{tn}: primary clock tap canonical root collision')
        # The generator's actual primary inventories are authoritative. A name
        # resembling clk_tN is not a role; explicit secondary/forwarded roles
        # and data ports cannot overlap the selected primary interface.
        forbidden = {canonical(e['port']) for e in typ.get('clock', {}).get('edge_clocks', [])}
        forbidden.update(canonical(p['name']) for p in typ.get('pads', []))
        forbidden.update(canonical(p['name']) for p in typ.get('clock', {}).get('landing_contract', {}).get('pins', [])
                         if p.get('kind') == 'clock')
        forbidden.update(canonical(p['name']) for p in typ.get('clock', {}).get('taps', [])
                         if p.get('kind') == 'landed' or p.get('forwarded') or p.get('clock_domain', 'clk') != 'clk')
        forbidden.update(canonical(p['name']) for p in typ.get('buses', []))
        forbidden.update(canonical(p['name'] + suffix) for p in typ.get('ft_slots', []) for suffix in ('_i', '_o'))
        if chosen not in names or chosen in forbidden:
            raise LandingError(f'{tn}: origin clock {chosen} is not an unambiguous primary Plan tap')
        selected_core = [tp for n, _x, _y, tp in cores if n == chosen]
        if selected_core and typ.get('clock', {}).get('native_domains') is not None:
            import native_clock_domains as NCD
            actual = NCD.contract(P, key)
            for tp in selected_core:
                members = tp.get('core_group', {}).get('members')
                roots = {root for (inst, _module, pin), root in actual['macro_pins'].items()
                         if (any(m['inst'] == inst and m['pin'] == pin for m in members) if members
                             else tp['name'] in (inst, inst + '.' + pin))}
                if roots != {actual['core_root']}:
                    raise LandingError(f'{tn}: selected core tap is not on the actual primary native root')
        if not isinstance(head, str):
            raise LandingError(f'{tn}: origin clock requires the actual emitted RTL input header')
        clean = re.sub(r'//[^\n]*|/\*.*?\*/', '', head, flags=re.S)
        module = re.search(r'\bmodule\s+[A-Za-z_]\w*\s*\(', clean)
        if module is None:
            raise LandingError(f'{tn}: origin clock needs the emitted ANSI header')
        ports, direction, width = [], None, ''
        ident = r'(\\[^\s,]+|[A-Za-z_][A-Za-z0-9_$]*)'
        for token in clean[module.end():].split(','):
            match = re.fullmatch(r'\s*(input|output|inout)\s+(?:(?:wire|reg|logic|signed|unsigned)\s+)*(\[[^\]]*\]\s*)?' + ident + r'\s*', token)
            if match:
                direction, width, name = match.group(1), match.group(2) or '', match.group(3)
            else:
                match = re.fullmatch(r'\s*' + ident + r'\s*', token)
                if not match or direction is None:
                    raise LandingError(f'{tn}: cannot prove scalar origin clock input from emitted header')
                name = match.group(1)
            ports.append((canonical(name), name.lstrip('\\'), direction, width))
        primary_ports = [n for n, _raw, _d, _w in ports if n in names]
        if len(primary_ports) != len(set(primary_ports)):
            raise LandingError(f'{tn}: emitted clock/port canonical root collision')
        if [(d, w) for _n, raw, d, w in ports if raw == chosen] != [('input', '')]:
            raise LandingError(f'{tn}: origin clock {chosen} is not an existing scalar INPUT in emitted RTL')
        return chosen

    TX_RAW_WARN_UM = 800.0    # a generator-placed flop pair longer than this is reported (WARN, never blocking)
    # FABLE-TYPES-QC-WEST cause A: one raw-reset wire may not run farther than this.  C-TXRAW-REACH (QC-R3-SCCLK 11-29): was
    # 600 um, so a tx flop whose nearest raw copy sat 405-600 um away got NO midpoint relay while its own RELAY-TX stages (same
    # rule, limit LOCAL_RESET_REACH_UM) did: QC 77f2 bind 11 types direct 474-599 um (slw_sc_v3 576.7 um placed 602 um,
    # AUTO-GEOM r2r u_cland_rst_x_fw_fe_p1_i/q -> u_cland_rstart_tx; slw_sc_v1 cl5e017c6f 598.7; hc2 x3, hc0 x6).  One reach rule.
    TX_RAW_RELAY_UM = LOCAL_RESET_REACH_UM

    def _tx_raw(self, tn, key, raw, ca_raw, raw_logic, pin="cland_rstart_out", sfx="", at=None, limit=None):
        """FABLE-TYPES-QC-WEST cause A (-162..-276 ps): the tx flop u_cland_rstart_tx sits at the cland_rstart_out pin, and
        its raw reset used to be the FIRST raw copy in dict order (1.3-1.4 mm away).  Use the raw copy nearest to that pin;
        when even that copy is over TX_RAW_RELAY_UM away add a chain of ceil(d / TX_RAW_RELAY_UM) - 1 ot_dp_rrelay stages
        evenly spaced between the copy and the pin, so every hop is <= TX_RAW_RELAY_UM (each stage is a reset level: one more
        cycle of assertion/release, no lane effect).  The stage that drives the tx flop keeps the name u_cland_rst_tx<sfx>
        (net cland_reset_tx<sfx>); the earlier stages are u_cland_rst_tx<sfx>_s<i> (C-TXRAW-REACH chain, QC-R3-SCCLK 11-29:
        one midpoint relay left 810+ um runs over reach, st_a 934.8 um -> hop 467.4).  Unknown pin or copy sites leave the
        raw unchanged."""
        pins = list(self.types.get(key, {}).get("pins", [])) + list(
            self.types.get(key, {}).get("clock", {}).get("landing_contract", {}).get("pins", []))
        tx = next((p.get("xy_um") for p in pins if p.get("name") == pin and p.get("xy_um")), None)
        if at is not None:   # RELAY-TX-STAGES: a stage flop at a plan relay site, not at the tx pin
            tx = list(at)
        if tx is None:   # plan bus form: pin on a face, window centre (same rule as the ring receiver site)
            t = self.types.get(key, {})
            bus = next((b for b in t.get("buses", []) if b.get("name") == pin), None)
            if bus and bus.get("face") in ("E", "W", "N", "S") and bus.get("window_um") and t.get("outline_um"):
                tw, th = t["outline_um"]; at = sum(bus["window_um"]) / 2; f = bus["face"]
                tx = [0 if f == "W" else tw, at] if f in "EW" else [at, 0 if f == "S" else th]
        if tx is None:
            return raw
        rp = self.reset_placements.get(tn, {})
        sites = {}
        for b, name in ca_raw.items():
            xy = (rp.get(b) or {}).get("xy_um")
            if xy is not None and name not in sites:
                sites[name] = xy
        if not sites:
            return raw
        dist = lambda xy: abs(xy[0] - tx[0]) + abs(xy[1] - tx[1])
        best = min(sites, key=lambda n: dist(sites[n]))
        if raw in sites and dist(sites[raw]) <= dist(sites[best]):
            best = raw
        d = dist(sites[best])
        rec = dict(raw=best, dist_um=round(d, 3), tx_xy=list(tx), first_copy=raw, relay=False)
        reach = limit if limit is not None else self.TX_RAW_RELAY_UM
        own = (self.types.get(key) or {}).get("landing_tx_raw_reach_um")   # KV-TX300: opt-in, only tightens
        if own is not None:
            reach = min(reach, float(own))
        nst = tx_raw_stages(d, reach)
        if nst:
            src = sites[best]
            xys = [[round(src[0] + (tx[0] - src[0]) * i / (nst + 1), 3), round(src[1] + (tx[1] - src[1]) * i / (nst + 1), 3)]
                   for i in range(1, nst + 1)]
            prev = best
            for i in range(1, nst + 1):
                last = i == nst
                inst = f"u_cland_rst_tx{sfx}" if last else f"u_cland_rst_tx{sfx}_s{i}"
                net = f"cland_reset_tx{sfx}" if last else f"cland_reset_tx{sfx}_s{i}"
                raw_logic.extend([f"    wire {net};", f"    ot_dp_rrelay {inst} (.clk(clk), .d({prev}), .q({net}));"])
                prev = net
            rec.update(relay=True, relay_xy_um=xys[-1] if nst > 1 else xys[0], relay_net=prev, relay_stages=nst,
                       relay_chain_xy_um=xys)
            best = prev
        hop = d / (nst + 1)
        rec["hop_um"] = round(hop, 3)
        if hop > (limit if limit is not None else self.TX_RAW_WARN_UM):   # WARN only (owner: no new blocking gates)
            rec["warn"] = f"{tn}: tx raw-reset hop {hop:.0f} um > {self.TX_RAW_WARN_UM:.0f} um"
            import sys
            print("WARN clock_landings " + rec["warn"], file=sys.stderr)
        self.reset_placements.setdefault(tn, {}).setdefault("count_origin", {})["tx_raw" + sfx] = rec
        return best

    def _origin_rtl(self, tn, cat, ca_raw, body, extra, type_key=None, head=None):
        """The region's count origin: root = ot_dp_landing_root (fixed settle count), child = ot_dp_landing_origin on
        the start-tree port (3-FF sync of the parent's forwarded start, edge/PAD from the bind).  Its raw reset is the
        timed local raw-reset relay of the tree bus (child) / of a landed input or tap 0 (root), never START-gated.
        Intra-region relay (ASK 3): the origin partition of a multi-partition region adds the tx flop u_cland_rstart_tx
        -> cland_rstart_out; a relay partition's start is the rx flop u_cland_rstart_rx on cland_rstart_in."""
        role = cat["role"]
        origin_clock = self._origin_clock_port(tn, role, head, type_key)
        raw_logic = []
        raw_fallback = None

        def local_raw(what):
            nonlocal raw_fallback
            # KV-SINKBINS 11-25: the origin's raw reset is the plan's clock.landing_origin_raw when recorded, else (legacy plans,
            # unchanged binds) the first visited ring node; origin_raw.pick_origin_raw documents the order-free rule and the check
            from origin_raw import KEY as _ORIGIN_RAW_KEY, pick_origin_raw as _pick_origin_raw
            _t = (getattr(self, "types", None) or {}).get(type_key or tn) or {}
            _ck = _t.get('clock') or {}
            _pr = _ck.get(_ORIGIN_RAW_KEY)
            _rp = self.reset_placements.get(tn, {})
            _oxy = plan_origin_xy(_t) if _t.get('outline_um') else None
            # empty / unknown candidates: only a plan that records landing_origin_raw gets the nearest-tree-node fallback (unrecorded plans keep rst_n_t0)
            _fb = [(f'rst_n_t{i}', tuple(xy)) for i, xy in enumerate(ring_taps(self.plan, type_key or tn))] if (_pr and _t.get('outline_um')) else None
            raw, _how = _pick_origin_raw([(n, (_rp.get(b) or {}).get('xy_um')) for b, n in ca_raw.items()], _oxy, _pr, legacy_first=True, fallback=_fb)
            if _how == 'fallback-nearest':
                import sys
                print(f'WARN clock_landings {tn}: no input ring reset node; {_ORIGIN_RAW_KEY} {_pr} -> nearest tree node {raw}', file=sys.stderr)
            if _how == 'plan-unknown':
                import sys
                print(f'WARN clock_landings {tn}: {_ORIGIN_RAW_KEY} {_pr} is not an input ring reset node; using {raw}', file=sys.stderr)
            if raw is None:
                if raw_fallback is not None:return raw_fallback
                m = re.search(r"ot_dp_(?:r(gate|relay)|head_raw_export_pair)\s+\w+\s*\([^;]*?\.d\(([^)]+)\)[^;]*?\.q\((rst_n_t0)\)"
                              r"(?:,\s*\.export_q\(\w+\))?\);", body)
                raw = m.group(3) if m else ("rst_n" if re.search(r"\bwire rst_n = arst_n;", body) else None)
                if raw == "rst_n":
                    # AUTOBUILD-PIPE-5 10-31: hard wrapper -- the origin's raw reset through one clk pin register
                    raw = "cland_origin_reset"
                    raw_logic.extend(["    wire " + raw + ";",
                        "    ot_dp_rrelay u_cland_origin_rst (.clk(clk), .d(rst_n), .q(cland_origin_reset));"])
                if m and m.group(1) == "gate":
                    # The count origin/relay must release before START.  Match the
                    # tap's parent and depth without inheriting its START gate.
                    raw = "cland_origin_reset"
                    raw_logic.extend(["    wire " + raw + ";",
                        f"    ot_dp_rrelay u_cland_origin_rst (.clk(clk), .d({m.group(2)}), .q({raw}));"])
                if raw is None:
                    raise LandingError(f"{tn}: {what} needs a timed raw reset relay (rst_n_t0) or delivered rst_n")
                raw_fallback = raw
            return raw
        if role[0] == "relay":
            raw = local_raw("start relay rx")
            raw = self._branch_raw(tn, "origin", raw)
            self.reset_placements.setdefault(tn, {})["count_origin"] = dict(kind="relay", raw_reset=raw, stages=role[-1])
            extra.append("    input wire cland_rstart_in")
            if getattr(self, "types", {}).get(type_key or tn, {}).get("landing_relay_start_copy", False):
                # Same D and raw reset as the existing rx flop: private export Qs
                # equal cland_start on every edge, with zero count-frame change.
                raw_logic += ["    assign cland_start_d = cland_rstart_in;",
                              f"    assign cland_start_raw = {raw};"]
            # FAM-QC-HCST: with start copies every writer START takes cland_start_d, so under share_trunk nothing reads the
            # rx Q; synthesis then drops u_cland_rstart_rx and global_place stops "OT_CLAND no mapped cells found under
            # u_cland_rstart_rx" (slw_hc3 pvfd488b8f a4).  Keep the one flop, as the writer START stages are kept.
            keep = '(* keep = "true" *) ' if getattr(self, "types", {}).get(type_key or tn, {}).get("landing_relay_start_copy", False) else ""
            # RELAY-RX-STAGES: n kept same-clock relay stages between the pin and the rx flop; each takes the raw copy nearest its
            # plan site (relay_sites u_cland_rstart_rx_p<i>/q), as the tx stages do; no site = the rx raw
            rx_d, T_ = "cland_rstart_in", (getattr(self, "types", {}).get(type_key or tn) or {})
            # RX-PIN-PLAIN (HEAD-WEST 11-24, opt-in landing_relay_rx_pin_plain): the first rx stage u_cland_rstart_rx_p0 is the
            # pin register of cland_rstart_in.  As ot_dp_landing_relay its synchronous raw reset is an AND in front of the D, so
            # the port loads logic (face_guard 'unregistered', hd_lep0N_w run-1).  Plain, it is a bare flop like the arst_n /
            # start_i pin registers: same stage count (0 cycles, same count frame); the sender's rstart_out is a reset flop, so the
            # stage holds 0 through reset and every later stage keeps its raw reset.  Needs >= 1 rx stage.
            plain0 = T_.get("landing_relay_rx_pin_plain", False)
            if not isinstance(plain0, bool):
                raise LandingError(f"{tn}: landing_relay_rx_pin_plain must be a boolean")
            if plain0 and _relay_rx_extra_stages(T_) < 1:
                raise LandingError(f"{tn}: landing_relay_rx_pin_plain needs landing_relay_rx_stages >= 1")
            for i in range(_relay_rx_extra_stages(T_)):
                site = (T_.get("relay_sites") or {}).get(f"u_cland_rstart_rx_p{i}/q")
                if plain0 and i == 0:
                    raw_logic += ["    wire cland_rstart_rx_p0;",
                                  f'    (* keep = "true" *) ot_dp_rrelay u_cland_rstart_rx_p0 (.clk(clk), .d({rx_d}), .q(cland_rstart_rx_p0));']
                    rx_d = "cland_rstart_rx_p0"
                    continue
                rawp = raw if site is None else self._tx_raw(tn, type_key or tn, raw, ca_raw, raw_logic, sfx=f"_rxp{i}", at=site,
                                                             limit=LOCAL_RESET_REACH_UM)
                raw_logic += [f"    wire cland_rstart_rx_p{i};",
                              f'    (* keep = "true" *) ot_dp_landing_relay u_cland_rstart_rx_p{i} (.clk(clk), .rst_raw_n({rawp}), '
                              f".d({rx_d}), .q(cland_rstart_rx_p{i}));"]
                rx_d = f"cland_rstart_rx_p{i}"
            if rx_d != "cland_rstart_in":
                raw_logic = [ln.replace("assign cland_start_d = cland_rstart_in;", f"assign cland_start_d = {rx_d};") for ln in raw_logic]
            return raw_logic + [f"    {keep}ot_dp_landing_relay u_cland_rstart_rx (.clk(clk), .rst_raw_n({raw}), .d({rx_d}), "
                    f".q(cland_start));"]
        if role[0] == "rolestrap":
            logic, raw = self._origin_rolestrap_rtl(tn, role, ca_raw, extra, local_raw, raw_logic)
        elif role[0] == "strap":
            logic, raw = self._origin_strap_rtl(tn, role, ca_raw, extra, local_raw)
        elif role[0] == "child":
            b = role[1]
            if b == START_PIN_IN:
                # START-TREE: the parent's start on the dedicated start pin; raw reset = a local timed relay
                raw, p_start = local_raw("start-tree origin"), START_PIN_IN
                extra.append(f"    input wire {START_PIN_IN}")
            else:
                raw, p_start = ca_raw.get(b), f"cland_fstart_in_{b}"
            if raw is None:
                raise LandingError(f"{tn}: start-tree bus {b} is not a landed input of this type")
            self.reset_placements.setdefault(tn, {})["count_origin"] = dict(kind="child", tree_bus=b, raw_reset=raw,
                                                                         edge_fall=role[2], pad=role[3])
            if getattr(self, 'types', {}).get(type_key or tn, {}).get('clock', {}).get('landing_origin_clock_port') is not None:
                self.reset_placements[tn]['count_origin']['clock_port'] = origin_clock
            logic = [f"    ot_dp_landing_origin #(.PAD({role[3]}), .EDGE_FALL({int(role[2])})) u_cland_origin (",
                     f"        .clk({origin_clock}), .rst_raw_n({raw}), .p_start({p_start}), .start(cland_start));"]
        else:
            raw = local_raw("root count origin")
            self.reset_placements.setdefault(tn, {})["count_origin"] = dict(kind="root", raw_reset=raw, settle=role[1])
            if self.strap:
                logic = [f"    ot_dp_landing_root #(.SETTLE({role[1]})) u_cland_origin (.clk(clk), .rst_raw_n({raw}), "
                         ".start(cland_start), .start_d(cland_start_d));", f"    assign cland_start_raw = {raw};"]
            else:
                # DIE-HEAD-31: parameter form has no FSTART face flop; the root's start_d (a driven OUTPUT) is still bound to
                # its own declared net so every master port is connected (port_bind_gate nested check), no tie/exemption
                logic = ["    wire cland_start_d;  // D-side of cland_start (no FSTART face flop in the parameter form)",
                         f"    ot_dp_landing_root #(.SETTLE({role[1]})) u_cland_origin (.clk(clk), .rst_raw_n({raw}), "
                         ".start(cland_start), .start_d(cland_start_d));"]
        if cat.get("relay_tx"):
            self.reset_placements[tn]["count_origin"]["relay_tx"] = True
            extra.append("    output wire cland_rstart_out")
            raw0 = raw
            raw = self._tx_raw(tn, type_key or tn, raw, ca_raw, raw_logic)
            # RELAY-TX-STAGES: n same-clock relay stages between the origin start and the tx flop(s); same raw reset as the tx flop
            tx_d = "cland_start"
            for i in range(_relay_tx_extra_stages(getattr(self, "types", {}).get(type_key or tn))):
                # r713 (SONNET-FIX-QC 11-19): a stage takes its raw reset from the raw copy nearest ITS plan site (relay_sites
                # u_cland_rstart_tx_p<i>/q), via a midpoint reset relay when that copy is over LOCAL_RESET_REACH_UM away; no site = tx raw
                site = ((getattr(self, "types", {}).get(type_key or tn) or {}).get("relay_sites") or {}).get(f"u_cland_rstart_tx_p{i}/q")
                rawp = raw if site is None else self._tx_raw(tn, type_key or tn, raw0, ca_raw, raw_logic, sfx=f"_p{i}", at=site,
                                                             limit=LOCAL_RESET_REACH_UM)
                logic.append(f"    wire cland_rstart_p{i};")
                logic.append(f"    ot_dp_landing_relay u_cland_rstart_tx_p{i} (.clk(clk), .rst_raw_n({rawp}), .d({tx_d}), "
                             f".q(cland_rstart_p{i}));")
                tx_d = f"cland_rstart_p{i}"
            logic.append(f"    ot_dp_landing_relay u_cland_rstart_tx (.clk(clk), .rst_raw_n({raw}), .d({tx_d}), "
                         f".q(cland_rstart_out));")
            for pin, sfx in relay_tx_extra(getattr(self, "types", {}).get(type_key or tn)):
                # one tx flop per extra pin (a relay piece on the other side of the origin piece): same D, own nearest raw
                extra.append(f"    output wire {pin}")
                rawx = self._tx_raw(tn, type_key or tn, raw0, ca_raw, raw_logic, pin=pin, sfx=sfx)
                logic.append(f"    ot_dp_landing_relay u_cland_rstart_tx{sfx} (.clk(clk), .rst_raw_n({rawx}), "
                             f".d({tx_d}), .q({pin}));")
        if self.tstart and self.tstart.get("reset_wave") and RAW_RESET_PIN_OUT in self.tstart["type_pins"].get(type_key or tn,{}):
            extra.append(f"    output wire {RAW_RESET_PIN_OUT}")
            # DIE-KV-32 10-29: the face flop is an ot_dp_rrelay instance driving the port alone (a kept reg aliased
            # to the port left a BUF onto the kept wire = 1 extra load, face_guard 'shared'); same flop, same D.
            logic.append(f"    ot_dp_rrelay u_cland_raw_reset_o (.clk(clk), .d({raw}), .q({RAW_RESET_PIN_OUT}));")
        return raw_logic + logic

    def _origin_rolestrap_rtl(self, tn, role, ca_raw, extra, local_raw, raw_logic):
        """UNIFY-TOOLS ROLE-STRAP: one type for the origin and the relay copies of a region.  The origin hardware is the
        strap origin (ot_dp_landing_origin_s, as _origin_strap_rtl) on cland_start_org; the relay rx flop
        u_cland_rstart_rx (as the relay role) on cland_start_rly; the static strap_ca_relay picks the copy's start, its
        D-side (relay: cland_rstart_in, as landing_relay_start_copy) and its raw reset BEFORE every flop that uses them
        (same pattern as strap_ca_root).  The unused start pin of a copy is tied 0 at the parent.  0 data cycles: the
        relay copy's start is the rx flop Q (RELAY_STAGES after its origin) exactly as in the relay type."""
        _, org_role, stages = role
        if org_role[0] != "strap":
            raise LandingError(f"{tn}: role strap needs a strap-form origin (child origin copies), got {org_role[0]}")
        rraw = self._branch_raw(tn, "origin", local_raw("start relay rx"))
        extra.append("    input wire cland_rstart_in")
        extra.append("    input wire strap_ca_relay")   # SCALAR_STRAPS
        logic, oraw = self._origin_strap_rtl(tn, org_role, ca_raw, extra, local_raw,
                                             names=("cland_start_org", "cland_start_org_d", "cland_start_org_raw"))
        rec = self.reset_placements[tn]["count_origin"]
        self.reset_placements[tn]["count_origin"] = dict(rec, kind="rolestrap", origin_kind=rec["kind"],
                                                       relay=dict(raw_reset=rraw, stages=stages, rx="u_cland_rstart_rx"))
        raw_logic.append("    wire cland_start_org, cland_start_org_d, cland_start_org_raw, cland_start_rly;")
        # ROLESTRAP-RX-STAGES (QC-FWV1-F51 11-25, slw_fw_v1 clf51c11d8 -116..-142 ps + face_guard shared on cland_rstart_in):
        # the relay copy's D-side was the raw pin, so cland_rstart_in fed the rx flop AND (through the strap mux) every writer
        # START stage 0 / FSTART copy, up to ~1.1 mm in one cycle.  landing_relay_rx_stages = n (+ landing_relay_rx_pin_plain)
        # now applies to the rolestrap form exactly as to the relay form: n kept stages u_cland_rstart_rx_p<i> between the pin
        # and the rx flop, each on the raw copy nearest its plan site relay_sites u_cland_rstart_rx_p<i>/q; the relay D-side is
        # the last stage, so the pin loads p0 only.  The bind counts the stages on relay copies only (count_align_bind rx:<part>);
        # the origin copies tie the pin 0 and never read the chain.  Absent key = byte-identical RTL.
        T_ = getattr(self, "types", {}).get(tn) or {}
        plain0 = T_.get("landing_relay_rx_pin_plain", False)
        if not isinstance(plain0, bool):
            raise LandingError(f"{tn}: landing_relay_rx_pin_plain must be a boolean")
        n_rx = _relay_rx_extra_stages(T_)
        if plain0 and n_rx < 1:
            raise LandingError(f"{tn}: landing_relay_rx_pin_plain needs landing_relay_rx_stages >= 1")
        rx_d = "cland_rstart_in"
        for i in range(n_rx):
            site = (T_.get("relay_sites") or {}).get(f"u_cland_rstart_rx_p{i}/q")
            if plain0 and i == 0:
                logic += ["    wire cland_rstart_rx_p0;",
                          f'    (* keep = "true" *) ot_dp_rrelay u_cland_rstart_rx_p0 (.clk(clk), .d({rx_d}), .q(cland_rstart_rx_p0));']
            else:
                rawp = rraw if site is None else self._tx_raw(tn, tn, rraw, ca_raw, raw_logic, sfx=f"_rxp{i}", at=site,
                                                              limit=LOCAL_RESET_REACH_UM)
                logic += [f"    wire cland_rstart_rx_p{i};",
                          f'    (* keep = "true" *) ot_dp_landing_relay u_cland_rstart_rx_p{i} (.clk(clk), .rst_raw_n({rawp}), '
                          f".d({rx_d}), .q(cland_rstart_rx_p{i}));"]
            rx_d = f"cland_rstart_rx_p{i}"
        if n_rx:
            self.reset_placements[tn]["count_origin"]["relay"]["rx_stages"] = n_rx
        logic += [f"    ot_dp_landing_relay u_cland_rstart_rx (.clk(clk), .rst_raw_n({rraw}), .d({rx_d}), "
                  ".q(cland_start_rly));",
                  "    assign cland_start = strap_ca_relay ? cland_start_rly : cland_start_org;",
                  f"    assign cland_start_d = strap_ca_relay ? {rx_d} : cland_start_org_d;",
                  f"    assign cland_start_raw = strap_ca_relay ? {rraw} : cland_start_org_raw;"]
        return logic, oraw

    def _origin_strap_rtl(self, tn, role, ca_raw, extra, local_raw, names=("cland_start", "cland_start_d", "cland_start_raw")):
        """MESO-STRAP-1 strap origin: ot_dp_landing_origin_s (strap_ca_pad / strap_ca_efall), the parent's forwarded
        start and the child raw reset chosen by strap_ca_tsel among the copies' tree buses. Each tree bus has its own
        origin sampler; static selection follows those samplers (out-of-range values take the last bus). An optional
        root counter is chosen by strap_ca_root. The
        raw reset of each choice is exactly the parameter form's (child: the tree bus's timed relay; root: local_raw)."""
        _, tbs, padw, settle, root = role
        copy_export = getattr(self, "types", {}).get(tn, {}).get("clock", {}).get("landing_origin_export_copy", False)
        fwd_param = ", .FWD_COPY(1)" if copy_export else ""
        ca_raw = dict(ca_raw)
        if START_PIN_IN in tbs:
            # START-TREE: the dedicated start pin is one of the choices; its raw reset is a local timed relay
            # DIE-KV-58 10-31 (GEOM-93 r2r): a plan landing_raw_branches consumer "origin" gives the START-TREE strap
            # origin a literal same-depth copy of its raw reset placed next to it (as the relay role already does);
            # absent = the first landed input's raw (byte-identical default)
            ca_raw[START_PIN_IN] = self._branch_raw(tn, "origin", local_raw("start-tree origin"))
            extra.append(f"    input wire {START_PIN_IN}")

        def pin(b):
            return START_PIN_IN if b == START_PIN_IN else f"cland_fstart_in_{b}"
        for b in tbs:
            if b not in ca_raw:
                raise LandingError(f"{tn}: start-tree bus {b} is not a landed input of this type")
        extra.append(f"    input wire [{padw-1}:0] strap_ca_pad")
        extra.append("    input wire strap_ca_efall")   # SCALAR_STRAPS
        logic = []
        multi = len(tbs) > 1
        if multi:
            tsw = (len(tbs) - 1).bit_length()
            extra.append(f"    input wire [{tsw-1}:0] strap_ca_tsel")
            def sel(names):
                e = names[-1]
                for i in range(len(names) - 2, -1, -1):
                    e = f"(strap_ca_tsel == {tsw}'d{i}) ? {names[i]} : {e}"
                return e
            raw = "cland_oraw"
            logic += [f"    wire cland_oraw = {sel([ca_raw[b] for b in tbs])};"]
        else:
            p_start, raw = pin(tbs[0]), ca_raw[tbs[0]]
        n_start, n_start_d, n_raw = names
        start = n_start
        if root:
            extra.append("    input wire strap_ca_root")   # SCALAR_STRAPS
            rraw = local_raw("root count origin")
            # FSTART face flops of a root+child type: the static strap select picks the D-side and the raw reset
            # BEFORE the flop (never on the port net)
            logic += ["    wire cland_start_child, cland_start_root, cland_start_child_d, cland_start_root_d;",
                      f"    wire cland_raw_sel = strap_ca_root ? {rraw} : {raw};",
                      f"    ot_dp_landing_root #(.SETTLE({settle})) u_cland_root (.clk(clk), .rst_raw_n({rraw}), "
                      ".start(cland_start_root), .start_d(cland_start_root_d));",
                      f"    assign {n_start} = strap_ca_root ? cland_start_root : cland_start_child;",
                      f"    assign {n_start_d} = strap_ca_root ? cland_start_root_d : cland_start_child_d;",
                      f"    assign {n_raw} = cland_raw_sel;"]
            start, start_d, raw_used = "cland_start_child", "cland_start_child_d", "cland_raw_sel"
        else:
            raw_used, start_d = raw, n_start_d
            logic.append(f"    assign {n_raw} = {raw};")
        if multi:
            # Each START owns its sampler. Static selection follows both registered and D-side taps,
            # preserving the dedicated forwarded START face flop's existing zero-cycle contract.
            starts = [f"cland_start_t{i}" for i in range(len(tbs))]
            starts_d = [f"cland_start_t{i}_d" for i in range(len(tbs))]
            logic.append(f"    wire {', '.join(starts + starts_d)};")
            for i, b in enumerate(tbs):
                logic += [f"    ot_dp_landing_origin_s #(.PADW({padw}){fwd_param}) u_cland_origin_t{i} (",
                          f"        .clk(clk), .rst_raw_n({ca_raw[b]}), .p_start({pin(b)}), .strap_efall(strap_ca_efall), "
                          f".strap_pad(strap_ca_pad), .start({starts[i]}), .start_d({starts_d[i]}));"]
            logic += [f"    assign {start} = {sel(starts)};", f"    assign {start_d} = {sel(starts_d)};"]
        else:
            logic += [f"    ot_dp_landing_origin_s #(.PADW({padw}){fwd_param}) u_cland_origin (",
                      f"        .clk(clk), .rst_raw_n({raw}), .p_start({p_start}), .strap_efall(strap_ca_efall), "
                      f".strap_pad(strap_ca_pad), .start({start}), .start_d({start_d}));"]
        self.reset_placements.setdefault(tn, {})["count_origin"] = dict(kind="strap", tree_buses=list(tbs), padw=padw,
                                                                     root=bool(root), raw_reset=raw_used,
                                                                     **({"per_bus_origins": [f"u_cland_origin_t{i}" for i in range(len(tbs))]} if multi else {}))
        return logic, raw_used

    def _status_input_stages(self, tn, key, ins, local_outs, collect, logic, faced_in=None):
        """DIE-HEAD-38 R2 (plan clock.landing_status_input_stages, opt-in): n registered 1-input status relays
        u_cland_sin_<target>_<ring>_<k> on ONE ring's ready/fault (agg: cland_ok/cland_bad) before the N-input
        collect of <target>, so a collect fed from opposite faces is no longer one long hop.  ready (AND) and fault
        (OR) stay monotone; that input's status is observed n cycles later; 0 data cycles.
        OPUS-FIX-HEAD-LEP0N-R8 11-22: target agg may also name a same-region status input (faced_in: its face flop
        q pair), so a face pin far from the aggregate (a type_split cut face) is relayed like a ring."""
        faced_in = faced_in or {}
        cfg = self.types[key].get("clock", {}).get("landing_status_input_stages")
        res = dict(agg={}, local={}, record={})
        if cfg is None:
            return res
        if not isinstance(cfg, dict) or not cfg:
            raise LandingError(f"{tn}: landing_status_input_stages must be a non-empty object")
        for tgt, rings in sorted(cfg.items()):
            if tgt != "agg" and tgt not in local_outs:
                raise LandingError(f"{tn}: landing_status_input_stages target {tgt} is not 'agg' or a local status output")
            if not isinstance(rings, dict) or not rings:
                raise LandingError(f"{tn}: landing_status_input_stages.{tgt} must name landed input rings")
            for ring, stages in sorted(rings.items()):
                face = tgt == "agg" and ring not in ins and ring in faced_in
                if ring not in ins and not face:
                    raise LandingError(f"{tn}: landing_status_input_stages.{tgt}.{ring} is not a landed input ring")
                if not isinstance(stages, list) or not stages:
                    raise LandingError(f"{tn}: landing_status_input_stages.{tgt}.{ring} needs >= 1 stage")
                cur = ((tuple(faced_in[ring]) if face else (f"cland_ok_{ring}", f"cland_bad_{ring}")) if tgt == "agg"
                       else (f"landing_ready_{ring}", f"landing_fault_{ring}"))
                for k, s in enumerate(stages):
                    xy = s.get("xy_um") if isinstance(s, dict) else None
                    if (not isinstance(xy, list) or len(xy) != 2 or
                            any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in xy)):
                        raise LandingError(f"{tn}: landing_status_input_stages.{tgt}.{ring}[{k}] needs finite xy_um")
                    ro, fo = f"cland_sin_r_{ident(tgt)}_{ident(ring)}_{k}", f"cland_sin_f_{ident(tgt)}_{ident(ring)}_{k}"
                    logic.append(f"    wire {ro}, {fo};")
                    collect(f"u_cland_sin_{ident(tgt)}_{ident(ring)}_{k}", 1, cur[0], cur[1], ro, fo)
                    cur = (ro, fo)
                (res["agg"] if tgt == "agg" else res["local"].setdefault(tgt, {}))[ring] = cur
                res["record"].setdefault(tgt, {})[ring] = dict(stages=len(stages), status_cycles_added=len(stages),
                                                               data_cycles_added=0)
        return res

    def _status_anchor_check(self, tn, key, stages):
        """landing_status_anchors may only pin status stages this generator actually emitted."""
        anc = self.types[key].get("clock", {}).get("landing_status_anchors")
        if anc is None:
            return
        if not isinstance(anc, dict) or not anc:
            raise LandingError(f"{tn}: landing_status_anchors must be a non-empty object")
        bad = sorted(set(anc) - {s for s in stages if re.fullmatch(r"u_cland_(agg_\d+|loc_\w+_\d+)", s)})
        if bad:
            raise LandingError(f"{tn}: landing_status_anchors names {bad}, not an emitted agg/loc status stage")

    @staticmethod
    def _local_reset_old(cons, text):
        """the reset net of the first consumer of a landing_local_resets row (its shared reset before the copy), or None"""
        m = [x for x in re.finditer(r"(\b\w[\w#().,\s]*?\s)(" + re.escape(cons[0]) + r")(\s*\()([^;]*?)(\);)", text, re.S)
             if not re.search(r"\.\s*$", x.group(1))]
        if len(m) != 1:
            return None
        pins = list(re.finditer(r"\.(rst_n|rst_raw_n)\(\s*(\w+)\s*\)", m[0].group(4)))
        return pins[0].group(2) if len(pins) == 1 else None

    def _local_resets(self, tn, key, body, logic):
        """Legacy landing-only interface for reset proofs and source tools."""
        new_body, new_logic = self._local_resets_with_body(tn, key, body, logic)
        if new_body != body:
            raise LandingError(f"{tn}: bound input reset copies require the complete type emitter")
        return new_logic

    def _local_resets_with_body(self, tn, key, body, logic):
        """DIE-HEAD-38 R1 (plan clock.landing_local_resets, opt-in): each listed copy is a kept ot_dp_rrelay
        u_cland_lrst_<name> (d = a registered wavefront raw relay Q) and the listed landing consumers or native EQ input banks take its Q
        on their reset pin instead of the shared reset.  Same cycle: depth(raw)+1 must equal the depth of the
        reset each consumer had, so every release edge is unchanged; anything unverifiable fails closed."""
        cfg = self.types[key].get("clock", {}).get("landing_local_resets")
        if cfg is None:
            return body, logic
        if not isinstance(cfg, list) or not cfg:
            raise LandingError(f"{tn}: landing_local_resets must be a non-empty list")
        text = "\n".join(logic)
        allrtl = body + "\n" + text
        memo = {}
        native_banks = any(c.startswith("u_bin_") for row in cfg for c in row.get("consumers", []))

        def depth(net, seen=()):
            if net in memo:
                return memo[net]
            if net in seen:
                raise LandingError(f"{tn}: landing_local_resets: reset loop at {net}")
            m = re.search(r"\bot_dp_r(?:relay|gate)(?:_nl)?\s+\w+\s*\(([^;]*?)\.q\(\s*" + re.escape(net) +
                          r"\s*\)\s*\);[ \t]*(?://[^\n]*?\bdepth (\d+)\b)?", allrtl, re.S)
            if m and m.group(2):
                d = int(m.group(2))
            elif m:
                pm = re.search(r"\.d\(\s*(\w+)\s*\)", m.group(1))
                if not pm:
                    raise LandingError(f"{tn}: landing_local_resets: relay of {net} has no D")
                d = depth(pm.group(1), seen + (net,)) + 1
            else:
                alias = r"\b(?:assign|wire)\s+" if native_banks else r"\bassign\s+"
                a = re.search(alias + re.escape(net) + r"\s*=\s*(\w+)\s*;", allrtl)
                # ROLE-STRAP: a static strap select of two raw resets is one depth only when both arms agree
                mx = None if a else re.search(r"\bassign\s+" + re.escape(net) +
                                              r"\s*=\s*\w+\s*\?\s*(\w+)\s*:\s*(\w+)\s*;", allrtl)
                if a:
                    d = depth(a.group(1), seen + (net,))
                elif mx:
                    d0, d1 = (depth(x, seen + (net,)) for x in mx.groups())
                    if d0 != d1:
                        raise LandingError(f"{tn}: landing_local_resets: strap-selected reset {net} arms differ in "
                                           f"depth ({d0} vs {d1})")
                    d = d0
                else:
                    raise LandingError(f"{tn}: landing_local_resets: reset {net} has no registered wavefront depth")
            memo[net] = d
            return d
        relays = bound_relay_sites(allrtl)
        ported = set(re.findall(r"\bassign\s+rst_o_\w+\s*=\s*(\w+)\s*;", allrtl))
        rec, used, decl = [], set(), []
        for r in cfg:
            name, raw = r.get("name"), r.get("raw")
            if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_]+", name) or name in {x["name"] for x in rec}:
                raise LandingError(f"{tn}: landing_local_resets: bad or duplicate name {name!r}")
            xy = r.get("xy_um")
            if (not isinstance(xy, list) or len(xy) != 2 or
                    any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in xy)):
                self._collect_err(tn, f"local_reset:{name}", "local", None,      # BIND-ALL-ERRORS: collect, next entry
                                  LandingError(f"{tn}: landing_local_resets.{name} needs finite xy_um"))
                continue
            # LOCAL-RESET-RAW-1 (S81-SERDES-GEN 11-17, FABLE-PD-S81-2100 finding 2): the saved raw name is never trusted.  A plan event
            # that adds taps renumbers rst_rl_<k>; the name then points at nothing or at a far relay (serdes t1 rst_rl_170 gone,
            # t15 rst_rl_244 690 um from its leaf).  The regenerated relay set decides: a name that still exists at the needed
            # depth and within reach of the leaf site stays (kits are byte-identical); otherwise the nearest non-ported relay of
            # the needed depth within reach is taken, and the receipt says so.  Nothing in reach: the error below / G0 R-REACH-5.
            was = None
            cons = r.get("consumers")
            if not isinstance(cons, list) or not cons:
                raise LandingError(f"{tn}: landing_local_resets.{name} needs consumers")
            first_text = body if cons[0].startswith("u_bin_") else text
            first_old = self._local_reset_old(cons, first_text) if cons[0] not in used else None
            if first_old is not None:
                raw, was = pick_local_reset_raw(raw, xy, depth(first_old) - 1, relays, ported, LOCAL_RESET_REACH_UM)
                if was is not None:
                    self.__dict__.setdefault("local_reset_rederived", {}).setdefault(key, []).append(dict(name=name, was=was, raw=raw))
            raw = self._branch_raw(tn, f"local_reset:{name}", raw)
            if not isinstance(raw, str) or not re.search(r"\bot_dp_(?:rrelay(?:_nl)?|head_raw_export_pair)\s+\w+\s*\([^;]*?\.q\(\s*" + re.escape(raw) +
                                                          r"\s*\)[^;]*?\);", allrtl, re.S):
                self._collect_err(tn, f"local_reset:{name}", "local", None,      # BIND-ALL-ERRORS: collect, next entry
                                  LandingError(f"{tn}: landing_local_resets.{name}: raw {raw!r} has no registered wavefront driver"))
                continue
            net, inst = f"cland_lrst_{name}", f"u_cland_lrst_{name}"
            olds = {}
            for c in cons:
                if c in used:
                    raise LandingError(f"{tn}: landing_local_resets: consumer {c} listed twice")
                used.add(c)
                native_bank = c.startswith("u_bin_")
                consumer_body = body if native_bank else text
                ms = list(re.finditer(r"(\b\w[\w#().,\s]*?\s)(" + re.escape(c) + r")(\s*\()([^;]*?)(\);)", consumer_body, re.S))
                ms = [m for m in ms if not re.search(r"\.\s*$", m.group(1))]
                if len(ms) != 1:
                    raise LandingError(f"{tn}: landing_local_resets.{name}: consumer {c} is not one emitted landing instance")
                m = ms[0]
                pins = list(re.finditer(r"\.(rst_n|rst_raw_n)\(\s*(\w+)\s*\)", m.group(4)))
                if len(pins) != 1:
                    raise LandingError(f"{tn}: landing_local_resets.{name}: consumer {c} has {len(pins)} reset pins")
                if native_bank and (pins[0].group(1) != "rst_n" or
                                    not re.search(r"\bot_dp_st\s+#\(\.W\(\d+\)\)\s*$", m.group(1))):
                    raise LandingError(f"{tn}: landing_local_resets.{name}: {c} is not an emitted native EQ input bank")
                old = pins[0].group(2)
                if depth(raw) + 1 != depth(old):
                    raise LandingError(f"{tn}: landing_local_resets.{name}: consumer {c} reset {old} depth {depth(old)} != "
                                       f"copy depth {depth(raw) + 1} (raw {raw}): release edge would move")
                conn = m.group(4)[:pins[0].start()] + f".{pins[0].group(1)}({net})" + m.group(4)[pins[0].end():]
                consumer_body = consumer_body[:m.start(4)] + conn + consumer_body[m.end(4):]
                if native_bank:
                    body = consumer_body
                else:
                    text = consumer_body
                olds[c] = old
            decl += [f"    wire {net};",
                     f'    (* keep = "true" *) ot_dp_rrelay {inst} (.clk(clk), .d({raw}), .q({net}));  '
                     f"// local same-cycle reset copy (depth {depth(raw) + 1})"]
            rec.append(dict(name=name, instance=inst, net=net, raw=raw, depth=depth(raw) + 1, xy_um=list(xy),
                            replaced=olds, added_flops=1, added_cycles=0, **({"raw_rederived_from": was} if was else {})))
        self.reset_placements.setdefault(tn, {}).setdefault("local_resets", []).extend(rec)
        return body, decl + [text]

    def _ring_reset_fan(self, tn, key, logic, body=""):
        """RING-RSTFAN-1 (see RING_RESET_FAN_UM): split the loads of each generated ring reset relay u_cland_rst_<bus>
        whose plan sites span more than the reach.  Load sites: the ring band rect + the relay site (home, never moved),
        the count origin (+ the FSTART / START face flops on its raw alias cland_start_raw: one group, they must share
        the origin's raw net), each monitor output collect u_cland_up_<bus> at its pin.  Each far cluster takes a kept
        ot_dp_rrelay u_cland_rfan_<bus>_<k> with the SAME D as u_cland_rst_<bus>: same depth, same release edge, 0 data
        and 0 control cycles.  The receipt site of a copy is its far cluster's centre, or the midpoint between the D relay
        site (reset_tree 'depth D @ (x, y)' comment, else the ring relay site) and that centre when the centre is over the
        reach from it.  Any load form this pass does not recognise leaves the bus unchanged (fail safe)."""
        t = self.types[key]
        sites = bound_relay_sites(body)
        bands = ((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or {}
        rp = self.reset_placements.get(tn, {})
        text = "\n".join(logic)
        changed = False
        for b in sorted(k for k, v in rp.items() if isinstance(v, dict) and v.get("net") == f"cland_reset_{k}"
                        and not v.get("hard_wrapper")):
            rect, xy = (bands.get(b) or {}).get("rect_um"), rp[b].get("xy_um")
            if not (isinstance(rect, (list, tuple)) and len(rect) == 4 and isinstance(xy, (list, tuple)) and len(xy) == 2):
                continue
            net, drv_inst = f"cland_reset_{b}", f"u_cland_rst_{b}"
            drv = re.search(r"^    ot_dp_rrelay " + re.escape(drv_inst) + r" \(\.clk\(clk\), \.d\((\w+)\), \.q\(" +
                            re.escape(net) + r"\)\);[^\n]*$", text, re.M)
            if drv is None:
                continue
            ref = re.compile(r"\b" + re.escape(net) + r"\b")
            loads, aliases, ok = [], [], True
            for st in re.finditer(r"[^;]*;", text):
                s = st.group(0)
                if not ref.search(s) or st.start() <= drv.start() < st.end():
                    continue
                code = re.sub(r"^(?:\s*//[^\n]*\n)*", "", s)
                if re.fullmatch(r"\s*wire\s+" + re.escape(net) + r"\s*;", code):
                    continue
                a = re.fullmatch(r"\s*assign\s+(\w+)\s*=\s*" + re.escape(net) + r"\s*;", code)
                if a:
                    aliases.append((a.group(1), st.start(), st.end()))
                    continue
                h = re.match(r"\s*(?:\(\*[^*]*\*\)\s*)?\w+\s*(?:#\s*\((?:[^()]|\([^()]*\))*\))?\s+(\w+)\s*\(", code)
                pins = re.findall(r"\.(\w+)\(\s*" + re.escape(net) + r"\s*\)", code)
                if h is None or len(pins) != len(ref.findall(code)):
                    ok = False
                    break
                loads.append((h.group(1), pins, st.start(), st.end(), code))
            if not ok:
                continue
            groups, members = {}, {}
            for inst, pins, s0, s1, code in loads:
                site = ring_reset_load_xy(t, inst, code)
                if site is None or set(pins) - {"rst_n", "rst_raw_n"}:
                    continue
                g = "origin" if re.fullmatch(r"u_cland_(?:origin(?:_t\d+)?|root)", inst) else inst
                groups.setdefault(g, []).append(site)
                members.setdefault(g, []).append(("inst", inst, s0, s1))
            for al, s0, s1 in aliases:
                # an alias (cland_start_raw) travels with the origin: the FSTART / START face flops must share its net
                g = "origin" if "origin" in groups else f"assign:{al}"
                for m in re.finditer(r"[^;]*;", text):
                    c = re.sub(r"^(?:\s*//[^\n]*\n)*", "", m.group(0))
                    if re.search(r"\.(?:rst_n|rst_raw_n)\(\s*" + re.escape(al) + r"\s*\)", c):
                        h = re.match(r"\s*(?:\(\*[^*]*\*\)\s*)?\w+\s*(?:#\s*\((?:[^()]|\([^()]*\))*\))?\s+(\w+)\s*\(", c)
                        site = ring_reset_load_xy(t, h.group(1), c) if h else None
                        if site is not None:
                            groups.setdefault(g, []).append(site)
                members.setdefault(g, []).append(("assign", al, s0, s1))
            movable = [(g, groups.get(g, [])) for g in sorted(members) if groups.get(g)]
            home = [(rect[0], rect[1]), (rect[2], rect[3]), (float(xy[0]), float(xy[1]))]
            before, kept, far = reset_fan_clusters(home, movable)
            if not far:
                continue
            d = drv.group(1)
            subs, decl, copies = [], [], []
            for k, (names, pts) in enumerate(far, 1):
                cnet, cinst = f"cland_rfan_{ident(b)}_{k}", f"u_cland_rfan_{ident(b)}_{k}"
                cx = (min(p[0] for p in pts) + max(p[0] for p in pts)) / 2
                cy = (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2
                dx, dy = sites[d][1] if d in sites else (float(xy[0]), float(xy[1]))
                if abs(cx - dx) + abs(cy - dy) > ring_reset_fan_um():
                    cx, cy = (cx + dx) / 2, (cy + dy) / 2
                cx, cy = round(cx, 3), round(cy, 3)
                decl += [f"    wire {cnet};",
                         f'    (* keep = "true" *) ot_dp_rrelay {cinst} (.clk(clk), .d({d}), .q({cnet}));  '
                         f"// RING-RSTFAN-1 same-cycle copy of {drv_inst} for its far loads"]
                moved = []
                for g in names:
                    for kind, name, s0, s1 in members[g]:
                        moved.append(name)
                        seg = text[s0:s1]
                        if kind == "assign":
                            new = re.sub(r"(=\s*)" + re.escape(net) + r"(\s*;)", r"\g<1>" + cnet + r"\g<2>", seg)
                        else:
                            new = re.sub(r"(\.(?:rst_n|rst_raw_n)\(\s*)" + re.escape(net) + r"(\s*\))",
                                         r"\g<1>" + cnet + r"\g<2>", seg)
                        subs.append((s0, s1, new))
                copies.append(dict(instance=cinst, net=cnet, d=d, xy_um=[cx, cy], loads=sorted(moved),
                                   spread_um=round(_bbox_spread(pts), 1),
                                   d_hop_um=round(abs(cx - dx) + abs(cy - dy), 1),
                                   load_reach_um=round(max(abs(cx - p[0]) + abs(cy - p[1]) for p in pts), 1)))
                if "origin" in names and isinstance(rp.get("count_origin"), dict) and rp["count_origin"].get("raw_reset") == net:
                    rp["count_origin"]["raw_reset"] = cnet
            for s0, s1, new in sorted(subs, reverse=True):
                text = text[:s0] + new + text[s1:]
            at = text.index("\n", drv.start()) if "\n" in text[drv.start():] else len(text)
            text = text[:at] + "\n" + "\n".join(decl) + text[at:]
            home_pts = home + [p for g, ps in movable if g in kept for p in ps]
            rp[b]["ring_reset_fan"] = dict(rule="RING-RSTFAN-1", reach_um=ring_reset_fan_um(), spread_before_um=round(before, 1),
                                           spread_home_um=round(_bbox_spread(home_pts), 1), copies=copies,
                                           added_flops=len(copies), added_cycles=0)
            changed = True
        if changed:
            logic[:] = [text]

    def _dataflow_monitor(self, tn, key, mask, info, extra, logic, body):
        """Registered dataflow monitor: local = AND(landing_ready) / OR(landing_fault), aggregate = AND(in_ok) /
        OR(in_bad) over every landed input (in_ok includes the local ring ready), registered
        local_registered_depth times. Every output pin gets its OWN dedicated output register (the last stage):
        the tree bus carries the aggregate, every other landed output the local status (registered
        local_status_depth times: int or {bus: int}, default 1). The observer type keeps
        the aggregate on cland_up_ready/fault for gate_observer (never new IO)."""
        ins = list(mask["inputs"]); n = len(ins)
        depth = int(info["local_registered_depth"])
        if depth < 1:raise LandingError(f"{tn}: dataflow monitor depth {depth} < 1")
        rp = self.reset_placements.setdefault(tn, {})
        root_xy = info.get("collector_root_xy")
        # One existing raw ring reset (nearest to the collector root): the monitor must train before START.
        def dist(b):
            xy = rp[b]["xy_um"];return (abs(xy[0]-root_xy[0])+abs(xy[1]-root_xy[1])) if root_xy else 0, b
        if ins:
            rst = rp[min(ins, key=dist)]["net"]
        else:                                   # monitor="region" only (checked in __init__)
            rst, rp["monitor_reset"] = self._region_reset(tn, key, body, logic, root_xy or [0, 0])
        ready_l = ", ".join(f"landing_ready_{b}" for b in ins); fault_l = ", ".join(f"landing_fault_{b}" for b in ins)
        ok_l = ", ".join(f"cland_ok_{b}" for b in ins); bad_l = ", ".join(f"cland_bad_{b}" for b in ins)
        intra_in, intra_out, faced = [], [], []
        if self.region_monitor:
            intra_in = sorted(info["mask"].get("intra_inputs", []))
            intra_out = [b for b in sorted(info["mask"].get("intra_outputs", [])) if b not in mask["outputs"]]
            for b in intra_in:
                extra += [f"    input wire cland_dn_ready_{b}", f"    input wire cland_dn_fault_{b}"]
            # same-region status: the sender's dedicated output register on the SAME region clock; each pin bit is
            # captured by its OWN face flop before the reduction (status_face, +1 status cycle, 0 data cycles)
            faced = [status_face(logic, b, f"cland_dn_ready_{b}", f"cland_dn_fault_{b}") for b in intra_in]
            ok_l = ", ".join([x for x in [ok_l] if x] + [f[0] for f in faced])
            bad_l = ", ".join([x for x in [bad_l] if x] + [f[1] for f in faced])
            n = n + len(intra_in)
            if not n:                           # nothing to train or hear: ready one registered cycle after reset
                ok_l, bad_l, n = "1'b1", "1'b0", 1
            if not ins:
                ready_l, fault_l = "1'b1", "1'b0"
        stages = []
        def collect(name, N, rdy, flt, ro, fo):
            logic.extend([f"    ot_dp_landing_collect #(.N({N})) {name} (",
                          f"        .clk(clk), .rst_n({rst}), .ready_i({{{rdy}}}),",
                          f"        .fault_i({{{flt}}}), .ready_o({ro}), .fault_o({fo}));"])
            stages.append(name)
        tree_bus = info["mask"].get("tree_bus")
        lsd = info.get("local_status_depth", 1)
        def local_depth(b):
            d = lsd.get(b, 1) if isinstance(lsd, dict) else lsd
            if isinstance(d, bool) or not isinstance(d, int) or d < 1:
                raise LandingError(f"{tn}: local_status_depth {b}={d!r} is not an integer >= 1")
            return d
        if isinstance(lsd, dict):
            bad = sorted(set(lsd) - (set(mask["outputs"]) | set(intra_out)) | ({tree_bus} & set(lsd)))
            if bad:raise LandingError(f"{tn}: local_status_depth names {bad}, not a local status output")
        sin = self._status_input_stages(tn, key, ins, [b for b in list(mask["outputs"]) + intra_out if b != tree_bus],
                                        collect, logic, faced_in={b: (f[0], f[1]) for b, f in zip(intra_in, faced)})
        if sin["agg"]:
            ok_l = ", ".join([sin["agg"].get(b, (f"cland_ok_{b}", f"cland_bad_{b}"))[0] for b in ins]
                             + [sin["agg"].get(b, f)[0] for b, f in zip(intra_in, faced)])
            bad_l = ", ".join([sin["agg"].get(b, (f"cland_ok_{b}", f"cland_bad_{b}"))[1] for b in ins]
                              + [sin["agg"].get(b, f)[1] for b, f in zip(intra_in, faced)])
        prev = None
        for k in range(1, depth):
            ro, fo = f"cland_agg_r{k}", f"cland_agg_f{k}"
            logic.append(f"    wire {ro}, {fo};")
            if prev is None:collect(f"u_cland_agg_{k}", n, ok_l, bad_l, ro, fo)
            else:collect(f"u_cland_agg_{k}", 1, prev[0], prev[1], ro, fo)
            prev = (ro, fo)
        final_in = prev or (ok_l, bad_l)
        final_n = 1 if prev else n
        outputs = []
        for b in list(mask["outputs"]) + intra_out:
            extra += [f"    output wire cland_up_ready_{b}", f"    output wire cland_up_fault_{b}"]
            if b == tree_bus:
                collect(f"u_cland_up_{b}", final_n, final_in[0], final_in[1], f"cland_up_ready_{b}", f"cland_up_fault_{b}")
                outputs.append(dict(bus=b, carries="aggregate", registered_depth=depth))
            else:
                # local status: local_status_depth (plan field, default 1) registered stages on THIS output only
                # (DIE-HEAD-36, OWNER (A) 10-29): d-1 status relays u_cland_loc_<b>_<k> before the dedicated output
                # register, so a long source-band -> status-pin path is cut into hops <= the plan reach. Status only
                # (level ready / sticky fault, observed d-1 cycles later), 0 data cycles; d=1 is the original form.
                ldep = local_depth(b)
                lin, ln = (ready_l, fault_l), max(1, len(ins))
                if sin["local"].get(b):
                    st = sin["local"][b]
                    lin = (", ".join(st.get(r, (f"landing_ready_{r}", f"landing_fault_{r}"))[0] for r in ins),
                           ", ".join(st.get(r, (f"landing_ready_{r}", f"landing_fault_{r}"))[1] for r in ins))
                for k in range(1, ldep):
                    ro, fo = f"cland_loc_r_{b}_{k}", f"cland_loc_f_{b}_{k}"
                    logic.append(f"    wire {ro}, {fo};")
                    collect(f"u_cland_loc_{b}_{k}", ln, lin[0], lin[1], ro, fo)
                    lin, ln = (ro, fo), 1
                collect(f"u_cland_up_{b}", ln, lin[0], lin[1], f"cland_up_ready_{b}", f"cland_up_fault_{b}")
                outputs.append(dict(bus=b, carries="local", registered_depth=ldep))
        observer_relay_rec = None
        if tree_bus is None:
            spec = self.collector.get("observer") or {}
            if "OPEN" in (spec.get("module"), spec.get("instance_suffix"), spec.get("fault_port"), spec.get("ready_port")):
                raise LandingError(f"{tn}: dataflow monitor observer RTL ports still OPEN in the sidecar")
            logic.append("    wire cland_up_ready, cland_up_fault;")
            collect("u_cland_up_observer", final_n, final_in[0], final_in[1], "cland_up_ready", "cland_up_fault")
            body = gate_observer(body, self.collector["observer"])
            observer_relay_rec = observer_relay(self.collector["observer"])
        self._status_anchor_check(tn, key, stages)
        rp["monitor"] = dict(mode="region" if self.region_monitor else "dataflow", raw_reset=rst, depth=depth, tree_bus=tree_bus, stages=stages,
                             outputs=outputs, flops=2*len(stages), data_cycles_added=0,
                             **({"status_input_stages": sin["record"]} if sin["record"] else {}),
                             **({"status_faces": [x for f in faced for x in f[2]], "status_face_flops": 2*len(faced),
                                 "status_cycles_added": STATUS_FACE_CYCLES} if faced else {}),
                             **({"observer_relay": observer_relay_rec} if observer_relay_rec else {}))
        return body

    def top_rtl(self, text, emitted_modules=None):
        """BIND-ALL-ERRORS 11-24: _top_rtl; with self.collect every partition / monitor edge error of the bound top is listed
        (one LandingErrors) instead of the first one.  collect off: exactly _top_rtl."""
        if not self.collect:
            return self._top_rtl(text, emitted_modules)
        self._type_errs = errs = []
        try:
            out = self._top_rtl(text, emitted_modules)
        except Exception as exc:
            if not errs and not isinstance(exc, ValueError):
                raise
            errs.extend(exc.errors if isinstance(exc, LandingErrors) else
                        [dict(type="top", bus=None, side=None, stage=None, error=str(exc))])
            out = None
        finally:
            self._type_errs = None
        if errs:
            raise LandingErrors(errs)
        return out

    def _top_rtl(self, text, emitted_modules=None):
        """Connect the new forwarded-clock pins and observed status at die top.

        Region clocks are explicit inputs. No die-top data register or clock
        synthesizer is invented; physical die-clock emission supplies them.
        """
        modules=emitted_modules or {tn:t["module"] for tn,t in self.types.items()}
        if set(modules)!=set(self.types):raise LandingError("clock landing: emitted module/type inventory changed after cohort composition")
        self.emitted_modules=dict(modules)
        clocks = sorted(set(self.region.values()))
        n = len(self.rows)
        if not n:
            self.emitted_top = True
            return text
        names = [f"clk_region_{ident(r)}" for r in clocks]
        # START-TREE: die-level start-stage nets are die-top ports like the region clocks (the die clock emission /
        # start_stage_emit.py ot_die_start_stages drives pst_<region> and reads rs_<region>)
        ts = self.tstart
        ts_in = sorted({e["net"] for e in ts["die_outputs"]}) if ts else []
        ts_out = (ts["die_input_nets"] + [e["net"] for e in ts.get("reset_inputs",[])]) if ts else []
        ts_ports = [(f"input  wire {n}", f"    input wire {n};") for n in ts_in] + \
                   [(f"output wire {n}", f"    output wire {n};") for n in ts_out]
        names += ts_in + ts_out
        local_observer=self.collector and self.collector.get("observer")
        if not local_observer:names += ["clock_landing_ready", "clock_landing_fault"]
        match = re.search(r"(?m)^module (\w+) \(([^;]*)\);", text)
        if not match:
            raise LandingError("clock landing: binder non-ANSI die header not found")
        # gen_rtl (native generated top, LAND-HEAD-BIND-1) emits an ANSI header whose only clock is the die `clk`
        # feeding every partition clock pin (.clk / grid .clk_t<i> / early-core .clk_c<i>).  In the landed form each partition's
        # pins are its REGION clock; the die `clk` port is then unread and removed (the die clock emission supplies
        # the region clocks).  The binder's non-ANSI path below is unchanged.
        ansi = re.search(r"\b(input|output)\b", match.group(2)) is not None
        if ansi:
            if not local_observer:
                raise LandingError("clock landing: native (ANSI) top requires a local observer (dataflow monitor)")
            ports = match.group(2).rstrip()
            ports = re.sub(r"\n    input  wire clk,(?=\n)", "", ports, count=1)
            header = (f"module {match.group(1)} (" + ports + "".join(f",\n    input  wire clk_region_{ident(r)}" for r in clocks)
                      + "".join(f",\n    {a}" for a, _ in ts_ports) + "\n);")
        else:
            header = f"module {match.group(1)} ({match.group(2)}, " + ", ".join(names) + ");"
        text = text[:match.start()] + header + text[match.end():]
        decl = [] if ansi else [f"    input wire clk_region_{ident(r)};" for r in clocks] + [d for _, d in ts_ports]
        if not local_observer:
            decl += (["    output wire clock_landing_ready;","    output wire clock_landing_fault;"] if self.collector else
                     [f"    output wire [{n-1}:0] clock_landing_ready;",f"    output wire [{n-1}:0] clock_landing_fault;"])
        fwd = {(r["src"], r["src_bus"]): f"clock_landing_fwd_{ident(r['src'])}__{ident(r['src_bus'])}"
               for r in self.rows + self.leg_rows}
        decl += [f"    wire {w};" for w in sorted(set(fwd.values()))]
        # CA-MIXED-1: a start wire only beside a count-aligned sender bus
        fst = {k: v.replace("clock_landing_fwd_", "clock_landing_start_", 1) for k, v in fwd.items()
               if k[1] in _ca_out(self, k[0])} if self.ca else {}
        decl += [f"    wire {w};" for w in sorted(set(fst.values()))]
        tsw, tsi, trw = {}, {}, {}

        # KV-PLAN-2 11-09 (KV bind9c2 die_port_bind: 174 TOP_ASSIGN, 174 undriven + 172 unread bits): a launch partition
        # whose start / raw reset leaves the die top through exactly one DECLARED net (rs_* / rraw_* output port) drives
        # that net directly instead of a clock_landing_* wire plus a top-level alias assign.  Same connectivity; the die
        # top stays pure wiring.  Several nets per source, or a net not declared in the top, keep the wire + assign.
        def _declared(net):
            # the rs_* / rraw_* die-top output ports are emitted by this pass (ts_out); other nets must already be in the text
            if net in ts_out:
                return True
            return re.search(r"(?m)^\s*(?:output\s+wire|wire)\s+(?:\[[^\]]*\]\s*)?" + re.escape(net) + r"\s*[;,]",
                             text) is not None

        def _direct(edges):
            nets = defaultdict(set)
            for e in edges:
                nets[e["src_part"]].add(e["net"])
            return {sp: next(iter(ns)) for sp, ns in nets.items() if len(ns) == 1 and _declared(next(iter(ns)))}
        if ts:
            # one start wire per launch partition (its single cland_tstart_out, fanned out here)
            tsw = {e["src_part"]: f"clock_landing_tstart_{ident(e['src_part'])}" for e in ts["plan_ports"] + ts["die_inputs"]}
            tsw.update(_direct(ts["die_inputs"]))
            decl += [f"    wire {w};" for w in sorted(set(tsw.values())) if w.startswith("clock_landing_tstart_")]
            tsi = {e["dst_part"]: tsw[e["src_part"]] for e in ts["plan_ports"]}
            tsi.update({e["dst_part"]: e["net"] for e in ts["die_outputs"]})
            decl += [f"    assign {e['net']} = {tsw[e['src_part']]};"
                     for e in sorted({e["net"]: e for e in ts["die_inputs"]}.values(), key=lambda e: e["net"])
                     if e["net"] != tsw[e["src_part"]]]
        if ts and ts.get("reset_wave"):
            trw = {pn:f"clock_landing_raw_reset_{ident(pn)}" for pn,p in self.parts.items()
                   if RAW_RESET_PIN_OUT in ts["type_pins"].get(p["type"],{})}
            trw.update({sp: n for sp, n in _direct(ts.get('reset_inputs', [])).items() if sp in trw})
            decl += [f"    wire {w};" for w in sorted(trw.values()) if w.startswith("clock_landing_raw_reset_")]
            decl += [f"    assign {e['net']} = {trw[e['src_part']]};" for e in ts.get('reset_inputs',[])
                     if e["net"] != trw[e["src_part"]]]
        rpr = getattr(self, "ca_part_role", {}) if self.ca else {}
        rst = {r["origin"]: f"clock_landing_rstart_{ident(r['origin'])}" for r in rpr.values() if r["role"] == "relay"}
        rtx_extra = {o: relay_tx_extra(self.types.get(self.parts[o]["type"])) for o in rst}
        decl += [f"    wire {w};" for w in sorted(set(rst.values()) | {rst[o] + sfx for o, xs in rtx_extra.items()
                                                                     for _pin, sfx in xs})]
        rtx_pin = relay_tx_pins(self.plan) if any(rtx_extra.values()) else {}
        mon = {}
        mon_out = {}
        if (self.dataflow or not self.collector) and monitor_relays(self.plan):
            raise LandingError("monitor relays are emitted for the reset-collector monitor only")
        if self.dataflow:
            # one wire pair per sender status pin (a source bus fanning out to several sinks shares its pin)
            mon = {(r["src"], r["src_bus"]): f"cland_mon_{ident(r['src'])}__{ident(r['src_bus'])}" for r in self.rows}
            for _pid, sp, sb, _dp, _db in self.intra_links:     # monitor="region": same-region status wires
                mon.setdefault((sp, sb), f"cland_mon_{ident(sp)}__{ident(sb)}")
            decl += [f"    wire {w}_ready, {w}_fault;" for w in sorted(set(mon.values()))]
        elif self.collector:
            for pn,p in self.collector["parts"].items():
                if p["active"] and p["parent"] is not None:
                    decl += [f"    wire cland_ready_{ident(pn)}, cland_fault_{ident(pn)};"]
            decl += [f"    wire cland_clock_{ident(pn)};" for pn in seam_clock_nets(self.collector, self.parts)]
            # R-REACH-1 monitor relays: child status (and forwarded clock) -> relay chain -> parent's cland_dn_* pins
            mrl = monitor_relays(self.plan)
            self.monitor_relay_sites = []
            for e in self.collector["edges"]:
                rl = mrl.pop(e["src"], None)
                if rl is None:
                    continue
                is_fwd = rl["form"] == "fwd_clock_relay"
                if is_fwd != bool(e["seam"]):
                    self._collect_err("top", e.get("src"), None, None, LandingError(f"monitor relays of {e['src']}: {rl['form']} on a {'seam' if e['seam'] else 'same-region'} edge"))   # BIND-ALL-ERRORS: collect, next item
                    continue
                child = ident(e["src"])
                prev = (f"cland_ready_{child}", f"cland_fault_{child}", f"cland_clock_{child}" if is_fwd else None)
                for i, r in enumerate(rl["relays"], 1):
                    n = f"cland_rl{i}_{child}"
                    decl.append(f"    wire {n}_ready, {n}_fault" + (f", {n}_clock" if is_fwd else "") + ";")
                    if is_fwd:
                        decl.append(f"    ot_die_mon_relay_fwd u_{n} (.clk({prev[2]}), .ready_i({prev[0]}), .fault_i({prev[1]}), "
                                    f".ready_o({n}_ready), .fault_o({n}_fault), .clk_o({n}_clock));")
                    else:
                        decl.append(f"    ot_die_mon_relay u_{n} (.clk(clk_region_{ident(self.region[e['dst']])}), "
                                    f".ready_i({prev[0]}), .fault_i({prev[1]}), .ready_o({n}_ready), .fault_o({n}_fault));")
                    self.monitor_relay_sites.append(dict(instance=f"u_{n}", child=e["src"], parent=e["dst"], form=rl["form"],
                                                         xy_um=list(r["xy_um"]), relay=r.get("id")))
                    prev = (f"{n}_ready", f"{n}_fault", f"{n}_clock" if is_fwd else None)
                mon_out[e["src"]] = prev
            if mrl:
                raise LandingError(f"monitor relays on non-collector edges: {sorted(mrl)[:5]}")
        match = re.search(r"(?m)^module \w+ \([^;]*\);", text)
        text = text[:match.end()] + "\n" + "\n".join(decl) + text[match.end():]
        index = {(r["dst"], r["dst_bus"]): i for i, r in enumerate(self.rows)}
        scope = getattr(self, "top_scope", None)       # SCOPED-TOP (bind.py): a --types top holds the emitted types' instances only
        for pn, p in self.parts.items():
            if scope is not None and pn not in scope:
                continue
            # Anchor on the instance, then the binder's own closing line; leaf
            # parameter parentheses can never terminate this module instance.
            pat = re.compile(r"(?m)^(    " + re.escape(modules[p["type"]]) +
                             r"(?: #\([^\n]*\))? " + re.escape(bind_inst_id(pn)) + r" \(\n)(.*?)(\n    \);)", re.S)
            matches = list(pat.finditer(text))
            if len(matches) != 1:
                self._collect_err("top", pn, None, None, LandingError(f"clock landing: expected exactly one bound instance {pn}"))   # BIND-ALL-ERRORS: collect, next item
                continue
            m = matches[0]
            if ansi:
                body, count = re.subn(r"\.(clk(?:_[tc]\d+)?)\(clk\)", lambda mm: f".{mm.group(1)}(clk_region_{ident(self.region[pn])})", m.group(2))
                if not re.search(r"\.clk\(clk_region_", body):
                    self._collect_err("top", pn, None, None, LandingError(f"clock landing: default clock connection not found on {pn}"))   # BIND-ALL-ERRORS: collect, next item
                    continue
            else:
                body, count = re.subn(r"\.clk\(clk_\w+\)", f".clk(clk_region_{ident(self.region[pn])})", m.group(2), count=1)
            if count < 1:
                self._collect_err("top", pn, None, None, LandingError(f"clock landing: default clock connection not found on {pn}"))   # BIND-ALL-ERRORS: collect, next item
                continue
            conn = [f"        .fclk_out_{b}({fwd[(pn,b)]})" for b in sorted(self.outs[pn])]
            # Functional binding uses the region source, as existing grid/core
            # tap connections do. The physical kit keeps the distinct planned
            # input pins and the export's source_clock_port contract.
            for tap in self.forwarded_clock_only_inputs.get(p["type"], []):
                if not re.search(r"\." + re.escape(tap) + r"\s*\(", body):
                    conn.append(f"        .{tap}(clk_region_{ident(self.region[pn])})")
            conn += [f"        .cland_fstart_out_{b}({fst[(pn,b)]})" for b in sorted(_ca_out(self, pn)) if self.ca]
            if ts:
                tpins = ts["type_pins"].get(p["type"], {})
                if RAW_RESET_PIN_OUT in tpins:
                    conn.append(f"        .{RAW_RESET_PIN_OUT}({trw[pn]})")
                if START_PIN_OUT in tpins:
                    conn.append(f"        .{START_PIN_OUT}({tsw.get(pn, '')})")
                if START_PIN_IN in tpins:
                    if pn in tsi:
                        conn.append(f"        .{START_PIN_IN}({tsi[pn]})")
                    elif rpr.get(pn, {}).get("role") == "root" and self.strap and tsw.get(pn):
                        # strap root copy of a root+child type: strap_ca_root selects the root counter, p_start unread.
                        # DIE-KV-13 trial: a literal here is not a declared strap_* pin (tie-off audit, OWNER 10-25 B), so
                        # the unread pin takes the copy's OWN start launch wire (its cland_tstart_out = cland_start)
                        conn.append(f"        .{START_PIN_IN}({tsw[pn]})")
                    elif rpr.get(pn, {}).get("role") == "root" and self.strap:
                        conn.append(f"        .{START_PIN_IN}(1'b0)")
                    elif rpr.get(pn, {}).get("role") == "relay" and self._role_strap(p["type"]):
                        # ROLE-STRAP relay copy: strap_ca_relay selects the rx flop, the origin's start pin is unread
                        conn.append(f"        .{START_PIN_IN}(1'b0)")
                    else:
                        self._collect_err("top", pn, None, None, LandingError(f"clock landing {pn}: type {p['type']} has {START_PIN_IN} but no start "
                                           "port lands on this copy"))   # BIND-ALL-ERRORS: collect, next item
                        continue
            if pn in rpr and rpr[pn]["relay_tx"]:
                conn.append(f"        .cland_rstart_out({rst[pn]})")
                conn += [f"        .{pin}({rst[pn]}{sfx})" for pin, sfx in rtx_extra.get(pn, [])]
            if pn in rpr and rpr[pn]["role"] == "relay":
                org = rpr[pn]["origin"]
                txp = rtx_pin.get(pn, RELAY_TX_PIN)
                if txp != RELAY_TX_PIN and txp not in [pin for pin, _sfx in rtx_extra.get(org, [])]:
                    self._collect_err("top", pn, None, None, LandingError(f"clock landing {pn}: relay edge names tx pin {org}.{txp}, not a declared "
                                       "start-relay tx pin of the origin type"))   # BIND-ALL-ERRORS: collect, next item
                    continue
                conn.append(f"        .cland_rstart_in({rst[org]}{txp[len(RELAY_TX_PIN):]})")
            elif self.ca and self._role_strap(p["type"]) and \
                    (self.ca_type.get(p["type"]) or {}).get("role", ("",))[0] == "rolestrap":
                # ROLE-STRAP origin copy: strap_ca_relay = 0 selects the origin, the rx pin is unread
                conn.append("        .cland_rstart_in(1'b0)")
            if self.strap and pn in self.strap["instances"]:
                # OWNER 12.15a / 1.8 rule 3: each strap bit a literal here; die_constant_cells.tcl maps every bit to its
                # own TIEHI/TIELO next to the pin; straps.audit_count_strap_values checks the pattern against the bind
                si = self.strap["instances"][pn]
                widths = self.strap["types"][si["type"]]["straps"]
                for sp in sorted(widths):
                    w = widths[sp]
                    conn.append(f"        .{sp}({w}'b{format(si['values'][sp], '0' + str(w) + 'b')})")
            if self.dataflow:
                for b in sorted(self.outs[pn]):
                    conn += [f"        .cland_up_ready_{b}({mon[(pn,b)]}_ready)", f"        .cland_up_fault_{b}({mon[(pn,b)]}_fault)"]
            for b in sorted(self.dormant_ins.get(pn, ())):
                # UNIFY-TOOLS-R3 DORMANT: the spare slot's ring sees no forwarded clock and no start (strap_ca_off = 1)
                conn += [f"        .fclk_in_{b}(1'b0)", f"        .cland_fstart_in_{b}(1'b0)"]
            for b, v in sorted(self.legs[pn].items()):
                conn += [f"        .fclk_in_{b}({fwd[(v['src'],v['src_bus'])]})",
                         f"        .cland_fstart_in_{b}({fst[(v['src'],v['src_bus'])]})"]
            for b, r in sorted(self.ins[pn].items()):
                i = index[(pn,b)]
                conn += [f"        .fclk_in_{b}({fwd[(r['src'],r['src_bus'])]})"]
                if self.ca and b in _ca_in(self, pn):
                    conn += [f"        .cland_fstart_in_{b}({fst[(r['src'],r['src_bus'])]})"]
                if self.dataflow:
                    w = mon[(r["src"], r["src_bus"])]
                    conn += [f"        .cland_dn_ready_{b}({w}_ready)", f"        .cland_dn_fault_{b}({w}_fault)"]
                elif not self.collector:
                    conn += [f"        .landing_ready_{b}(clock_landing_ready[{i}])",f"        .landing_fault_{b}(clock_landing_fault[{i}])"]
            if self.region_monitor:
                for b in sorted(self.intra_out[pn] - self.outs[pn]):
                    conn += [f"        .cland_up_ready_{b}({mon[(pn,b)]}_ready)", f"        .cland_up_fault_{b}({mon[(pn,b)]}_fault)"]
                for _pid, sp, sb, dp, db in sorted(self.intra_links):
                    if dp == pn:
                        w = mon[(sp, sb)]
                        conn += [f"        .cland_dn_ready_{db}({w}_ready)", f"        .cland_dn_fault_{db}({w}_fault)"]
            if self.collector and not self.dataflow and self.collector["parts"][pn]["active"]:
                cp=self.collector["parts"][pn]
                ready="clock_landing_ready" if cp["parent"] is None else "cland_ready_"+ident(pn)
                fault="clock_landing_fault" if cp["parent"] is None else "cland_fault_"+ident(pn)
                if cp["parent"] is not None or not local_observer:
                    conn += [f"        .cland_up_ready({ready})",f"        .cland_up_fault({fault})"]
                if self.collector["types"][p["type"]]["mask"]["up_seam"]:
                    conn.append(f"        .fclk_out_cland_up(cland_clock_{ident(pn)})")
                for e in self.collector["edges"]:
                    if e["dst"]!=pn:continue
                    i=e["dst_index"];child=ident(e["src"])
                    ro = mon_out.get(e["src"])
                    if ro is not None:      # through its R-REACH-1 relays
                        conn += [f"        .cland_dn_ready_{i}({ro[0]})",f"        .cland_dn_fault_{i}({ro[1]})"]
                        if e["seam"]:conn.append(f"        .fclk_in_cland_dn_{i}({ro[2]})")
                        continue
                    conn += [f"        .cland_dn_ready_{i}(cland_ready_{child})",f"        .cland_dn_fault_{i}(cland_fault_{child})"]
                    if e["seam"]:conn.append(f"        .fclk_in_cland_dn_{i}(cland_clock_{child})")
            # CLAND-TIE-1: declared tieable children this instance does not use (or an instance outside the collector)
            tieable = ((self.types.get(p["type"], {}).get("clock", {}).get("landing_contract") or {}).get("tieable_children"))
            if tieable and self.collector:
                import landing_tie_children as LTC
                connected = {e["dst_index"] for e in self.collector["edges"] if e["dst"] == pn}
                conn += LTC.tie_connections(tieable, connected)
                conn += LTC.use_connections(tieable, connected)
            body = ",\n".join(conn + [body])
            text = text[:m.start()] + m.group(1) + body + m.group(3) + text[m.end():]
        if ansi and re.search(r"\(clk\)", text):
            raise LandingError("clock landing: native top still drives a partition pin from the die clk")
        if mon_out:
            text = text.rstrip("\n") + "\n" + "\n".join(MON_RELAY_RTL) + "\n"
        self.emitted_top = True
        return text

    def strap_declarations(self, binder_types=None):
        """MESO-STRAP-1: {type: {strap port: width}} of the strap form (binder_types: {binder type: plan type} for
        binder T__vN splits), for the parent strap manifest the tie-off audit reads."""
        if not self.strap:
            return {}
        out = {}
        for bt, pt in (binder_types or {t: t for t in self.strap["types"]}).items():
            if pt in self.strap["types"]:
                out[bt] = dict(self.strap["types"][pt]["straps"])
        return out

    def strap_expected(self):
        """MESO-STRAP-1: {instance: {strap port: (width, value)}} = count_align_bind.strap_ties tie values"""
        if not self.strap:
            return {}
        return {q: {sp: (self.strap["types"][v["type"]]["straps"][sp], v["values"][sp]) for sp in v["values"]}
                for q, v in self.strap["instances"].items()}

    def land_slots(self, tn):
        """kit land_slots.json of plan type tn for face_guard (DIE-HEAD-21; face_guard.kit_land / land_spec), or None.
        Only the count-aligned ring (ot_dp_clk_landing_ca / _cas -> ot_meso_ring_ca) is declared: its writer stores
        s_d[slot] <= t_d under the write-count enable (own-Q hold, no ICG), i.e. face_guard form "hold_mux", with D =
        the ring DEPTH type_rtl emits for that bus.  With the dataflow monitor the ring d = {cland_dn_fault_b,
        cland_dn_ready_b, b}, so both status pins land the same D slots.  The ring's forwarded START cland_fstart_in_b
        (t_rst_n of the ring writer + p_start of the count origin; no face flop: it would shift the count frame by one
        cycle) is declared {"form": "ring_start", "ring": b}: face_guard proves its fan-out ends only in ring b's writer
        flops and the origin's start sampler flops.  Schema land_slots/2 (/1 had no ring_start entries; face_guard
        ignores the schema string; older guards refuse unknown forms, fail-closed). The dedicated START input has
        explicit origin_start metadata naming its emitted origin instance, even when this type has no input ring. None:
        no count-aligned table or no landed input on tn (the default ot_dp_clk_landing ring and non-landed kits stay as
        they are)."""
        if getattr(self, "legs_by_type", {}).get(tn):
            # STREET-LEG: each start pin of a street is sampled by the first relay of its lane only
            return {"schema": LAND_SLOTS_SCHEMA, "buses": {f"cland_fstart_in_{v['in_bus']}":
                    {"form": "origin_start", "origin": f"u_cland_leg_{v['slot']}_0"} for v in self.legs_by_type[tn]}}
        cat = self.ca_type.get(tn) if self.ca else None
        # CA-MIXED-1: only the count-aligned rings (a ring landing keeps the default ring, which is not declared)
        ins = _cam(self, tn)["inputs"]
        if not cat:
            return None
        buses = {}
        for b in sorted(ins):
            # DIE-HEAD-59 11-03 (DH59-FG): FREG-1 puts one rising-fclk face flop in front of the ring, so d, the status
            # pins and the start end in ordinary face registers (1 load each): no hold_mux / ring_start declaration.
            wr = ring_write_reg(self.plan, tn, b)
            if wr and wr["freg"]:
                continue
            d = {"D": int(cat["rings"][b]["depth"]), "form": "hold_mux"}
            for n in [b] + ([f"cland_dn_ready_{b}", f"cland_dn_fault_{b}"] if self.dataflow else []):
                buses[n] = dict(d)
            buses[f"cland_fstart_in_{b}"] = {"form": "ring_start", "ring": b}    # emitted with every ca landed input
        role = cat["role"]
        origin = None
        if role[0] == "child" and role[1] == START_PIN_IN:
            origin = "u_cland_origin"
        elif role[0] in ("strap", "rolestrap"):
            # _origin_rolestrap_rtl emits both a strap origin and a relay.
            # The relay declaration below is independent of the origin sampler.
            strap = role[1] if role[0] == "rolestrap" else role
            tree_buses = strap[1]
            if START_PIN_IN in tree_buses:
                origin = (f"u_cland_origin_t{tree_buses.index(START_PIN_IN)}" if len(tree_buses) > 1 else "u_cland_origin")
        if role[0] == "relay" and self.types[tn].get("landing_relay_start_copy", False):
            # The existing same-clock relay is the typed count-origin sampler.
            # Its input is die-timed; adding another input FF would shift K.
            buses["cland_rstart_in"] = {"form": "origin_start", "origin": "u_cland_rstart_rx"}
            if _relay_rx_extra_stages(self.types[tn]) >= 1:
                # FACEDECL (HEAD-TOOLS-FACEGUARD 11-25): with RELAY-RX-STAGES the pin cland_rstart_in is sampled only by the first
                # rx stage u_cland_rstart_rx_p0 (ot_dp_landing_relay, or the bare ot_dp_rrelay pin flop under rx_pin_plain).  The
                # rx flop and every FSTART/writer-start copy sample the last stage's Q, not the pin, so they are not samplers of
                # this start; declaring them as copies/stages made the guard reject the type (land_slot, 1/5374).
                buses["cland_rstart_in"]["origin"] = "u_cland_rstart_rx_p0"
                return {"schema": LAND_SLOTS_SCHEMA, "buses": buses}
            # Declare the actual first sampler of the original input. Writer
            # transport changes the direct D loads; the final FSTART face flop
            # is no longer a same-D copy after an explicit writer branch.
            cfg = self.types[tn].get("clock", {}).get("landing_writer_start") or {}
            copies, stages = [], []
            next_relays = {}
            # R-REACH-1 share_trunk: stage 0 of a branch whose first stage equals another branchs is that branchs
            # one kept relay (_writer_start_rtl names it after reader_start_owners), so declare the emitted owner
            # instance once instead of a per-branch name the RTL never built.
            owners = reader_start_owners(cfg) if cfg.get("share_trunk") else {}
            for b in sorted(_cam(self, tn)["outputs"]):
                if b not in cfg.get("branches", {}):
                    copies.append(f"u_cland_fstart_{b}")
                elif not cfg.get("reuse_relay_origin", False):
                    # Samples the same input, but on its own local raw reset and feeding the next relay: not a copy.
                    ob = (owners.get(b) or [b])[0]
                    name = f"u_cland_writer_start_{ident(ob)}_0"
                    if name not in stages:
                        stages.append(name)
                    # Two branches can share both stages. Count distinct emitted
                    # successors, using the same prefix owners as _writer_start_rtl.
                    if len(owners.get(b, ())) >= 2:
                        successor = f"u_cland_writer_start_{ident(owners[b][1])}_1"
                        next_relays.setdefault(name, set()).add(successor)
            if self.tstart and self.tstart["type_pins"].get(tn, {}).get(START_PIN_OUT):
                copies.append("u_cland_tstart_o")
            if copies:
                # Every named private export is a physical same-D/reset/clock
                # copy of the typed origin, never an arbitrary extra sampler.
                buses["cland_rstart_in"]["copies"] = copies
            if stages:
                buses["cland_rstart_in"]["stages"] = stages
                shared = {s: sorted(row) for s, row in next_relays.items() if len(row) > 1}
                if shared:
                    buses["cland_rstart_in"]["stage_fanout"] = shared
        if role[0] == "rolestrap" and _relay_rx_extra_stages(self.types[tn]) >= 1:
            # ROLESTRAP-RX-STAGES (QC-FWV1-F51 11-25): the pin cland_rstart_in is sampled only by u_cland_rstart_rx_p0 (as FACEDECL)
            buses["cland_rstart_in"] = {"form": "origin_start", "origin": "u_cland_rstart_rx_p0"}
        if origin:
            buses[START_PIN_IN] = {"form": "origin_start", "origin": origin}
        return {"schema": LAND_SLOTS_SCHEMA, "buses": buses} if buses else None

    def manifest(self):
        by_lane = defaultdict(int)
        for r in self.rows:
            by_lane[r["lane"]] += int(r["added_cycles"])
        result = dict(schema="opentallas.clock_landing_rtl.v1",
                    implemented=self.emitted_top and self.emitted_types == set(self.types),
                    physical_qualified=False,
                    added_cycles_per_crossing=("per landing: count_aligned or ring (CA-MIXED-1)" if getattr(self, "mixed", False) else
                        "count_aligned (per crossing)" if self.ca else
                        "legacy per crossing: base3 + explicit input capture" if any(r.get("input_capture_cycles") for r in self.rows) else 3),
                    count_aligned=bool(self.ca),
                    count_straps=self.strap,
                    **({"clock_landing_sidecar": self.sidecar} if getattr(self, "sidecar", None) else {}),
                    **({"count_frame": self.frame.meta()} if getattr(self, "frame", None) else {}),
                    crossings=len(self.rows), ports=self.rows,
                    lane_added_cycles=dict(sorted(by_lane.items())),
                    types=self.by_type, reset_placements=self.reset_placements,
                    collector=self.collector,
                    observer_source=getattr(self,"observer_source",None),
                    forwarded_clock_only_inputs=self.forwarded_clock_only_inputs,
                    emitted_modules=getattr(self,"emitted_modules",None),
                    remaining_gates=["placed clock/status pins", "landing ring window STA",
                                     "trained region calendar offsets", "token pass"])
        if self.leg_rows:
            result["street_legs"] = dict(
                legs=[dict(v, lane=r["lane"]) for r in self.leg_rows for v in (self.legs[r["dst"]][r["dst_bus"]],)],
                relays=getattr(self, "leg_sites", {}))
        if getattr(self, "monitor_relay_sites", None):
            result["monitor_relay_sites"] = self.monitor_relay_sites
        if getattr(self, "mixed", False):
            result["count_aligned_mixed"] = dict(
                count_aligned=sum(1 for r in self.rows if r.get("landing_form") == "count_aligned"),
                ring=sum(1 for r in self.rows if r.get("landing_form") == "ring"),
                ca_types={tn: dict(v) for tn, v in sorted(self.ca_by_type.items()) if v["inputs"] or v["outputs"]})
        pending = getattr(self, "regional_source_pending", {})
        if pending:
            result["implemented"] = False
            result["regional_source_pending"] = pending
            result["remaining_gates"].append("regional source/global consumers listed in regional_source_pending")
        return result


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan")
    ap.add_argument("crossings")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    result = requirements(json.loads(Path(args.plan).read_text()), json.loads(Path(args.crossings).read_text()))
    Path(args.out).write_text(json.dumps(result, indent=1) + "\n")
    print(json.dumps({k: result[k] for k in ("crossings", "type_count_before", "type_count_after",
                                            "required_new_scalar_pins", "added_live_data_storage_flops")}))
