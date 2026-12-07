#!/usr/bin/env python3
"""stale_derived.py PLAN [--types REGEX] [--repo-root TREE] [--json OUT] [--max N]      (STRETCH 2026-12-06)

Offline pre-check of a plan after a geometry change (die_frame_stretch, channel_stretch, a spread / widen row): EVERY piece of
derived data the change left stale, in one pass, without solving a reset tree or running a bind (the row gate found these one
class at a time: normalize after 1-5 h, then G0 an hour later).  Classes:

  TAPNAME      grid+explicit added taps not named clk_t<n_grid + i> in order (taps.grid_explicit_sites refuses the type)
  TAPDUP       two rows of clock.taps / clock.added_taps with one name (G0 'duplicate clock tap')
  TAPREF       a clk_t<i> / rst_n_t<i> / rr_t<i> name or 'tap' index inside the type beyond its tap count
  TAPKEY       a die-level table keyed by the type (clock.tap_window / tap_offset per_port_ps.<type>, ...) with a tap key beyond the
               type's tap count
  TAPROW       a tap of the type without a row in a per_port_ps table that has rows for the type (PRE TAPOFF-MISSING)
  ANCHORREF    a landing reference rst_rl_<k> that clock.reset_tree_anchor does not record (normalize landremap 'not in the tree')
  ANCHORINPUT  clock.reset_tree_anchor.inputs differ from the type's present inputs (sink bins, ft_slots, tap rows): the anchor
               was recorded before the change, landremap will re-pick or refuse
  DIERELAY     reset.die_relays parent that is no partition, or a relay site outside the die
  OUTSIDE      a coordinate row of a type outside its outline (tap, hard core, relay site, ft slot register, bus window), a
               partition outside the die
  PORTGEOM     a port whose src / dst / declared die-frame geometry disagree (the 149 errors of the type-frame stretch)

rc 0 = nothing stale, 1 = findings (all printed, grouped by class; --json has every finding).  findings(raw, plan_path, ...) is the
library form (never raises: a check that cannot run is the class UNCHECKED)."""
import argparse, json, os, re, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

TAPREF = re.compile(r"\b(clk_t|rst_n_t|rr_t)(\d+)\b")
RELAY = re.compile(r"^rst_rl_\d+$")
EPS = 1e-3
TAP_TABLES = ("tap_window", "tap_offset")


def _tap_refs(o, path, out, skip=()):
    """(path, index) of every tap name / 'tap' index under o"""
    if isinstance(o, str):
        for m in TAPREF.finditer(o):
            out.append((path, int(m.group(2))))
    elif isinstance(o, list):
        for x in o:
            _tap_refs(x, path, out)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k in skip:
                continue
            if isinstance(k, str):
                for m in TAPREF.finditer(k):
                    out.append((path + "/" + k, int(m.group(2))))
            if k == "tap" and isinstance(v, int) and not isinstance(v, bool):
                out.append((path + "/tap", v))
            else:
                _tap_refs(v, path + "/" + (str(k) if not re.search(r"\d", str(k)) else "*"), out)


def _landing_refs(t):
    out = set()

    def walk(o):
        items = o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else ()
        for k, v in items:
            if k in ("collector_tree", "reset_tree_anchor"):
                continue
            if isinstance(v, str) and RELAY.match(v):
                out.add(v)
            else:
                walk(v)
    walk(t.get("clock") or {})
    return out


def _type_outside(t):
    """coordinate rows of one type outside its outline -> [text]"""
    w, h = t["outline_um"]
    out = []
    inside = lambda x, y: -EPS <= x <= w + EPS and -EPS <= y <= h + EPS
    for key in ("hard_cores", "contents"):
        for c in t.get(key) or []:
            o, s = c.get("origin_um"), c.get("outline_um")
            if isinstance(o, list) and isinstance(s, list) and len(o) == 2 and len(s) == 2:
                sw, sh = (s[1], s[0]) if c.get("orient") in ("R90", "R270", "MXR90", "MYR90") else (s[0], s[1])
                if not (inside(o[0], o[1]) and inside(o[0] + sw, o[1] + sh)):
                    out.append("%s %s at %s size %s" % (key, c.get("inst"), o, [sw, sh]))
    ck = t.get("clock") or {}
    for key in ("taps", "added_taps"):
        for e in ck.get(key) or []:
            xy = e.get("xy") if isinstance(e, dict) else None
            if isinstance(xy, list) and len(xy) >= 2 and not inside(xy[0], xy[1]):
                out.append("clock.%s %s at %s" % (key, e.get("name"), xy[:2]))
    rs = t.get("relay_sites")
    for k, v in (rs.items() if isinstance(rs, dict) else ()):
        if isinstance(v, list) and len(v) == 2 and all(isinstance(x, (int, float)) for x in v) and not inside(v[0], v[1]):
            out.append("relay_sites %s at %s" % (k, v))
    for s in t.get("ft_slots") or []:
        for q in (s.get("regs_um") or []) if isinstance(s, dict) else ():
            if isinstance(q, list) and len(q) >= 2 and all(isinstance(x, (int, float)) for x in q[:2]) and not inside(q[0], q[1]):
                out.append("ft_slot %s register at %s" % (s.get("name"), q[:2]))
    for b in t.get("buses") or []:
        win, f = b.get("window_um"), b.get("face")
        if isinstance(win, list) and len(win) == 2 and f in ("N", "S", "E", "W"):
            ext = h if f in "EW" else w
            if min(win) < -EPS or max(win) > ext + EPS:
                out.append("bus %s window %s beyond face %s (%g)" % (b.get("name"), win, f, ext))
    return out


