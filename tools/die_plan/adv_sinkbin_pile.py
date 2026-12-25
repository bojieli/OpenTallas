"""adv_sinkbin_pile.py -- PRECHECK ADV-SINKBIN-PILE (C-STATION-BIN-PILE, TOOL-STAGEBAL 11-29; an estimator, report only).

The density taps are solved from clock.sink_bins_file, and the nearest-tap rule cannot split ONE bin: a 10.8 um bin that
holds more sinks than the type's tap cap (clock.tap_max_sinks, else 1500) leaves a tap over the cap whatever the tap sites
(S81 leaf t37 clk_t33: one composed bin 1,529 sinks, 2,768 over two bins; t15, kv_leaf t5 alike).  Per type with a bins
file, WARN when

  PILE      a bin holds more than PILE_FRAC (0.5) x the cap: the tap that takes it is (nearly) full from that bin alone;
  OVER      a bin holds more than the cap: no tap split can meet the cap (the hard form of PILE);
  (note)    the line says so when the bins are a composed doc whose base is a native-only placed dump AND it added core<->core station flops
            (sink_bins_compose before C-STATION-BIN-PILE): the u_cst_* registers of those rows are native-netlist flops, already
            in the dump, so they are counted twice and piled at the rows' regs_um (t37: 51,281 added vs 14,229 placed).

Fix: re-compose with the current sink_bins_compose.py (core<->core rows count only on a non-native base); for a real pile
spread the station rows of the hot lane (OT_IST_RANK_BAND / regs_um re-space).
findings(raw, plan_path, tree=None, **kw) -> WARN lines, never raises.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import adv_stale_bins as _SB  # noqa: E402

CHECK = "ADV-SINKBIN-PILE"
CAP_DEFAULT = 1500
PILE_FRAC = 0.5
MAX_LINES = 25


def _w(*p):
    return " ".join(["WARN", CHECK] + [str(x) for x in p])


def type_pile(t, doc):
    """-> (cap, max_bin, (x, y), n_over_cap, n_over_pile)"""
    ck = t.get("clock") or {}
    cap = int(ck.get("tap_max_sinks") or CAP_DEFAULT)
    best, at, over, pile = 0, None, 0, 0
    for r in doc.get("bins") or []:
        n = int(r[2]) if len(r) > 2 else 1
        if n > best:
            best, at = n, (r[0], r[1])
        over += n > cap
        pile += n > PILE_FRAC * cap
    return cap, best, at, over, pile


def findings(raw, plan_path, tree=None, max_lines=MAX_LINES, **_kw):
    try:
        return _findings(raw, plan_path, tree, max_lines)
    except Exception as e:  # noqa: BLE001 -- an estimator reports, never stops
        return [_w("not checked", f"{type(e).__name__}: {str(e)[:200]}")]


def _findings(raw, plan_path, tree, max_lines):
    types = raw.get("partition_types") or {}
    placed = {p.get("type") for p in raw.get("partitions") or [] if isinstance(p, dict)}
    hits, n_chk = [], 0
    for tn, t in sorted(types.items()):
        ck = t.get("clock") if isinstance(t, dict) else None
        if (placed and tn not in placed) or not isinstance(ck, dict) or not ck.get("sink_bins_file"):
            continue
        bp = _SB.bins_path(ck["sink_bins_file"], plan_path, tree)
        if bp is None:
            continue
        try:
            doc = json.loads(bp.read_text())
        except (OSError, ValueError):
            continue
        n_chk += 1
        cap, best, at, over, pile = type_pile(t, doc)
        # a composed doc from before C-STATION-BIN-PILE (no added_forms) that added stations: core<->core rows may be twice
        legacy = bool(doc.get("native_bins_file")) and "added_forms" not in doc and bool((doc.get("added") or {}).get("station"))
        if over or pile:
            hits.append((best, tn, cap, at, over, pile, legacy))
    out = []
    for best, tn, cap, at, over, pile, legacy in sorted(hits, key=lambda h: (-h[0], h[1]))[:max_lines]:
        kind = "OVER" if over else "PILE"
        out.append(_w(kind, tn, f"max bin {best} sinks at {at} (cap {cap}); bins over cap {over}, over {PILE_FRAC:g} x cap {pile}"
                      + ("; composed before C-STATION-BIN-PILE (core<->core rows may be counted twice): re-compose" if legacy else "")))
    out.append(_w("summary", f"{n_chk} types with bins, {len(hits)} flagged "
                  f"({sum(1 for h in hits if h[4])} OVER, {sum(1 for h in hits if not h[4] and h[5])} PILE)"))
    return out


if __name__ == "__main__":
    p = sys.argv[1]
    print("\n".join(findings(json.load(open(p)), p, sys.argv[2] if len(sys.argv) > 2 else None)))
