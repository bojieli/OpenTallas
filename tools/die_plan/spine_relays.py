#!/usr/bin/env python3
"""spine_relays.py (KV-AREA-RST 2026-12-08): the tool side of plan reset.spine_relays (written by rows_kv_hostrst_stages.py).

reset.spine_relays = {signal: {source: {part, pin}, depth, flops: [[id, parent id | null, x, y]], leaves: {part: [pin, id]}}}
The registered die-top tree of a host-reset spine: flop i = ot_dp_rrelay_aa (async assert, one clock of release per stage; .d = its parent's q, or the source part's spine
net), the sink partition's ri_ pin is driven by its leaf flop.  The sinks keep their ot_dp_rsync landing (async assert from
the leaf flop, synchronous release).  So assertion is not delayed by the stages and no clock is needed to flush them.  Without the key nothing changes."""
import re

CELL = "ot_dp_rrelay_aa"
CELL_RTL = """// ot_dp_rrelay_aa (KV-AREA-RST 12-08): one stage of a staged reset leg.  ASSERT is asynchronous (d low clears q at once,
// no clock needed: power-up and fault assertion ripple down the chain), RELEASE is one clock per stage.
(* keep_hierarchy, keep *)
// REMOVAL: two delay buffers on d (OpenSTA stage model, 80 ps adverse neighbour skew: FF removal -25 ps without them).
module ot_dp_rrelay_aa (input wire clk, input wire d, output reg q);
    wire d_h;
`ifdef SYNTHESIS
    wire d_m;
    (* keep *) HB4xp67_ASAP7_75t_R u_hold0 (.A(d), .Y(d_m));
    (* keep *) HB4xp67_ASAP7_75t_R u_hold1 (.A(d_m), .Y(d_h));
`else
    assign d_h = d;
`endif
    /* verilator lint_off SYNCASYNCNET */
    always @(posedge clk or negedge d_h)
        if (!d_h) q <= 1'b0; else q <= 1'b1;
    /* verilator lint_on SYNCASYNCNET */
endmodule
"""


def uses(raw):
    return bool(decl(raw))


def release_extra(P_or_raw):
    """cycles the staged legs add to the latest reset release (longest signal); 0 without the key.  START-SETTLE adds
    it to the wavefront max release: an over-bound (the host resets are released by the host sequencer, not by POR), safe
    because START only waits longer."""
    return max((r["depth"] for r in decl(P_or_raw).values()), default=0)


def decl(P_or_raw):
    r = getattr(P_or_raw, "reset", None)
    if r is None:
        r = (P_or_raw or {}).get("reset")
    return (r or {}).get("spine_relays") or {}


def _tag(s):
    return re.sub(r"\W", "_", s)


def flop_net(sig, i):
    return f"hrstw_{_tag(sig)}_{i}"


def leaf_of(P_or_raw, part):
    """(signal, net) that drives the spine sink pin of `part`, or None"""
    for sig, d in decl(P_or_raw).items():
        if part in d["leaves"]:
            i = d["leaves"][part][1]
            return (sig, None if i is None else flop_net(sig, i))
    return None


def check(d, sinks_by_source):
    """sinks_by_source {source part: {sink parts of its spine links}}: every sink of a declared source has one leaf"""
    for sig, r in d.items():
        ids = [f[0] for f in r["flops"]]
        if ids != list(range(len(ids))) or any(f[1] is not None and not 0 <= f[1] < f[0] for f in r["flops"]):
            raise ValueError(f"reset.spine_relays {sig}: flop ids must be 0..n-1 with parent before child")
    have = {p for r in d.values() for p in r["leaves"]}
    for r in d.values():
        miss = sinks_by_source.get(r["source"]["part"], set()) - have
        if miss:
            raise ValueError(f"reset.spine_relays: stale declaration, spine sinks without a leaf: {sorted(miss)[:5]}")


def die_rtl(P_or_raw, source_net, clk, ind="    "):
    """source_net {signal: die net of the source spine pin} -> verilog lines (wires + flops)"""
    out = []
    for sig, d in sorted(decl(P_or_raw).items()):
        out += [f"{ind}wire {flop_net(sig, i)};" for i, *_ in d["flops"]]
        for i, par, x, y in d["flops"]:
            src = source_net[sig] if par is None else flop_net(sig, par)
            out.append(f"{ind}{CELL} u_{flop_net(sig, i)} (.clk({clk}), .d({src}), .q({flop_net(sig, i)}));  "
                       f"// host reset spine stage at {x} {y}")
    return out


def src_net(sig):
    return f"hrstw_{_tag(sig)}_src"


def parent_net(sig, par):
    return src_net(sig) if par is None else flop_net(sig, par)


def route_network(P):
    """(wires, {inst: {xy_um, bindings}}) of the route-only die relay anchors (reset_route.relay_lef) of every declared flop"""
    wires, relays = [], {}
    for sig, d in sorted(decl(P).items()):
        wires.append(src_net(sig))
        for i, par, x, y in d["flops"]:
            q = flop_net(sig, i)
            wires.append(q)
            relays["u_" + q] = dict(xy_um=[float(x), float(y)], bindings=dict(d=parent_net(sig, par), q=q))
    return wires, relays


def route_pins(P):
    """{(part, pin): die route net} of the spine pins the declaration takes over (source pin and every sink pin)"""
    out = {}
    for sig, d in decl(P).items():
        out[d["source"]["part"], d["source"]["pin"]] = src_net(sig)
        for part, (pin, i) in d["leaves"].items():
            out[part, pin] = parent_net(sig, i)
    return out


def top_nets(P_or_raw, links):
    """bound die top: links = [(src part, src port, dst part, wire)] of the reset-spine links.
    -> ({(dst part, wire): wire the sink port takes instead}, {signal: die net of the source port}).
    The source port keeps its own wire; a declared source whose sinks lack a leaf is an error."""
    d = decl(P_or_raw)
    if not d:
        return {}, {}
    sinks, source_net, take = {}, {}, {}
    by_pin = {(r["source"]["part"], r["source"]["pin"]): s for s, r in d.items()}
    for sp, sb, dp, w in links:
        sinks.setdefault(sp, set()).add(dp)
        if (sp, sb) in by_pin:
            source_net[by_pin[sp, sb]] = w
    check(d, sinks)
    miss = set(d) - set(source_net)
    if miss:
        raise ValueError(f"reset.spine_relays: source pin of {sorted(miss)} is not a spine link of the bound netlist")
    for sp, sb, dp, w in links:
        leaf = leaf_of(P_or_raw, dp)
        if leaf and d[leaf[0]]["source"]["part"] == sp:
            take[dp, w] = leaf[1] or source_net[leaf[0]]
    return take, source_net
