#!/usr/bin/env python3
"""Reattach landing collector sources after a reset-tree snapshot moved relays (DIE-QC-97 11-10, REMAP-REATTACH).

    python3 tools/die_plan/collector_reattach.py BASE_PLAN CAND_PLAN OUT_PLAN REPORT_JSON [--reach-um 405]
        [--sidecar SIDECAR_IN SIDECAR_OUT]

A plan writer that refreshes a type's published clock.landing_contract.collector_tree (a same-depth relay re-pick, a
new bins tree, a knee/station event) must move that type's collector_local_sources / collector_children with it: each
source names its reset node by tap index / relay name, and under the new tree the same name may sit somewhere else.
cand21b (sle_ctl__cl67434795 remap --snapshot, 62 relays re-picked) kept the old names and the strict bind failed with
`collector source cws1_i -> rst_n_t32: 1393.760um exceeds 405`.

For every type whose collector_tree differs between BASE and CAND this calls landing_collector.reattach_sources(old
tree -> new tree), which keeps each source's depth (no collector cycle change unless the tree depth changed, then
reported) and picks the nearest same-depth relay within reach.  Afterwards EVERY type's sources are reach-checked
against their own collector_tree (<= reach_um, the bind's landing_collector.build_local rule); any miss -> exit 1 and
no output.  BASE is a reference only (old tree + the node each source had on it): the tool writes nothing but the
node / tap of collector sources and children and collector_root_node; band rects, pin sites and every other field stay
as CAND has them, each source is reattached from CAND's own site, and the report lists every written field
(reattached[type].written).  A CAND source with no BASE counterpart (name / child index) -> exit 1.  Types whose collector_tree is unchanged are byte-identical; the output keeps CAND's JSON style.

--sidecar: the strict bind reads the collector SOURCES from the asbuilt clock_landing_table (sidecar
collector.types[tn].local_sources / children), not from the plan; only the tree comes from the plan
(landing_collector.effective_tree).  a10 (cand21b2, plan sources reattached) still failed `cws1_i -> rst_n_t32` on
the stale sidecar.  With --sidecar the node/tap of every reattached type's sources and children is copied into the
sidecar (sources matched by name, children by index; any count or name mismatch -> exit 1 and no output).  Other
types and keys stay byte-identical, and the output keeps the sidecar's JSON style.

Rerooted collectors (collector_root_node a local relay, the monitor up-link source): the root keeps its SITE.  The new
root is the nearest same-depth relay of the new tree to the old root's site within reach (shift reported).  The tree
root, up pins and parent seam must be unchanged, otherwise exit 1.  cand21c slw_fw_v3 (struct form: 117 -> 239
relays) moved rst_n_t8 from (17.76, 273.12) to (583.71, 64.80).

BASE = sidecar:SIDECAR (C-COLLSRC-INDEX-DRIFT, QC-R3-SCCLK 11-29): the type's tree was re-solved in CAND (more / renumbered
taps) but its sources still carry the indices of the tree the as-built sidecar holds (QC 77f2 slw_sc_v3: published tree on
116 taps, sources keyed on the sidecar's ~71-tap tree, 11 sources 409-1318 um; R6V4 slw_sc_v1 cl63e5a7a2 rst_n_t84 = added
clk_t84, 1474 um, TT setup -246 ps).  There is no older plan to diff, so the BASE tree of such a type is the sidecar's
collector.types[t].tree, and only for types that have a source / child over reach on their own CAND tree while every
one of them is in reach on the sidecar tree (the tree the names were keyed on); every other type is left as CAND has it
(byte-identical).  A type over reach on both trees, or with a moved tree root, is reported in sidecar_base.skipped and
fails the over-reach check as before.  The bind takes in-reach plan nodes over out-of-reach sidecar nodes
(landing_collector.plan_keyed_sources), so the plan row alone lands; --sidecar still syncs a sidecar copy.

Orthogonal to reset_anchor.py (RELAY-ANCHOR): that one re-picks the START / local-reset relay NAMES at bind time by
recorded site; this one moves the collector status sources in the plan when the tree snapshot itself is refreshed.
"""
import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import landing_collector as LCO  # noqa: E402


