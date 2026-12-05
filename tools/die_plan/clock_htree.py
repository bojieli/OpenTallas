"""clock_htree: plan side of the ONE reusable region clock tool (clock arm D, OWNER 2026-12-04 "yes, approve now").

Contract (plan clock.htree, opt-in, default OFF; only the listed `types` use it):
  one feed pin (feed_pin, default clkr) per region -> binary H-tree trunk of node buffers -> one tap driver per tap net -> pad
  chains equalising every tap to the SDC late offset of its port.  The trunk adds trunk_tt_ps (TT) / trunk_ff_ps (FF) of insertion,
  so the kit vclk is re-based: bound insertion = base insertion + trunk (insertion_binding), the tap trees keep the base target.
  FF trunk insertion is ASSUMED until measured (trunk_ff_basis).  The tool itself is clock_htree.tcl (kit POST_CTS hook); this
  module holds the validated config, the re-base arithmetic, and a Python reference of the tcl's pure procs
  (tree / pad update / SDC rewrite) that test_clock_htree.py cross-checks against tclsh.
"""
import re

DEFAULTS = dict(feed_pin="clkr", drv_cell="BUFx24_ASAP7_75t_R", pad_cell="BUFx4_ASAP7_75t_R", pad_step_ps=22.0, iters=4,
                tol_ps=25.0, layer="M9", trunk_ff_basis="assumed")
TAP_RE = r"^clk(_t[0-9]+|_c[0-9]+)?$"


def cfg(clock, tn):
    """validated htree config of type tn from the plan `clock` dict, or None (feature off: absent block / type not listed)."""
    h = (clock or {}).get("htree")
    if not h or tn not in (h.get("types") or []):
        return None
    out = dict(DEFAULTS)
    out.update({k: v for k, v in h.items() if k != "types"})
    for k in ("trunk_tt_ps", "trunk_ff_ps", "window_ps"):
        if k not in out or not float(out[k]) > 0:
            raise ValueError(f"clock.htree.{k} must be a positive number (the re-based vclk / tap-spread contract)")
    if float(out["trunk_ff_ps"]) > float(out["trunk_tt_ps"]):
        raise ValueError("clock.htree.trunk_ff_ps must not exceed trunk_tt_ps (FF is faster)")
    if not float(out["pad_step_ps"]) > 0:
        raise ValueError("clock.htree.pad_step_ps must be positive")
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", str(out["feed_pin"])):
        raise ValueError(f"clock.htree.feed_pin {out['feed_pin']!r} is not a port name")
    return out


def rebase(ib, h):
    """insertion_binding dict re-based by the trunk: tt/ff = base + trunk; tap_tt/tap_ff keep the tap-tree targets."""
    out = dict(ib)
    out.update(tap_tt=ib["tt"], tap_ff=ib["ff"], tt=round(ib["tt"] + float(h["trunk_tt_ps"]), 4),
               ff=round(ib["ff"] + float(h["trunk_ff_ps"]), 4))
    out["basis"] = dict(tt=f"{ib['basis']['tt']} + clock.htree trunk {float(h['trunk_tt_ps']):g} ps (arm D)",
                        ff=f"{ib['basis']['ff']} + clock.htree trunk {float(h['trunk_ff_ps']):g} ps ({h['trunk_ff_basis']})")
    return out


def env_lines(h, ib_reb, feed_um=None):
    """config.mk lines of the tool (the base tap target stays OT_TAP_TARGET_PS)."""
    out = ["export OT_HTREE = 1", f"export OT_HTREE_FEED = {h['feed_pin']}", f"export OT_HTREE_DRV_CELL = {h['drv_cell']}",
           f"export OT_HTREE_PAD_CELL = {h['pad_cell']}", f"export OT_HTREE_PAD_STEP_PS = {float(h['pad_step_ps']):g}",
           f"export OT_HTREE_ITERS = {int(h['iters'])}", f"export OT_HTREE_TOL_PS = {float(h['tol_ps']):g}",
           f"export OT_HTREE_LAYER = {h['layer']}", f"export OT_HTREE_TRUNK_PS = {float(h['trunk_tt_ps']):g}",
           "export OT_HTREE_REPORT = /work/htree_taps.tsv"]
    if feed_um:
        out.append(f"export OT_HTREE_FEED_UM = {feed_um[0]:g} {feed_um[1]:g}")
    return out


# ---- reference of the tcl pure procs --------------------------------------------------------------------------------------
def tree(pts, depth=0):
    """pts [(name, x, y)] (integer dbu) -> ('leaf', name) | ('node', cx, cy, left, right); mirrors ot_ht_tree."""
    if len(pts) == 1:
        return ("leaf", pts[0][0])
    axis = 2 if depth % 2 else 1
    s = sorted(pts, key=lambda p: p[axis])          # stable, like lsort -integer -index
    h = len(s) // 2
    xs = sorted(p[1] for p in pts)
    ys = sorted(p[2] for p in pts)
    cx, cy = (xs[0] + xs[-1]) // 2, (ys[0] + ys[-1]) // 2
    return ("node", cx, cy, tree(s[:h], depth + 1), tree(s[h:], depth + 1))


def flatten(t):
    """-> (nodes [(id, parent, cx, cy, depth)], leaves [(name, parent, depth)]), pre-order ids from 1; mirrors ot_ht_flatten."""
    nodes, leaves = [], []

    def rec(t, parent, depth):
        if t[0] == "leaf":
            leaves.append((t[1], parent, depth))
            return
        nid = len(nodes) + 1
        nodes.append((nid, parent, t[1], t[2], depth))
        rec(t[3], nid, depth + 1)
        rec(t[4], nid, depth + 1)
    rec(t, 0, 0)
    return nodes, leaves


def pad_update(cur, lp, k, step):
    """one pad-loop step (mirrors ot_ht_pad_update): -> (Tbase, new pads, max |resid|)."""
    tb = max(a - lp.get(n, 0.0) for n, a in cur.items())
    nk, mr = {}, 0.0
    for n, a in cur.items():
        d = tb + lp.get(n, 0.0) - a
        r = int(abs(d / step) + 0.5)                  # tcl round(): half away from zero
        dk = r if d >= 0 else -r
        nk[n] = max(0, k[n] + dk)
        mr = max(mr, abs(d))
    return tb, nk, mr


def sdc_rewrite(lines, feed, period, vclk_lat, tapre=TAP_RE):
    """mirrors ot_ht_sdc_rewrite: one clock `clk` on the feed pin, tap-port source latencies dropped, re-based vclk."""
    re_tap = re.compile(r"\[get_ports \{(" + tapre.lstrip("^").rstrip("$") + r")\}\]")
    out, i, n = [], 0, len(lines)
    while i < n:
        ln = lines[i]
        if ln.startswith("create_clock -name clk "):
            j = i
            while j < n - 1 and lines[j].rstrip().endswith("\\"):
                j += 1
            out.append(f"create_clock -name clk -period {period} [get_ports {{{feed}}}]")
            i = j + 1
            continue
        if ln.startswith("set_clock_latency") and re_tap.search(ln):
            i += 1
            continue
        if vclk_lat != "" and re.match(r"^set_clock_latency -source [-0-9.]+ \[get_clocks \{vclk\}\]", ln):
            out.append(f"set_clock_latency -source {vclk_lat} [get_clocks {{vclk}}]")
            i += 1
            continue
        out.append(ln)
        i += 1
    return out
