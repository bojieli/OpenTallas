#!/usr/bin/env python3
"""adv_stn_src_hop.py -- ADV-STN-SRC-HOP (KV-PV-REBUILD, COORD 12-17 GO; ADVISORY by default, a gate only with OT_ADV_STN_SRC_HOP_GATE=1).

Hops from a SEATED source register to the station it feeds, per source and per bit, longer than the reach (cbc_rules.REACH_GATE_UM, 405 um);
and plan-only legs with no / too few stations.  Two real misses (KV, 12-16):

CASE 1  kv3_pv_v6e (TT -962 ps).  IST row conn=bus:o_astk_E__..._p_2: from_um (1687.5, 0), stations regs_um 1501,170 / 1126,189 / 751,171 / 375,171.
        Every plan hop from from_um is <= 405 um (first hop 357 um), so every check that starts at from_um passed (adv_bitscycle, adv_path_seat,
        adv_seatgap, leg405_perbit.internal_census: the last takes a real source only from a PLACED geom.tsv).  adv_hop_gap judged 0 of 7,251 nets:
        the u_ist_* stations have no relay_sites seat and its u_bin lookup reads '<inst>/q[0]' where the plan keys are '<inst>.q[i]'.
        The bound RTL shares the first station between THREE sources (one ot_dp_st #(.W(768)) concat); the astk_E source register u_bin_i_astk_E...
        is seated by rs_place_all at about (485, 1451): the real first hop is 2,297 um.
        This check takes the d expression of every plan station u_ist_<bus>_<j> from the bound RTL and resolves EVERY d bit to its source register
        and source bit (adv_hop_gap's expr_bits + SegResolver).  Per source it measures, per bit, seat(source bit) -> the station site of THAT d bit:
          * the row's bit_sites_um bank j (one bank per regs_um entry, width + 1 sites per stage: kit_istations.py:313 validates len(banks) == len(regs_um)
            for internal_stations; explicit_stage0 is an ft_slots key only and is not read here) when the row has per-bit sites, else regs_um[j].
            A row whose bank count differs from its regs_um count is UNKNOWN (UNKNOWN-STATION line), never guessed;
          * a source that is itself a plan station u_ist_<bus>_<k> is seated at its own site (regs_um[k] / bank k).
        Statuses per source: FLAG (worst seated bit > reach: stations needed = ceil(worst / reach) - 1, est ps over at adv_hop_gap.PS_PER_UM),
        OK (every bit seated and <= reach), UNSEATED (some bits have no seat: UNKNOWN, never clean; the seated bits are still judged and a FLAG wins).
        Source bits whose driver is not an ot_dp_st / ot_dp_dly stage (a hard-core pin, logic, an unresolved net) are reported as an
        UNRESOLVED-BITS row with their count: the resolved bits are compared with the station width, never assumed to be all of it.
        Station j > 0 judges only sources other than station j-1 of the same chain (a source joining late); the planned regs_um hops are the
        scope of the other checks.  Only the d path is traced (not eq -> ea).
        Every plan row and every RTL station that is NOT judged gets an UNKNOWN line, never silence: station names of the kit's other forms
        (u_ist_<bus>__og<name>_<j>, u_ist_<bus>__<cores>_<g>_<j>; kit_istations.or_group_names / core chains), stations whose bus has no plan row,
        plan rows (with regs_um) with no u_ist_<bus>_0 in the bound RTL, a type with neither bound rtl/<module>.sv nor rtl/<module>__pv*.sv,
        a row whose bit_sites_um bank count differs from regs_um, the same station differing between two pv files (PV-DISAGREE).
        Seats: relay_sites '<inst>.q[i]' (and '<inst>/q...'); a MEASURED seat (seats= / OT_ADV_STN_SRC_HOP_SEATS, JSON {type: {inst: [x, y]}}) is used ONLY
        for a register the plan has no seat for; where both exist the plan seat is used and a SEAT-DISAGREE WARN names the distance.
        A bound RTL is needed for this part (strict bind out beside the plan / under the tree, as ADV-HOP-GAP); without it a 'not checked' line says so.
        The same instance in <module>.sv and <module>__pv*.sv is judged once (the first file in sort order); if a later file carries the same station
        with a different d expression or declared W, an UNKNOWN PV-DISAGREE line says so (no silent first-file verdict).  Nothing ties rtl/<module>__pv*.sv
        to the current bind_report.json: a stale pv file is judged as bound (same exposure as adv_hop_gap).
        GATE SCOPE, by design: under OT_ADV_STN_SRC_HOP_GATE=1 only FLAG rows (a measured hop over the reach), a failed run, an unreadable seats file,
        a plan/die reach disagreement and (post-bind runs only) a MISSING strict bind out (the source-seat check could not run at all: FAIL, plan-only leg rows still run) fail.
        UNSEATED and UNKNOWN rows stay WARN: a gated run with 0 of 256 source bits seated still PASSES, and so does a bind out whose rtl/ is empty
        (UNKNOWN-TYPE WARN, 0 stations judged).
        The missing-bind FAIL applies only to a post-bind run (the CLI main(), findings(require_bind=True)).  Through plan_advisory (the in-bind and
        standalone PRE, which run BEFORE the bind out exists) the same line stays WARN even under the gate, so the gate never refuses the first bind of
        a plan; FLAG lines FAIL there as before.  The gate certifies the hops it could measure,
        not that every source was measured; read the UNSEATED / UNKNOWN lines and the summary counts.
        The reach is cbc_rules.REACH_GATE_UM (405 um), not die.reach_um; a plan whose die.reach_um differs gets a REACH-MISMATCH line (WARN, FAIL under the gate); a die.reach_um that is absent or not a number gets a
        'reach not cross-checked' WARN (WARN also under the gate: an invalid plan is the schema gate's to refuse, this check only says it did not cross-check).

CASE 2  kv3_pv_v5n (TT -1,582 ps), lane L2776: receiver leg i_vport_E_N_vo_d3_p (12 bits) -> face:o_vport_E_N_vo_d3 (652 bits); note 'routed 1149 um round
        the hard cores, 0 register stage(s) credited'.  Plan only, per internal_stations row, on the leg length L (cutroute_stage note: 'street widened the
        path to N um', else 'routed N um'; else the Manhattan length from_um -> regs_um -> to_um):
          the count the generator's own rule asks for: need = wire_pipe.hop_need(0, L, {hop_limit_um: reach}) = ceil(L / reach) - 1 (the geometric hop law
          wire_pipe.plan_hop_limit / cbc REACH_GATE_UM) minus the 'N register stage(s) credited' of the note (cutroute_stage: n = max(0, count - rg)).
          ZERO-STATION  the row has no station (regs_um empty) and need > 0;  UNDER-STAGED  stations < need.
        A leg the generator wrote NO row for (it writes none when its count is 0, cutroute_stage.py) cannot be seen here.
        UNSTAGED-BITS (UNKNOWN WARN, never a FAIL): a station row whose note says '-> face:<bus>' with routed > reach, on a bus wider than the rows' bits.
        The routed length belongs to the narrow cut piece, not to the other bits, so this is a question (resolve those bits' sources from the bound RTL),
        not a verdict.

    findings(raw, plan_path, tree=None, bind_out=None, **kw) -> ["WARN ADV-STN-SRC-HOP ..."]  (FAIL lines for FLAGs with the gate env)
    rows(raw, plan_path, tree=None, bind_out=None, **kw) -> (rows, stats)
        row = dict(type, kind, status, conn, src, bits, seated, hop_um (worst), mean_hop_um, plan_hop_um, stations, over_ps, ...);
        kind SRC-HOP / LEG / UNSTAGED-BITS / UNKNOWN-STATION / UNKNOWN-ROW / UNKNOWN-TYPE / SEAT-DISAGREE; status FLAG / OK / UNSEATED / UNKNOWN.
    postbind(raw, plan_path, bind_out) -> info: the ONE post-bind call, made by bind.py at the end of a successful strict bind (the first bind of a plan
        has no bind out for the in-bind PRE, so this is where the real bug class is judged).  ADVISORY by default there (owner rule: only sign-off-blocking defects block a build); OT_ADV_STN_SRC_HOP_POSTBIND=gate is the explicit opt-in (a FAIL line is then a bind error,
        bind_report.json n_errors > 0, exit 1); =warn / unset is advisory, =off skips it.  Receipt OUT/adv_stn_src_hop.json.
    SOURCE-BEYOND-BANKS: a source register that is a plan station u_ist_<bus>_<k> named beyond the row (k >= regs_um, or a bit >= its bank width) is a
        row naming station, index and width: FAIL under the gate, UNKNOWN WARN otherwise.
    PV-DISAGREE compares the d expression with whitespace removed and the declared W (whitespace-tolerant); nothing else is normalised.
    kw: seats ={type: {register instance: (x, y)}}, types = set of type names, max_lines, require_bind (default False; main() passes True).
    env: OT_ADV_STN_SRC_HOP_SEATS = JSON file of the same seats; OT_ADV_STN_SRC_HOP_GATE=1: FLAG lines (and a failed run) become FAIL lines,
         never truncated, and main() exits 1.  Runtime: about 0.1 s for the 22 stations of the real kv3_pv_v6e (2.7 MB RTL); under plan_advisory the
         per-check cap is OT_PLAN_ADVISORY_TIMEOUT_S (120 s), after which the line is 'not checked'.
"""
import contextvars
import functools
import glob
import json
import math
import os
import re
import sys
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import adv_hop_gap as H  # noqa: E402