def _style(b, obj):
    for f in (lambda p: json.dumps(p, separators=(",", ":")) + "\n", lambda p: json.dumps(p) + "\n",
              lambda p: json.dumps(p, indent=1) + "\n", lambda p: json.dumps(p, indent=2) + "\n",
              lambda p: json.dumps(p, separators=(",", ":")), lambda p: json.dumps(p)):
        if f(obj).encode() == b:
            return f
    return lambda p: json.dumps(p, indent=1) + "\n"


def _lc(raw, tn):
    lc = (((raw.get("partition_types") or {}).get(tn) or {}).get("clock") or {}).get("landing_contract")
    return lc if isinstance(lc, dict) and isinstance(lc.get("collector_tree"), dict) else None


def source_hops(lc):
    """[(source name, node, hop_um or None when the node is absent)] for every collector source / child of lc"""
    t = lc["collector_tree"]
    xy = {**({"rst_root_n": t["root"]} if "root" in t else {}), **{r["q"]: r["xy"] for r in t.get("relays", [])}}
    out = []
    for grp in ("collector_local_sources", "collector_children"):
        for s in lc.get(grp) or []:
            n = s.get("node", f"rst_n_t{s.get('tap', 0)}")
            if n not in xy:
                out.append((s.get("name"), n, None))
                continue
            pts = s.get("status_pins_xy_um", [s.get("xy_um", xy[n])])
            out.append((s.get("name"), n, max(abs(p[0] - xy[n][0]) + abs(p[1] - xy[n][1]) for p in pts)))
    return out


def _reroot(blc, lc, reach_um):
    """A collector rooted at a local relay (collector_root_node != rst_root_n: the up-link source of a monitor edge)
    keeps its SITE, not its name: the new root is the nearest same-depth relay of the new tree to the old root's site,
    within reach_um.  The up pins and the parent seam stay where they are; the shift is reported (an up-edge hop grows
    by at most that much).  None when the collector is rooted at rst_root_n, or the old root keeps its name and site."""
    root = lc.get("collector_root_node", "rst_root_n")
    if root == "rst_root_n":
        return None
    if blc.get("collector_root_node", "rst_root_n") != root:
        raise ValueError(f"collector root changed name {blc.get('collector_root_node')} -> {root} between base and cand")
    ot, nt = blc["collector_tree"], lc["collector_tree"]
    if tuple(ot["root"]) != tuple(nt["root"]):
        raise ValueError("collector tree root moved; requires an explicit parent seam event")
    old = {r["q"]: r for r in ot["relays"]}
    if root not in old:
        raise ValueError(f"collector root {root} absent from the base tree")
    oxy, depth = old[root]["xy"], old[root]["depth"] + nt["depth"] - ot["depth"]
    new = {r["q"]: r for r in nt["relays"]}
    if root in new and new[root]["xy"] == oxy and new[root]["depth"] == depth:
        return None
    d = lambda r: abs(r["xy"][0] - oxy[0]) + abs(r["xy"][1] - oxy[1])
    best = sorted((d(r), q) for q, r in new.items() if r["depth"] == depth)
    if not best or best[0][0] > reach_um + 1e-6:
        raise ValueError(f"collector root {root}: no depth-{depth} relay within {reach_um}um of its site {oxy}")
    return dict(old_node=root, node=best[0][1], shift_um=round(best[0][0], 3), site_um=list(oxy), depth=depth)


OWNED = ("node", "tap")          # the only per-source fields this tool writes (plus collector_root_node)


def _rows(tn, blc, lc):
    """CAND's own collector sources / children (geometry, bands, pins: all as in CAND) carrying the reset node they
    had in BASE (the identity on the old tree): sources matched by name, children by index; mismatch fails closed."""
    by = {}
    for s in blc.get("collector_local_sources") or []:
        if s.get("name") in by:
            raise ValueError(f"{tn}: duplicate base collector source {s.get('name')}")
        by[s.get("name")] = s
    srcs, kids = lc.get("collector_local_sources") or [], lc.get("collector_children") or []
    bk = blc.get("collector_children") or []
    missing = [s.get("name") for s in srcs if s.get("name") not in by]
    if missing:
        raise ValueError(f"{tn}: collector source(s) {missing[:8]} absent from the base plan")
    if len(bk) != len(kids):
        raise ValueError(f"{tn}: {len(kids)} collector children, base {len(bk)}")
    out = []
    for grp, pairs in (("local_sources", [(s, by[s.get("name")]) for s in srcs]), ("children", list(zip(kids, bk)))):
        rows = []
        for s, b in pairs:
            c = copy.deepcopy(s)
            for k in OWNED:
                c.pop(k, None)
                if k in b:
                    c[k] = b[k]
            rows.append(c)
        out.append(rows)
    return out