def findings(raw, plan_path=None, types_re=None, root=None, grid_fn=None):
    """-> [{class, type, msg}].  grid_fn(tn) -> number of grid taps (tests); default schema._grid_taps on the plan."""
    out = []
    add = lambda c, tn, msg: out.append({"class": c, "type": tn, "msg": msg})
    rx = re.compile(types_re) if types_re else None
    types = raw.get("partition_types") or {}
    P = None
    if grid_fn is None:
        try:
            import schema as S
            P = S.Plan(raw, plan_path)
            grid_fn = lambda tn: len(S._grid_taps(P, tn))
        except Exception as e:                           # noqa: BLE001
            add("UNCHECKED", None, "tap classes: schema.Plan failed: %s: %s" % (type(e).__name__, str(e)[:200]))
    ck_die = raw.get("clock") or {}
    for tn, t in sorted(types.items()):
        if rx and not rx.search(tn):
            continue
        ck = t.get("clock") or {}
        n_taps = None
        for key in ("taps", "added_taps"):
            c = Counter(e.get("name") for e in ck.get(key) or [] if isinstance(e, dict))
            d = sorted(n for n, k in c.items() if k > 1 and n is not None)
            if d:
                add("TAPDUP", tn, "clock.%s: %d duplicate name(s): %s" % (key, len(d), d[:6]))
        if ck.get("tap_mode") == "grid+explicit" and grid_fn is not None:
            try:
                ng = grid_fn(tn)
                table = ck.get("added_taps") or []
                names = [e.get("name") for e in table]
                want = ["clk_t%d" % (ng + i) for i in range(len(table))]
                if names != want:
                    k = next(i for i, (a, b) in enumerate(zip(names, want)) if a != b) if len(names) == len(want) else 0
                    add("TAPNAME", tn, "added taps must be clk_t%d..clk_t%d (grid %d): row %d is %s" % (ng, ng + len(table) - 1, ng, k, names[k] if names else None))
                n_taps = ng + len(table)
            except Exception as e:                       # noqa: BLE001
                add("UNCHECKED", tn, "grid taps: %s: %s" % (type(e).__name__, str(e)[:160]))
        if n_taps is not None:
            refs = []
            _tap_refs({k: v for k, v in t.items()}, "", refs)
            bad = [(p, i) for p, i in refs if i >= n_taps]
            if bad:
                by = Counter(p for p, _ in bad)
                add("TAPREF", tn, "%d tap reference(s) beyond the %d taps of the type: %s" % (len(bad), n_taps, dict(by.most_common(4))))
            for tab in TAP_TABLES:
                rows = ((ck_die.get(tab) or {}).get("per_port_ps") or {}).get(tn)
                if isinstance(rows, dict) and rows:
                    idx = {int(m.group(2)) for k in rows for m in [TAPREF.fullmatch(k)] if m}
                    over = sorted(i for i in idx if i >= n_taps)
                    if over:
                        add("TAPKEY", tn, "clock.%s.per_port_ps: %d row(s) for taps beyond %d: clk_t%s.." % (tab, len(over), n_taps, over[0]))
                    if idx:
                        miss = [i for i in range(1, n_taps) if i not in idx]
                        if miss:
                            add("TAPROW", tn, "clock.%s.per_port_ps: %d of %d taps have no row (first clk_t%d)" % (tab, len(miss), n_taps, miss[0]))
        anc = ck.get("reset_tree_anchor")
        if isinstance(anc, dict):
            lost = sorted(_landing_refs(t) - set(anc.get("relays") or {}))
            if lost:
                add("ANCHORREF", tn, "%d landing reference(s) not in reset_tree_anchor: %s" % (len(lost), lost[:6]))
            if root:
                try:
                    import reset_anchor as RA
                    now, rec = RA.input_shas(t, root), anc.get("inputs") or {}
                    ch = sorted(k for k in now if rec.get(k) not in (now[k],) + ((RA.tap_rows_sha(t, legacy=True),) if k == "taps" else ()))
                    if ch:
                        add("ANCHORINPUT", tn, "reset_tree_anchor recorded before a change of %s" % ch)
                except Exception as e:                   # noqa: BLE001
                    add("UNCHECKED", tn, "anchor inputs: %s: %s" % (type(e).__name__, str(e)[:160]))
        try:
            for msg in _type_outside(t)[:50]:
                add("OUTSIDE", tn, msg)
        except Exception as e:                           # noqa: BLE001
            add("UNCHECKED", tn, "outline rows: %s: %s" % (type(e).__name__, str(e)[:160]))
    # die rows
    die = (raw.get("die") or {}).get("outline_um")
    parts = {p["name"]: p for p in raw.get("partitions") or []}
    if die:
        for n, p in parts.items():
            t = types.get(p.get("type"))
            if not t:
                continue
            x, y = p["origin_um"]
            w, h = t["outline_um"]
            if x < -EPS or y < -EPS or x + w > die[0] + EPS or y + h > die[1] + EPS:
                add("OUTSIDE", p["type"], "partition %s [%g, %g, %g, %g] outside the die %s" % (n, x, y, x + w, y + h, die))
        for k, r in ((raw.get("reset") or {}).get("die_relays") or {}).items():
            if not isinstance(r, dict):
                continue
            if r.get("parent") is not None and r["parent"] not in parts and r["parent"] not in (raw.get("reset") or {}).get("die_relays", {}):
                add("DIERELAY", None, "reset.die_relays.%s: parent %s is no partition" % (k, r["parent"]))
            bad = [q for q in r.get("sites_um") or [] if isinstance(q, list) and len(q) >= 2 and not (-EPS <= q[0] <= die[0] + EPS and -EPS <= q[1] <= die[1] + EPS)]
            if bad:
                add("DIERELAY", None, "reset.die_relays.%s: %d site(s) outside the die, first %s" % (k, len(bad), bad[0]))
    if P is not None and not rx:
        for pr in raw.get("ports") or []:
            try:
                g = [P.port_geom_from(pr, s) for s in ("src", "dst")]
                g = [(x[0], tuple(round(v, 3) for v in x[1])) for x in g if x]
                if pr.get("face") and pr.get("window_um"):
                    g.append((pr["face"], tuple(round(v, 3) for v in pr["window_um"])))
                if len(set(g)) > 1:
                    add("PORTGEOM", None, "port %s: sides disagree in the die frame: %s" % (pr.get("id"), g))
            except Exception as e:                       # noqa: BLE001
                add("UNCHECKED", None, "port %s geometry: %s: %s" % (pr.get("id"), type(e).__name__, str(e)[:120]))
    return out