CHECK = "ADV-STN-SRC-HOP"
REACH_UM = 405.0
MAX_LINES = 20
GATE_ENV = "OT_ADV_STN_SRC_HOP_GATE"
SEATS_ENV = "OT_ADV_STN_SRC_HOP_SEATS"
POSTBIND_ENV = "OT_ADV_STN_SRC_HOP_POSTBIND"
POSTBIND_TIMEOUT_ENV = "OT_ADV_STN_SRC_HOP_POSTBIND_TIMEOUT_S"
POSTBIND_TIMEOUT_S = 120.0
DISAGREE_UM = 1.0
_IST = re.compile(r"^u_ist_(.+)_(\d+)$")
_ROUTED = re.compile(r"routed\s+(\d+(?:\.\d+)?)\s*um")
_WIDENED = re.compile(r"widened the path to\s+(\d+(?:\.\d+)?)\s*um")
_CREDITED = re.compile(r"(\d+)\s+register stage\(s\) credited")
_FACE = re.compile(r"->\s*face:([A-Za-z_][\w]*)")


_GATE_CV = contextvars.ContextVar("adv_stn_src_hop_gate", default=None)      # postbind() sets it for its own run: the process env is never touched


def gate_on():
    v = _GATE_CV.get()
    return v if v is not None else os.environ.get(GATE_ENV, "") == "1"


def _norm_ws(expr):
    """the PV-DISAGREE comparison key of a d expression: WHITESPACE ONLY is cosmetic (every whitespace run removed); any other character differs"""
    return re.sub(r"\s+", "", str(expr or ""))


_W_INST = re.compile(r"#\s*\(((?:[^()]|\([^()]*\))*)\)\s*\\?([A-Za-z_][\w$]*)\s*\(")      # `#( params ) name (`, one nesting level inside the list
_W_PARAM = re.compile(r"\.\s*W\s*\(\s*(?:\d+\s*'\s*[sS]?[dD]\s*)?(\d+)\s*\)")                  # .W(768), . W ( 768 ), .W(32'd768), after other parameters