def _write_owned(lc, grp, rows, written):
    """copy only OWNED fields of the reattached rows into CAND's rows; every write -> written [path, was, now]"""
    for i, (s, c) in enumerate(zip(lc.get(grp) or [], rows)):
        for k in OWNED:
            was, now = s.get(k), c.get(k)
            if k in c and (k not in s or was != now):
                s[k] = now
            elif k not in c and k in s:
                del s[k]
            else:
                continue
            written.append([f"{grp}[{i}].{k}", was, now])


def reattach_plan(base, cand, reach_um=405, types=None, only_changed=False, repick_over_reach=False):
    """in place on cand -> report {reattached: {type: ...}, over: {type: [(name, node, hop)]}}.  BASE supplies only
    the old tree and each source's old node; nothing else is copied from it (FABLE-FIX-KV-HG 11-19: the whole BASE
    source rows used to replace CAND's, which put the band rect of a moved hard core back at its old place).
    reattached[type].written lists every field written as [path under landing_contract, was, now].
    types (KV-TAPS 11-29): only these types are reattached AND reach-checked (others are left byte-identical, not judged);
    only_changed: every type is reattached as before but only a type whose collector_tree differs between BASE and CAND is
    reach-checked (a pre-existing over-reach of an unchanged type no longer blocks the changed ones).  Both off = unchanged.
    repick_over_reach (C-COLLECTOR-SRC-REACH 11-29): a type whose collector_tree is UNCHANGED but has a source / child over
    reach_um on its own tree (core8n kv3_pv_v2/v2n/v5ne/v6n/v7e: nodes keyed on an index that never matched the source
    site, 406-1217 um) is reattached from its own tree: each over-reach source takes the nearest SAME-DEPTH relay within
    reach (no collector cycle change); sources already in reach keep their node; types with no over-reach stay
    byte-identical.  BASE is then only read for the changed types."""
    rep = {"reattached": {}, "over": {}}
    for tn in sorted(cand.get("partition_types") or {}):
        if types is not None and tn not in types:
            continue
        lc = _lc(cand, tn)
        if lc is None:
            continue
        blc = _lc(base, tn)
        changed = blc is not None and blc["collector_tree"] != lc["collector_tree"]
        repick = (not changed and repick_over_reach
                  and any(h[2] is not None and h[2] > reach_um + 1e-6 for h in source_hops(lc)))
        if changed or repick:
            if repick:
                blc = lc            # own tree and own nodes: over-reach sources re-picked at the same depth
            reroot = _reroot(blc, lc, reach_um) if changed else None
            srcs, kids = _rows(tn, blc, lc)
            info = dict(tree=copy.deepcopy(blc["collector_tree"]), local_sources=srcs, children=kids,
                        # the root (rst_root_n or a local relay) is validated by _reroot above: kept at its name and
                        # site, or re-picked at the old site; the sources then follow the tree from the delivered root.
                        # QC-VIS-RESITE 11-12: an UNCHANGED local root used to fall through to reattach_sources' blanket
                        # "rerooted collector" refusal (slw_stm_v1__cle34a73c3, rst_n_t8) while a MOVED one passed.
                        collector_root_node="rst_root_n")
            r = LCO.reattach_sources(info, lc["collector_tree"], reach_um=reach_um)
            written = []
            _write_owned(lc, "collector_local_sources", info["local_sources"], written)
            _write_owned(lc, "collector_children", info["children"], written)
            if reroot:
                written.append(["collector_root_node", lc.get("collector_root_node"), reroot["node"]])
                lc["collector_root_node"] = reroot["node"]
            rep["reattached"][tn] = dict(added_collector_cycles=r["added_collector_cycles"], written=written,
                                         max_source_hop_um=r["max_source_hop_um"],
                                         moved=[x for x in r["sources"] if x["old_node"] != x["node"]],
                                         repicked_over_reach=bool(repick),
                                         **(dict(rerooted=reroot) if reroot else {}))
        bad = [h for h in source_hops(lc) if h[2] is None or h[2] > reach_um + 1e-6]
        if bad and only_changed and not changed:
            rep.setdefault("advisory_over", {})[tn] = bad       # pre-existing, unchanged type: reported, never hidden, not gating
        elif bad:
            rep["over"][tn] = bad
    return rep