def summary(fs):
    by = defaultdict(list)
    for f in fs:
        by[f["class"]].append(f)
    return {c: {"n": len(v), "types": len({f["type"] for f in v if f["type"]})} for c, v in sorted(by.items())}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--types")
    ap.add_argument("--repo-root")
    ap.add_argument("--json")
    ap.add_argument("--base", help="the plan before the change: only findings whose (class, type, message) the base does not have count")
    ap.add_argument("--max", type=int, default=6, help="lines printed per class")
    a = ap.parse_args(argv)
    raw = json.load(open(a.plan))
    import die_frame_stretch as DF
    root, how = DF.resolve_root(a.plan, a.repo_root)
    if root:
        os.environ["OT_REPO_ROOT"] = root
    fs = findings(raw, a.plan, a.types, root)
    if a.base:
        old = {(f["class"], f["type"], f["msg"]) for f in findings(json.load(open(a.base)), a.base, a.types, root)}
        n0 = len(fs)
        fs = [f for f in fs if (f["class"], f["type"], f["msg"]) not in old]
        print("STALE-DERIVED base: %d finding(s) inherited from %s, not listed" % (n0 - len(fs), a.base))
    if not root:
        fs.append({"class": "UNCHECKED", "type": None, "msg": "ANCHORINPUT: no plan tree (%s)" % how})
    sm = summary(fs)
    if a.json:
        json.dump({"plan": a.plan, "repo_root": root, "summary": sm, "findings": fs}, open(a.json, "w"), indent=1)
    by = defaultdict(list)
    for f in fs:
        by[f["class"]].append(f)
    for c in sorted(by):
        print("STALE %s: %d finding(s) on %d type(s)" % (c, sm[c]["n"], sm[c]["types"]))
        for f in by[c][:a.max]:
            print("  %s%s" % ((f["type"] + ": ") if f["type"] else "", f["msg"][:300]))
    print("STALE-DERIVED %s %s" % ("CLEAN" if not fs else "FOUND", json.dumps(sm)))
    return 1 if fs else 0


if __name__ == "__main__":
    sys.exit(main())