@functools.lru_cache(maxsize=16)
def _declared_ws(text):
    """{instance name: declared W} of EVERY `ot_dp_st #(...) name (` of a file, read in ONE pass (a whole-file regex per station was 59% of a full KV run)"""
    out = {}
    for m in _W_INST.finditer(text):
        w = _W_PARAM.search(m.group(1))
        if w and m.group(2) not in out:
            out[m.group(2)] = int(w.group(1))
    return out


def _declared_w(text, name):
    """the W of `ot_dp_st #(.W(n)) <name> (`, whitespace-tolerant (see _W_PARAM); None when not declared.  One cached pass per file."""
    return _declared_ws(text).get(str(name).lstrip("\\"))


def _reach():
    try:
        import cbc_rules as C
        return float(getattr(C, "REACH_GATE_UM", REACH_UM))
    except Exception:  # noqa: BLE001
        return REACH_UM


def _label(inst):
    m = re.match(r"u_b(?:in|out)_(.+)$", inst)
    return m.group(1) if m else inst


def _hop_need(L, reach):
    """wire_pipe.hop_need(0, L, {hop_limit_um: reach}): ceil(L / limit) - 1 internal stages keep every equal-arc hop <= limit"""
    try:
        import wire_pipe as WP
        return int(WP.hop_need(0, L, {"hop_limit_um": reach}))
    except Exception:  # noqa: BLE001
        return max(0, math.ceil(L / reach - 1e-9) - 1)


def _stage_drivers(insts, widths):
    # Keep the q offset even when one register drives several concatenated slices.
    drv = {}
    for name, (mod, _path, conns) in insts.items():
        if H.SKIP_MOD.match(mod) or not H.STAGE_MOD.match(mod):
            continue
        for offset, width, bits in H._lsb(H.expr_segs(conns.get("q", ""), widths) or []):
            if len(bits) == 1:
                src = next(iter(bits))
                if src[0] == "b":
                    drv.setdefault(src[1], []).append((name, src[2], src[2] + width, offset))
    return drv


def _source_bit(resolver, drivers, net, bit):
    """Trace a single wire through slice and concat assignments to its actual q index."""
    for _ in range(4 * H.TRACE_DEPTH):
        if bit is None or resolver.skip.match(net):
            return None
        hits = [(inst, off + bit - lo) for inst, lo, end, off in drivers.get(net, ()) if lo <= bit < end]
        maps = [(lo, srcs) for lo, hi, srcs in resolver._map(net) if lo is None or lo <= bit <= hi]
        if hits:
            return hits[0] if len(hits) == 1 and not maps else None
        if len(maps) != 1:
            return None
        lo, srcs = maps[0]
        if lo is None or len(srcs) != 1:
            return None
        src = next(iter(srcs))
        if src[0] != "b":
            return None
        net, bit = src[1], src[2] + bit - lo
    return None


def ist_rows(t):
    return {str(e.get("conn")): e for e in t.get("internal_stations") or [] if isinstance(e, dict) and e.get("conn")}


def _sites(row, j, width):
    """-> (list of per-d-bit (x, y) or None, source) of station j of a row: bit_sites_um bank, else regs_um[j]"""
    regs = [tuple(r[:2]) for r in row.get("regs_um") or [] if H._xy(r)]
    banks = row.get("bit_sites_um")
    if banks:
        if not all(isinstance(b, (list, tuple)) for b in banks):
            return None, "bank-type"                                       # a bank that is not a list of sites: named by the caller, never a TypeError
        if len(banks) != len(regs):                                        # kit_istations.py:313: never guessed, for a station AND for a source that is one
            return None, "bank-count"
        if 0 <= j < len(banks):                # kit_istations.py:313: one bank per regs_um entry
            b = banks[j]
            return [H._xy(p) for p in b[:width]] + [None] * max(0, width - len(b)), "bit_sites_um"
    if j < len(regs):
        return [regs[j]] * width, "regs_um"
    return None, "none"


def _beyond_banks(ists, inst, bl):
    """a source that is a plan station u_ist_<bus>_<k> but is named beyond the row's stations / banks -> (reason, index, width) or None.
    A station index k >= len(regs_um) names no station; a source register bit b >= len(bank k) names no site (width = len(bank), the epoch site included).
    Never an IndexError, never silence: the caller writes a named row (a FAIL under the gate)."""
    m = _IST.match(inst)
    row = ists.get("bus:" + m.group(1)) if m else None
    if row is None:
        return None
    k = int(m.group(2))
    regs = [r for r in row.get("regs_um") or [] if H._xy(r)]
    banks = row.get("bit_sites_um")
    if k >= len(regs):
        return f"station index {k} beyond the {len(regs)} station(s) of row bus:{m.group(1)}", k, len(regs)
    if banks and len(banks) == len(regs):
        w = len(banks[k]) if isinstance(banks[k], (list, tuple)) else 0
        far = sorted({b for _i, b in bl if b >= w})
        if far:
            return f"register bit {far[0]} ({len(far)} bit(s) from {far[0]}) beyond the bank width {w} of bank {k}", far[0], w
    return None


def _plan_seats(rs, inst):
    """{reg bit: (x, y)} of the plan's relay_sites seats of a register ('<inst>.q[i]' / '<inst>/q[i]')"""
    out = {}
    for pre in (inst + ".q[", inst + "/q["):
        for k, v in rs.items():
            if k.startswith(pre) and k.endswith("]") and H._xy(v):
                try:
                    out[int(k[len(pre):-1])] = H._xy(v)
                except ValueError:
                    pass
    return out