def repick_type(raw, tn, reach_um=405):
    """C-COLLECTOR-SRC-REACH 11-29: writer-side guard.  A plan writer that has just (re)published type tn's collector_tree
    (retap.republish_tree, added_tap_recentre.republish, ...) calls this in place: every source / child over reach_um on the
    new tree takes the nearest same-depth in-reach relay (no cycle change); in-reach sources keep their node.  A tree without
    a root / relays, or a type that cannot be re-picked, is left untouched.
    -> (written [path, was, now], still_over [(name, node, hop)])"""
    lc = _lc(raw, tn)
    if lc is None or "root" not in lc["collector_tree"]:
        return [], []
    try:
        rep = reattach_plan(raw, raw, reach_um, {tn}, repick_over_reach=True)
    except ValueError:
        return [], [h for h in source_hops(lc) if h[2] is None or h[2] > reach_um + 1e-6]
    return (rep["reattached"].get(tn) or {}).get("written", []), (rep["over"].get(tn) or [])


def sync_sidecar(cand, side, types):
    """in place on side: node/tap of each reattached type's collector sources/children from cand -> {type: n changed}"""
    st = (side.get("collector") or {}).get("types") or {}
    out = {}
    for tn in types:
        if tn not in st:
            raise ValueError(f"sidecar collector has no type {tn}")
        lc, row, n = _lc(cand, tn), st[tn], 0
        srcs, kids = row.get("local_sources") or [], row.get("children") or []
        by_name = {s["name"]: s for s in lc.get("collector_local_sources") or []}
        if sorted(by_name) != sorted(s["name"] for s in srcs):
            raise ValueError(f"sidecar {tn}: sources {sorted(s['name'] for s in srcs)} != plan {sorted(by_name)}")
        pk = lc.get("collector_children") or []
        if len(pk) != len(kids):
            raise ValueError(f"sidecar {tn}: {len(kids)} children, plan {len(pk)}")
        for s, q in [(s, by_name[s["name"]]) for s in srcs] + list(zip(kids, pk)):
            for k in ("node", "tap"):
                if k in q and s.get(k) != q[k]:
                    s[k] = q[k]
                    n += 1
        root = lc.get("collector_root_node")
        if root and row.get("collector_root_node") not in (None, root):
            row["collector_root_node"] = root            # collector_root_xy (the up-link site) stays
            n += 1
        out[tn] = n
    return out