def src_rows(tn, t, files, over, reach, stats, seen):
    """CASE 1 rows of one type from its bound RTL files"""
    out = []
    rs = t.get("relay_sites") if isinstance(t.get("relay_sites"), dict) else {}
    ists = ist_rows(t)
    judged0 = set()
    seat_cache = {}

    def seats_of(inst, nbits):
        """-> (callable bit -> (x, y) or None, how)"""
        if inst in seat_cache:
            return seat_cache[inst]
        res = None
        m = _IST.match(inst)
        if m and ("bus:" + m.group(1)) in ists:                       # a plan station: seated at its own site
            row = ists["bus:" + m.group(1)]
            pts, _how = _sites(row, int(m.group(2)), max(nbits, 1) + 64)
            if pts:
                res = (lambda b, pts=pts: pts[b] if 0 <= b < len(pts) else None, "plan station")
        if res is None:
            ps = _plan_seats(rs, inst)
            if ps:
                res = (lambda b, ps=ps: ps.get(b), "relay_sites")
                o = H._xy(over.get(inst))
                if o:                                                   # measured seat where the plan has one: plan wins, say so
                    cx = sum(p[0] for p in ps.values()) / len(ps)
                    cy = sum(p[1] for p in ps.values()) / len(ps)
                    d = H._man(o, (cx, cy))
                    if d > DISAGREE_UM:
                        out.append(dict(type=tn, kind="SEAT-DISAGREE", status="UNKNOWN", conn="", src=_label(inst), bits=len(ps), hop_um=round(d, 1),
                                        plan_hop_um=None, stations=0, over_ps=0, measured=o, plan_seat=(round(cx, 1), round(cy, 1))))
            elif H._xy(over.get(inst)):
                o = H._xy(over.get(inst))
                res = (lambda b, o=o: o, "measured")
        seat_cache[inst] = res or (lambda b: None, "none")
        return seat_cache[inst]

    for fp in files:
        try:
            with open(fp, errors="replace") as f:
                text = f.read()
        except OSError:
            continue
        insts, assigns = H.parse_wrapper(text)
        widths = H.decl_widths(text)
        drivers = _stage_drivers(insts, widths)
        resolver = H.SegResolver(assigns, widths, {}, H.SKIP_NET)
        for name, (mod, _path, conns) in insts.items():
            if not name.startswith("u_ist_") or not H.STAGE_MOD.match(mod):
                continue
            sig = (_norm_ws(conns.get("d", "")), _declared_w(text, name))     # whitespace-only differences are not a disagreement
            if (tn, name) in seen:                                     # <module>.sv and <module>__pv*.sv carry the same instance
                if seen[(tn, name)] != sig:
                    out.append(dict(type=tn, kind="UNKNOWN-STATION", status="UNKNOWN", conn="", src=name, bits=0, hop_um=None, plan_hop_um=None,
                                    stations=0, over_ps=0, why=f"PV-DISAGREE: {os.path.basename(fp)} carries this station with a different d / W than the first file: only the first is judged"))
                continue
            seen[(tn, name)] = sig
            m = _IST.match(name)
            row = ists.get("bus:" + m.group(1)) if m else None
            j = int(m.group(2)) if m else -1
            if row is None or j >= len([r for r in row.get("regs_um") or [] if H._xy(r)]):
                out.append(dict(type=tn, kind="UNKNOWN-STATION", status="UNKNOWN", conn="", src=name, bits=0, hop_um=None, plan_hop_um=None,
                                stations=0, over_ps=0, why="station form / name with no plan row (og / core-chain form, or beyond regs_um): not judged"))
                continue
            conn = row["conn"]
            if j == 0:
                judged0.add(conn)
            banks = row.get("bit_sites_um")
            if banks and len(banks) != len([r for r in row.get("regs_um") or [] if H._xy(r)]):
                out.append(dict(type=tn, kind="UNKNOWN-STATION", status="UNKNOWN", conn=conn, src=name, bits=0, hop_um=None, plan_hop_um=None,
                                stations=0, over_ps=0, why="bit_sites_um bank count != regs_um count (kit_istations requires one bank per station): not judged"))
                continue
            if banks and not all(isinstance(b, (list, tuple)) for b in banks):
                out.append(dict(type=tn, kind="UNKNOWN-STATION", status="UNKNOWN", conn=conn, src=name, bits=0, hop_um=None, plan_hop_um=None,
                                stations=0, over_ps=0, why="bit_sites_um has a bank that is not a list of sites: not judged"))
                continue
            stats["stations"] += 1
            dbits = H.expr_bits(conns.get("d", ""), widths) if "d" in conns else None
            if not dbits:
                out.append(dict(type=tn, kind="UNKNOWN-STATION", status="UNKNOWN", conn=conn, src=name, bits=0, hop_um=None, plan_hop_um=None,
                                stations=0, over_ps=0, why="d is not a wiring expression of known nets: not judged"))
                continue
            W = len(dbits)
            declared = _declared_w(text, name)
            sites, _how = _sites(row, j, W)
            prev = f"u_ist_{m.group(1)}_{j - 1}" if j > 0 else None
            tgt0 = sites[0] if sites else None
            frm = H._xy(row.get("from_um"))
            plan_hop = H._man(frm, tgt0) if frm and tgt0 and j == 0 else None
            per = {}                                                    # source inst -> [(d bit, source bit)]
            unresolved = 0
            for pos, bs in enumerate(dbits):
                i = W - 1 - pos                                         # expr_bits is MSB first
                hit = _source_bit(resolver, drivers, *next(iter(bs))) if len(bs) == 1 else None
                if hit is None:
                    unresolved += 1
                else:
                    per.setdefault(hit[0], []).append((i, hit[1]))
            if declared is not None and declared != W:
                unresolved += abs(declared - W)
            for inst, bl in sorted(per.items()):
                if prev and inst == prev:
                    continue
                seat, how = seats_of(inst, max(b for _i, b in bl) + 1)
                bey = _beyond_banks(ists, inst, bl)
                if bey:                                                 # a named row, not one 'not checked' line for the whole run
                    out.append(dict(type=tn, kind="UNKNOWN-STATION", status="UNKNOWN", conn=conn, src=f"{name} <- {inst}", bits=len(bl), hop_um=None,
                                    plan_hop_um=None, stations=0, over_ps=0, gate_fail=True, index=bey[1], width=bey[2],
                                    why=f"SOURCE-BEYOND-BANKS: source {inst} named beyond its banks ({bey[0]})"))
                hops, miss = [], 0
                for i, b in bl:
                    s, tpt = seat(b), (sites[i] if sites and i < len(sites) else None)
                    if s is None or tpt is None:
                        miss += 1
                    else:
                        hops.append(H._man(s, tpt))
                worst = max(hops) if hops else None
                base = dict(type=tn, kind="SRC-HOP", conn=conn, station=name, src=_label(inst), bits=len(bl), seated=len(hops), seat_how=how,
                            plan_hop_um=plan_hop, hop_um=None if worst is None else round(worst, 1),
                            mean_hop_um=None if not hops else round(sum(hops) / len(hops), 1))
                if worst is not None and worst > reach:
                    out.append(dict(base, status="FLAG", stations=max(0, math.ceil(worst / reach) - 1), over_ps=int(round((worst - reach) * H.PS_PER_UM))))
                else:
                    out.append(dict(base, status="UNSEATED" if miss else "OK", stations=0, over_ps=0))
            if unresolved:
                out.append(dict(type=tn, kind="SRC-HOP", conn=conn, station=name, src="(unresolved bits: not a stage register)", bits=unresolved,
                                seated=0, seat_how="none", status="UNSEATED", plan_hop_um=plan_hop, hop_um=None, mean_hop_um=None, stations=0, over_ps=0))
    for conn, row in sorted(ists.items()):
        if row.get("regs_um") and conn not in judged0:
            out.append(dict(type=tn, kind="UNKNOWN-ROW", status="UNKNOWN", conn=conn, src=conn[4:], bits=row.get("bits") or 0, hop_um=None,
                            plan_hop_um=None, stations=0, over_ps=0, why="plan row has no u_ist_<bus>_0 in the bound RTL: not judged"))
    return out


def _routed_um(note):
    n = str(note or "")
    w = _WIDENED.search(n)
    if w:
        return float(w.group(1))
    r = _ROUTED.search(n)
    return float(r.group(1)) if r else None


def leg_rows(tn, t, reach):
    """CASE 2 rows of one type, plan only"""
    out = []
    buses = {b.get("name"): b for b in t.get("buses") or [] if isinstance(b, dict)}
    cover = {}
    for e in t.get("internal_stations") or []:
        if not isinstance(e, dict):
            continue
        regs = [r[:2] for r in e.get("regs_um") or [] if H._xy(r)]
        k = len(regs)
        conn = str(e.get("conn"))
        note = e.get("note")
        L = _routed_um(note)
        how = "note"
        if L is None:
            pts = [e.get("from_um")] + regs + [e.get("to_um")]
            if all(H._xy(p) for p in pts):
                L, how = sum(H._man(a, b) for a, b in zip(pts, pts[1:])), "geometry"
        if L is None:
            continue
        cr = _CREDITED.search(str(note or ""))
        need = max(0, _hop_need(L, reach) - (int(cr.group(1)) if cr else 0))
        bits = e.get("bits")
        if bits is None:
            bits = (buses.get(conn[4:]) or {}).get("width") or 0
        if need > k and L > reach:
            out.append(dict(type=tn, kind="LEG", status="FLAG", conn=conn, src="ZERO-STATION" if k == 0 else "UNDER-STAGED", bits=bits,
                            hop_um=round(L / (k + 1), 1), routed_um=L, length_how=how, stations_have=k, need=need, plan_hop_um=None,
                            stations=need - k, over_ps=int(round((L / (k + 1) - reach) * H.PS_PER_UM))))
        m = _FACE.search(str(note))
        if m and how == "note":
            c = cover.setdefault(m.group(1), [0, 0.0, []])
            c[0] += int(bits or 0)
            c[1] = max(c[1], L)
            c[2].append(conn)
    for bus, (covered, routed, conns) in sorted(cover.items()):
        b = buses.get(bus)
        width = int((b or {}).get("width") or 0)
        if b and routed > reach and covered < width:
            out.append(dict(type=tn, kind="UNSTAGED-BITS", status="UNKNOWN", conn="bus:" + bus, src=bus, bits=width - covered, width=width,
                            covered=covered, routed_um=routed, via=conns, hop_um=round(routed, 1), plan_hop_um=None,
                            stations=max(0, math.ceil(routed / reach) - 1), over_ps=0))
    return out


def _load_seats(kw):
    over = kw.get("seats")
    if over is None and os.environ.get(SEATS_ENV):
        with open(os.environ[SEATS_ENV]) as f:
            over = json.load(f)
    return over or {}