def sidecar_base(cand, side, reach_um=405):
    """BASE plan for BASE = sidecar:SIDECAR -> (base, report {used: [types], skipped: {type: why}}).  base shares CAND's
    type dicts except the selected types, whose landing_contract is a copy with collector_tree := the sidecar tree."""
    st = (side.get("collector") or {}).get("types") or {}
    base = dict(cand, partition_types=dict(cand.get("partition_types") or {}))
    rep = {"used": [], "skipped": {}}
    lim = reach_um + 1e-6
    for tn in sorted(base["partition_types"]):
        lc = _lc(cand, tn)
        if lc is None:
            continue
        bad = [h for h in source_hops(lc) if h[2] is None or h[2] > lim]
        if not bad:
            continue
        row = st.get(tn)
        tree = row.get("tree") if isinstance(row, dict) else None
        if not isinstance(tree, dict) or not tree.get("relays") or tree.get("hard"):
            rep["skipped"][tn] = "no soft sidecar collector tree"
            continue
        if list(tree.get("root") or []) != list(lc["collector_tree"].get("root") or []):
            rep["skipped"][tn] = f"tree root {tree.get('root')} != plan {lc['collector_tree'].get('root')}"
            continue
        side_lc = dict(lc, collector_tree=tree)
        still = [h for h in source_hops(side_lc) if h[2] is None or h[2] > lim]
        if still:
            rep["skipped"][tn] = f"{len(still)} source(s) over reach on the sidecar tree too: {still[:4]}"
            continue
        t = base["partition_types"][tn]
        base["partition_types"][tn] = dict(t, clock=dict(t["clock"], landing_contract=side_lc))
        rep["used"].append(tn)
    return base, rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("base"); ap.add_argument("cand"); ap.add_argument("out"); ap.add_argument("report")
    ap.add_argument("--reach-um", type=float, default=405.0)
    ap.add_argument("--types", help="comma list: reattach and reach-check only these types (others untouched, not judged)")
    ap.add_argument("--only-changed", action="store_true",
                    help="reach-check only the types whose collector_tree differs between BASE and CAND (default: every type)")
    ap.add_argument("--repick-over-reach", action="store_true",
                    help="also re-pick, at the same depth, the over-reach sources of types whose tree is unchanged "
                         "(BASE may be the CAND plan itself)")
    ap.add_argument("--allow-unchanged", action="store_true",
                    help="with --types: do not fail (rc 3) when a named type is unchanged / not in the plan")
    ap.add_argument("--sidecar", nargs=2, metavar=("SIDECAR_IN", "SIDECAR_OUT"))
    a = ap.parse_args(argv)
    rb = Path(a.cand).read_bytes()
    cand = json.loads(rb)
    dump = _style(rb, cand)                     # detected before the edit: keep CAND's serialisation
    sbase = None
    if a.base.startswith("sidecar:"):
        base, sbase = sidecar_base(cand, json.loads(Path(a.base[len("sidecar:"):]).read_text()), a.reach_um)
    else:
        base = json.loads(Path(a.base).read_text())
    try:
        rep = reattach_plan(base, cand, a.reach_um, set(a.types.split(",")) if a.types else None, a.only_changed,
                            a.repick_over_reach)
        if sbase is not None:
            rep["sidecar_base"] = sbase
    except ValueError as e:
        print(f"COLLECTOR_REATTACH FAIL {e}")
        return 1
    # R48-F032 (STACK-TOOLS 12-12): a named type that was not changed (tree equal to BASE, nothing over reach to re-pick, or not in
    # the plan at all) must not read as PASS: rc 3 "no change", nothing written but the report (DIE-S81-KV t40: PASS with
    # reattached {} and sidecar_changed {} changed nothing).
    if a.types and not a.allow_unchanged:
        named = {t for t in a.types.split(",") if t}
        unchanged = sorted(named - set(rep["reattached"]))
        if unchanged:
            notin = sorted(t for t in unchanged if t not in (cand.get("partition_types") or {}))
            Path(a.report).write_text(json.dumps(dict(rep, verdict="NO-CHANGE", unchanged=unchanged, not_in_plan=notin), indent=1) + "\n")
            print(f"COLLECTOR_REATTACH NO-CHANGE named type(s) not changed: {unchanged}" + (f" (not in the plan: {notin})" if notin else "")
                  + "; nothing written (use --allow-unchanged to accept)")
            return 3
    if rep["over"]:
        Path(a.report).write_text(json.dumps(dict(rep, verdict="FAIL"), indent=1) + "\n")
        print(f"COLLECTOR_REATTACH FAIL sources over {a.reach_um:g} um: {rep['over']}")
        return 1
    side_out = None
    if a.sidecar:
        sb = Path(a.sidecar[0]).read_bytes()
        side = json.loads(sb)
        sdump = _style(sb, side)
        try:
            rep["sidecar_changed"] = sync_sidecar(cand, side, sorted(rep["reattached"]))
        except ValueError as e:
            print(f"COLLECTOR_REATTACH FAIL {e}")
            return 1
        side_out = sdump(side)
    Path(a.out).write_text(dump(cand))
    if side_out is not None:
        Path(a.sidecar[1]).write_text(side_out)
        rep["sidecar_sha256"] = hashlib.sha256(Path(a.sidecar[1]).read_bytes()).hexdigest()
    rep["sha256"] = hashlib.sha256(Path(a.out).read_bytes()).hexdigest()
    Path(a.report).write_text(json.dumps(dict(rep, verdict="PASS"), indent=1) + "\n")
    for t, hops in (rep.get("advisory_over") or {}).items():
        print(f"COLLECTOR_REATTACH ADVISORY (unchanged type, not gating) {t}: " + ", ".join(f"{n}->{nd} {h:.1f}um" if h is not None else f"{n}->{nd} absent" for n, nd, h in hops))
    for t, v in rep["reattached"].items():
        for path, was, now in v["written"]:
            print(f"  wrote {t}: {path} {was} -> {now}")
    print("COLLECTOR_REATTACH PASS " + " ".join(f"{t}:moved{len(v['moved'])}/+{v['added_collector_cycles']}cyc/"
                                                f"max{v['max_source_hop_um']:.1f}um" for t, v in rep["reattached"].items())
          + f" sha {rep['sha256'][:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