def rows(raw, plan_path, tree=None, bind_out=None, **kw):
    reach = _reach()
    stats = dict(types=0, bound=0, stations=0, bind_out=None, reach=reach, seats_file=os.environ.get(SEATS_ENV) if not kw.get("seats") else "seats=",
                 seats_error=None, plan_rows=0)
    bt = kw.get("bind_types")                                           # postbind: the bind's own rep["types"], before bind_report.json is written
    B = bind_out if (bt is not None and bind_out and os.path.isdir(os.path.join(bind_out, "rtl"))) else H._find_bind_out(raw, plan_path, tree, bind_out)
    stats["bind_out"] = B
    try:
        over = _load_seats(kw)
    except (OSError, ValueError) as e:                                  # a bad seats file must not drop the plan-only rows
        over, stats["seats_error"] = {}, f"{type(e).__name__}: {str(e)[:150]}"
    rtypes, rtl = {}, None
    if B:
        if bt is not None:
            rtypes = bt if isinstance(bt, dict) else {}
        else:
            with open(os.path.join(B, "bind_report.json")) as f:
                rtypes = json.load(f).get("types") or {}
        rtl = os.path.join(B, "rtl")
    used = {p.get("type") for p in raw.get("partitions") or [] if isinstance(p, dict)}
    only = kw.get("types")
    out, seen = [], {}
    for tn, t in sorted((raw.get("partition_types") or {}).items()):
        if not isinstance(t, dict) or t.get("hard") is True or (used and tn not in used) or (only and tn not in only):
            continue
        stats["types"] += 1
        stats["plan_rows"] += len([e for e in t.get("internal_stations") or [] if isinstance(e, dict) and e.get("regs_um")])
        out.extend(leg_rows(tn, t, reach))
        if rtl:
            mod = (rtypes.get(tn) or {}).get("module") or t.get("module") or tn
            files = [x for x in [os.path.join(rtl, mod + ".sv")] + sorted(glob.glob(os.path.join(rtl, glob.escape(mod) + "__pv*.sv"))) if os.path.isfile(x)]
            if not files:                                               # a module that exists ONLY as <module>__pv*.sv is judged from it
                if t.get("internal_stations"):
                    out.append(dict(type=tn, kind="UNKNOWN-TYPE", status="UNKNOWN", conn="", src=mod, bits=0, hop_um=None, plan_hop_um=None, stations=0,
                                    over_ps=0, why=f"bound rtl/{mod}.sv is missing (and no {mod}__pv*.sv): the type's stations are not judged"))
                continue
            stats["bound"] += 1
            out.extend(src_rows(tn, t, files, over.get(tn) or {}, reach, stats, seen))
    out.sort(key=lambda r: (r["status"] != "FLAG", -(r["hop_um"] or 0), r["type"]))
    return out, stats


def _pfx(status):
    return "FAIL" if gate_on() and status == "FLAG" else "WARN"


def _f(v):
    return "?" if v is None else f"{v:,.0f}"


def findings(raw, plan_path, tree=None, bind_out=None, **kw):
    """WARN lines (FAIL for FLAGs and for a failed run with the gate env, never truncated) + a summary; never raises"""
    t0 = time.time()
    fail = "FAIL" if gate_on() else "WARN"
    try:
        if not isinstance(raw, dict) or not raw.get("partition_types"):
            return [f"{fail} {CHECK} not checked: plan has no partition_types"]
        rr, st = rows(raw, plan_path, tree, bind_out, **kw)
        reach = st["reach"]
        cap = int(kw.get("max_lines") or MAX_LINES)
        head, flags, warns = [], [], []
        nb = fail if kw.get("require_bind") else "WARN"                  # PRE runs (plan_advisory) precede the bind out: never refuse the first bind
        if not st["bind_out"]:
            head.append(f"{nb} {CHECK} source-seat hops not checked: no strict bind out (bind_report.json + rtl/) beside the plan or under the tree "
                        f"(the leg rows below are plan-only)" + (f"; {GATE_ENV}=1 refuses a post-bind run that did not check the source seats" if nb == "FAIL" else ""))
        dr = raw["die"].get("reach_um") if isinstance(raw.get("die"), dict) else None
        if isinstance(dr, bool) or not isinstance(dr, (int, float)) or not math.isfinite(dr):
            head.append(f"WARN {CHECK} die.reach_um absent or not a number ({dr!r}): reach not cross-checked against cbc_rules.REACH_GATE_UM {reach:g}")
        elif abs(float(dr) - reach) > 1e-6:
            head.append(f"{fail} {CHECK} REACH-MISMATCH: die.reach_um {dr:g} != cbc_rules.REACH_GATE_UM {reach:g} (this check uses {reach:g}); "
                        f"reconcile before trusting the hop verdicts")
        if st["seats_error"]:
            head.append(f"{fail} {CHECK} seats file {st['seats_file']} unreadable ({st['seats_error']}): measured seats not used")
        groups = {}
        for r in rr:
            if r["kind"] == "SRC-HOP":
                groups.setdefault((r["type"], r["conn"], r["station"]), []).append(r)
        unseated = {}
        for (tn, conn, station), g in sorted(groups.items()):
            bad = [r for r in g if r["status"] in ("FLAG", "UNSEATED")]
            if not bad:
                continue
            if not any(r["status"] == "FLAG" for r in g):
                unseated.setdefault(tn, []).append(station)
                continue
            parts = []
            for r in sorted(g, key=lambda r: -(r["hop_um"] or 0)):
                tail = f"{r['seated']}/{r['bits']} bits seated ({r['seat_how']})"
                if r["status"] == "FLAG":
                    parts.append(f"{r['src']} worst bit {_f(r['hop_um'])} um (mean {_f(r['mean_hop_um'])}) FLAG, {r['hop_um'] / reach:.1f}x reach, "
                                 f"+{r['stations']} station(s), ~{r['over_ps']} ps over; {tail}")
                elif r["status"] == "UNSEATED":
                    parts.append(f"{r['src']} {tail}: the other bits UNSEATED (UNKNOWN, not clean)")
                else:
                    parts.append(f"{r['src']} worst bit {_f(r['hop_um'])} um OK; {tail}")
            flags.append(f"{_pfx('FLAG')} {CHECK} {tn}: {conn} station {station.rsplit('_', 1)[-1]}"
                         + (f": plan hop from_um {_f(g[0]['plan_hop_um'])} um hides it" if g[0].get("plan_hop_um") is not None else "")
                         + "; per source: " + "; ".join(parts)
                         + f"; fix: every source bit <= {reach:g} um from its station site (re-seat the source, or a station / per-bit sites per source)")
        for r in rr:
            if r["kind"] == "LEG":
                flags.append(f"{_pfx('FLAG')} {CHECK} {r['type']}: {r['src']} {r['conn']} leg {_f(r['routed_um'])} um ({r['length_how']}) has "
                             f"{r['stations_have']} station(s), the hop law needs {r['need']} (wire_pipe.hop_need, reach {reach:g}); fix: +{r['stations']} station(s)")
        for tn, sts in sorted(unseated.items()):
            warns.append(f"WARN {CHECK} {tn}: UNSEATED source bits at {len(sts)} station(s) with no seat in relay_sites (and no measured seat): hop UNKNOWN, "
                         f"not clean: " + ", ".join(s[6:] for s in sts[:5]) + (f" ... +{len(sts) - 5}" if len(sts) > 5 else "")
                         + f"; seat the register or pass its measured seat ({SEATS_ENV})")
        for r in rr:
            if r["kind"] == "SEAT-DISAGREE":
                warns.append(f"WARN {CHECK} {r['type']}: SEAT-DISAGREE {r['src']}: measured seat {r['measured']} is {_f(r['hop_um'])} um from the plan seat "
                             f"{r['plan_seat']}; the PLAN seat is used")
            elif r["kind"] == "UNSTAGED-BITS":
                warns.append(f"WARN {CHECK} {r['type']}: UNKNOWN UNSTAGED-BITS {r['src']}: {r['bits']} of {r['width']} bits have no station row; its staged "
                             f"leg(s) {','.join(r['via'])} are routed {_f(r['routed_um'])} um > reach {reach:g}; resolve those bits' sources from the "
                             f"bound RTL (the routed length is the narrow piece's own, not a verdict on the other bits)")
        idx = [f"{fail} {CHECK} {r['type']}: UNKNOWN {r['conn']} station {r['src'].split(' <- ')[0]}: {r['why']}; index {r['index']}, width {r['width']}; "
               f"fix: name a source station / bit that the row's regs_um and bit_sites_um carry"
               for r in rr if r.get("gate_fail")]
        if not gate_on() and len(idx) > cap:                                   # advisory: capped like every WARN; under the gate a FAIL is never cut
            idx = idx[:cap] + [f"WARN {CHECK} ... +{len(idx) - cap} more SOURCE-BEYOND-BANKS row(s) (cap {cap}; the receipt / CLI list them all)"]
        unk = {}
        for r in rr:
            if r.get("gate_fail"):
                continue
            if r["kind"] in ("UNKNOWN-STATION", "UNKNOWN-ROW", "UNKNOWN-TYPE"):
                unk.setdefault((r["type"], r["kind"], r["why"]), []).append(r["src"])
        for (tn, kind, why), names in sorted(unk.items()):
            warns.append(f"WARN {CHECK} {tn}: UNKNOWN {len(names)} {kind.split('-', 1)[1].lower()}(s): {why}: "
                         + ", ".join(names[:4]) + (f" ... +{len(names) - 4}" if len(names) > 4 else ""))
        shown = flags if gate_on() else flags[:cap]
        warns = warns[:max(0, cap - len(shown))] if not gate_on() else warns[:cap]
        nflag = len(flags)
        nuns = sum(1 for r in rr if r["status"] == "UNSEATED")
        nunk = sum(1 for r in rr if r["status"] == "UNKNOWN")
        nok = sum(1 for r in rr if r["status"] == "OK")
        judged = len({(r["type"], r["conn"]) for r in rr if r["kind"] == "SRC-HOP"})
        summ = (f"WARN {CHECK} summary: {nflag} FLAG group(s), {nuns} UNSEATED, {nunk} UNKNOWN, {nok} OK source row(s); {st['stations']} station(s) judged "
                f"in {judged} plan row(s) of {st['plan_rows']} with stations; {st['bound']}/{st['types']} bound types (bind out {st['bind_out']}); "
                f"seats file {st['seats_file'] or 'none'}; {time.time() - t0:.1f} s"
                f"{' (first ' + str(cap) + ' listed)' if not gate_on() and len(flags) > cap else ''}; "
                f"{'GATE ON (' + GATE_ENV + '=1)' if gate_on() else 'advisory'}")
        return head + idx + shown + warns + [summ]
    except Exception as e:  # noqa: BLE001
        return [f"{fail} {CHECK} not checked: {type(e).__name__}: {str(e)[:200]}"]


def postbind_skip(strict, has_errors, scoped):
    """-> the reason bind.py does NOT make the post-bind call (it logs it), or None when the call is made"""
    if not strict:
        return "not a --strict bind"
    if has_errors:
        return "the bind already has errors (it fails on those)"
    if scoped:
        return "scoped bind (--types / OT_BIND_ONLY_TYPES): a probe out, never a die bind; its source-seat hops are NOT checked"
    return None


def _timeout_s():
    """-> (seconds, note): the cap from OT_ADV_STN_SRC_HOP_POSTBIND_TIMEOUT_S; a value that is not a finite number > 0 (0, -5, inf, nan, text) falls back
    to the default 120 s and the note names the env and the value (it is logged as a WARN line)"""
    raw = os.environ.get(POSTBIND_TIMEOUT_ENV, "")
    if not raw.strip():
        return POSTBIND_TIMEOUT_S, None
    try:
        v = float(raw)
        if math.isfinite(v) and v > 0:
            return v, None
    except ValueError:
        pass
    return POSTBIND_TIMEOUT_S, f"WARN {CHECK} {POSTBIND_TIMEOUT_ENV}={raw!r} is not a finite number > 0: using the default {POSTBIND_TIMEOUT_S:g} s"


def postbind(raw, plan_path, bind_out, bind_types=None):
    """POST-BIND call (bind.py, strict full bind with no errors, BEFORE the final bind_report.json is written): the check against the plan and the
    FRESH bind out (rtl/ is on disk; `bind_types` = the bind's own rep["types"], so no report file is read).  DEFAULT (env unset) and =warn: ADVISORY
    (findings logged and in the receipt, nothing refused; unset logs one line saying so, =warn logs the opt-out line).  =gate is the explicit opt-in;
    =off does not run (logged).  Any other value is treated as the default (advisory) with a logged WARN naming the env and the value.
    Gate ON (=gate only): every FAIL line (FLAG group, plan-only LEG flag, REACH-MISMATCH, a source beyond its banks, a failed / timed-out / raising run) is returned
    in `errors`, each starting `ADV_STN_SRC_HOP <type>:` where the line names a type, so bind attributes it to that type only.
    UNSEATED / UNKNOWN stay WARN.  The run is capped at OT_ADV_STN_SRC_HOP_POSTBIND_TIMEOUT_S (120 s, as the in-bind PRE): a timeout is a FAIL under
    the gate (an invalid cap value falls back to 120 s with a logged WARN naming the env and the value).  The gate is a contextvar of this run; the process env is not touched.  Receipt OUT/adv_stn_src_hop.json whatever the mode.
    CONSEQUENCE: the gate refuses the bind (exit 1, n_errors > 0) of every die, so a flow that needs exit 0 / errors == 0 (kit_wave.py's bind stage without
    bind_stream_launch; a die prep of `bind --strict && errors == 0`) fails for EVERY item until the plan is repaired or POSTBIND is not `gate` in that flow's environment (the default is advisory, so this only applies to an explicit =gate).
    -> dict(mode, gate, verdict PASS / FAIL / ADVISORY / OFF, n_fail, n_warn, lines, errors, receipt); never raises."""
    given = (os.environ.get(POSTBIND_ENV, "") or "").strip().lower()
    mode = given if given in ("gate", "warn", "off") else "warn"          # unset / unknown: advisory, nothing is refused
    gate = mode == "gate"
    info = dict(schema="opentallas.adv_stn_src_hop_postbind.v1", env=POSTBIND_ENV, mode=mode, gate=gate, bind_out=str(bind_out),
                verdict="OFF", n_fail=0, n_warn=0, lines=[], errors=[], receipt=None)
    fail = "FAIL" if gate else "WARN"
    if mode == "off":
        info["lines"] = [f"WARN {CHECK} post-bind check OFF ({POSTBIND_ENV}=off): the source-seat hops of this bind were not checked"]
    else:
        cap, tnote = _timeout_s()
        pre = [tnote] if tnote else []
        if given == "warn":
            pre.append(f"WARN {CHECK} post-bind gate OPT-OUT ({POSTBIND_ENV}=warn): findings are advisory and this bind is NOT refused for them")
        elif not given:
            pre.append(f"WARN {CHECK} post-bind check is ADVISORY by default: findings are logged and in the receipt, this bind is NOT refused for them ({POSTBIND_ENV}=gate refuses a bind on a FAIL finding)")
        elif given != "gate":
            pre.append(f"WARN {CHECK} {POSTBIND_ENV}={given!r} is not gate / warn / off: using the advisory default")
        res = []
        ctx = contextvars.copy_context()
        ctx.run(_GATE_CV.set, gate)

        def work():
            try:
                res.append(ctx.run(findings, raw, plan_path, None, str(bind_out), max_lines=100000, require_bind=True, bind_types=bind_types))
            except BaseException as e:  # noqa: BLE001
                res.append([f"{fail} {CHECK} not checked: {type(e).__name__}: {str(e)[:200]}"])
        try:
            th = threading.Thread(target=work, daemon=True, name="adv_stn_src_hop_postbind")
            th.start()
            th.join(cap)
            if th.is_alive() or not res:
                lines = [f"{fail} {CHECK} post-bind check TIMED OUT after {cap:g} s, not checked ({POSTBIND_TIMEOUT_ENV} raises the cap)"]
            else:
                lines = res[0]
        except BaseException as e:  # noqa: BLE001
            lines = [f"{fail} {CHECK} not checked: {type(e).__name__}: {str(e)[:200]}"]
        info["lines"] = pre + lines
        fails = [x for x in info["lines"] if x.startswith("FAIL ")]
        info["errors"] = [f"ADV_STN_SRC_HOP {x[len('FAIL ' + CHECK) + 1:]}" for x in fails]
        info["verdict"] = "FAIL" if fails else ("PASS" if gate else "ADVISORY")
    info["n_fail"] = len(info["errors"])
    info["n_warn"] = len(info["lines"]) - info["n_fail"]
    try:
        rp = os.path.join(str(bind_out), "adv_stn_src_hop.json")
        tmp = f"{rp}.{os.getpid()}.tmp"
        with open(tmp, "w") as f:
            json.dump({k: v for k, v in info.items() if k != "receipt"}, f, indent=1)
        os.replace(tmp, rp)
        info["receipt"] = rp
    except OSError as e:
        info["lines"] = info["lines"] + [f"{fail} {CHECK} receipt not written: {e}"]
        if gate:
            info["errors"].append(f"ADV_STN_SRC_HOP receipt not written: {e}")
            info["verdict"], info["n_fail"] = "FAIL", len(info["errors"])
    return info


def main(argv=None):
    """CLI: PLAN [--bind-out=DIR] [--tree=DIR]; exit 0 always (advisory); with the gate env: 1 on any FAIL line (every FLAG, a failed run, a missing bind out, a reach mismatch), never from a cut list"""
    args = argv if argv is not None else sys.argv[1:]
    a = [x for x in args if not x.startswith("--")]
    opts = dict(x[2:].split("=", 1) for x in args if x.startswith("--") and "=" in x)
    if not a:
        print("usage: adv_stn_src_hop.py PLAN [--tree=DIR] [--bind-out=DIR]", file=sys.stderr)
        return 2
    try:
        with open(a[0]) as f:
            raw = json.load(f)
    except (OSError, ValueError) as e:
        print(f"{'FAIL' if gate_on() else 'WARN'} {CHECK} not checked: cannot read {a[0]}: {e}")
        return 2 if gate_on() else 0
    lines = findings(raw, a[0], opts.get("tree"), opts.get("bind-out"), max_lines=100000, require_bind=True)
    for ln in lines:
        print(ln)
    return 1 if gate_on() and any(ln.startswith("FAIL ") for ln in lines) else 0


if __name__ == "__main__":
    sys.exit(main())
