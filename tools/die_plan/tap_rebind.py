#!/usr/bin/env python3
"""tap_rebind.py: TAPREBIND (KV-PV-REBUILD 12-15, COORD): a tap NAME that now names another physical site.

    tap_rebind.py check PLAN --base BASE [--tol-um 0.1] [--types REGEX]     rc 0 = no unremapped rebind / vanished tap

Why: density-mode clock taps (and grid taps) are derived from free area and NAMED BY ENUMERATION.  A plan edit that moves hard cores
creates or frees tap sites and renumbers the rest: on kv3_pv_v4ne the vports moved 97.2 um south and clk_t112..clk_t121 rebound to other
sites up to 1847 um away.  Every name-keyed record (clock.tap_offset / tap_window per_port_ps rows, forwarded-clock export sources, die
clock-tree landings) then silently points at a different tap.  The pre-bind gate passed that plan with findings=0; it only saw one missing
tap_offset row, which tap_offset_cover fill then "fixed" by adding a row for the new name.

Rule: schema.tap_grid of every type whose record differs from the BASE plan (all clocked types when budgets differ) is solved on both
plans (the base seen in the candidate's declared frame, frame_shift.shifted_base).  A tap name present in both whose site moved more than
--tol-um is REBOUND; a base tap name absent from the candidate is VANISHED.  Either is a finding unless:
  * RIDE: the tap sat on or within RIDE_HALO_UM of a hard core of the type that moved (same inst, same outline / orient) and moved by
    exactly that core's offset (the same physical tap riding its core, macro_ride semantics); or
  * REMAP: an explicit remap names it, either in the plan:
        "tap_remap": {TYPE: {OLD: {"to": NEW, "from_um": [x, y]}}}
    (covers OLD only while the base still has OLD at from_um, so a remap left in a plan never covers a later, different rebind), or
    in the override receipt PLAN + ".receipt.json" whose out_sha256 is this plan's sha256 (apply_hard_core_move_override.py form:
    report.type + report.tap_check.remap {OLD: NEW}; or a top-level "tap_remap" in either form).  Receipts chain through their
    plan_in (sha-verified), so every override hop contributes its remap, composed in order.  A remap target that is no tap of the
    candidate type is itself a finding.  Applying the remap to the name-keyed records is the caller's job (fwdclk_repoint, retap.py
    apply_rename, tap_offset_cover rekey/fill).
  * SITE MOVE (KV-PV2NE 12-16, apply_hard_core_move_override.py --stable-tap-names): a tap NAME kept on purpose while its site
    moved, recorded in an override receipt of PLAN's chain as report.tap_freeze.site_moves [{name, from, to}] with report.type.
    A multi-type row receipt (rows_kv_hubrepack.py --stable-tap-names) carries a top-level "tap_freeze": {TYPE: {site_moves}}.
    It covers that name only when the base site is `from` and the candidate site is `to` (both within --tol-um); it is listed
    (LIST TAPREBIND-SITEMOVE: the die clock tree must land on the new site), never silently passed.
A type whose outline changed against the (frame-shifted) base is a reshape: the reshape tools (rigid_refloor / rows_kv_xgrow /
rows_kv_hgstrip tap_renames) rename the name-keyed records themselves, so its rebinds are WARN TAPREBIND-RESHAPED
($OT_PRE_TAPREBIND_RESHAPED_BLOCK=1: FAIL).  A plan or base that cannot be loaded (or whose tap solver
cannot even import) is FAIL TAPREBIND-UNCHECKED naming the missing module ($OT_PRE_TAPREBIND_UNCHECKED=warn or --skip TAPREBIND to
proceed); a BASE that schema.Plan refuses or whose plan-folder inputs are unreadable is WARN (the candidate cannot fix its base); any
other exception while solving is a checker crash, FAIL that no env demotes (load_level has the table); a type whose tap grid solve
refuses is WARN TAPREBIND-UNCHECKED (the solve failure is TAPOFF's finding).  Seconds per changed type."""
import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.append(str(HERE))

TOL_UM = 0.1
RIDE_HALO_UM = 0.5
RECEIPT_SUFFIX = ".receipt.json"
MAX_CHAIN = 16
ROT = ("R90", "R270", "MXR90", "MYR90")


def _sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def tap_rebinds(before, after, tol=TOL_UM):
    """before / after {tap name: (x, y)} -> dict(rebound=[(name, old_xy, new_xy, dist)], added=[names], removed=[names]);
    a name rebinds when it is on both sides and moved more than tol um (Euclidean)"""
    rebound = []
    for n in sorted(set(before) & set(after)):
        (x0, y0), (x1, y1) = before[n], after[n]
        d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        if d > tol:
            rebound.append((n, (x0, y0), (x1, y1), round(d, 3)))
    return dict(rebound=rebound, added=sorted(set(after) - set(before)), removed=sorted(set(before) - set(after)))


def _rect(h):
    try:
        x, y = (float(v) for v in h["origin_um"])
        w, ht = (float(v) for v in h["outline_um"])
    except (KeyError, TypeError, ValueError):
        return None
    if h.get("orient", "R0") in ROT:
        w, ht = ht, w
    return (x, y, x + w, y + ht)


def core_moves(t, b):
    """[(old rect, (dx, dy))] of the hard cores of type t that moved against base type b (same inst, same outline and orient)"""
    bc = {h["inst"]: h for h in (b.get("hard_cores") or []) if isinstance(h, dict) and h.get("inst")}
    out = []
    for h in t.get("hard_cores") or []:
        o = bc.get(h.get("inst")) if isinstance(h, dict) and h.get("inst") else None
        if not o or o.get("outline_um") != h.get("outline_um") or o.get("orient", "R0") != h.get("orient", "R0"):
            continue
        ro, rn = _rect(o), _rect(h)
        if ro and rn and (abs(rn[0] - ro[0]) > 1e-6 or abs(rn[1] - ro[1]) > 1e-6):
            out.append((ro, (rn[0] - ro[0], rn[1] - ro[1])))
    return out


def rides(old, new, moves, tol=TOL_UM, halo=RIDE_HALO_UM):
    """True when the tap at old sat on / beside a moved core and new == old + that core's offset"""
    for r, (dx, dy) in moves:
        if r[0] - halo <= old[0] <= r[2] + halo and r[1] - halo <= old[1] <= r[3] + halo:
            if ((old[0] + dx - new[0]) ** 2 + (old[1] + dy - new[1]) ** 2) ** 0.5 <= tol:
                return True
    return False


def changed_types(raw, braw):
    """types in both plans whose record differs (all common types when budgets differ: tap pitch / density inputs)"""
    pt, bt = raw.get("partition_types") or {}, braw.get("partition_types") or {}
    allt = json.dumps(raw.get("budgets"), sort_keys=True) != json.dumps(braw.get("budgets"), sort_keys=True)
    return sorted(tn for tn, t in pt.items() if isinstance(t, dict) and isinstance(bt.get(tn), dict)
                  and (allt or json.dumps(t, sort_keys=True) != json.dumps(bt[tn], sort_keys=True)))


# ------------------------------------------------------------------------------------------------------------- remaps
def plan_remaps(raw):
    """{type: {old: (new, from_xy or None)}} from the plan's top-level tap_remap"""
    out = {}
    for tn, m in (raw.get("tap_remap") or {}).items():
        if not isinstance(m, dict):
            continue
        for old, v in m.items():
            if isinstance(v, dict) and isinstance(v.get("to"), str):
                out.setdefault(tn, {})[old] = (v["to"], _xy(v.get("from_um")))
    return out


def _xy(fx):
    try:
        return (float(fx[0]), float(fx[1])) if isinstance(fx, (list, tuple)) and len(fx) == 2 else None
    except (TypeError, ValueError):
        return None


def _receipt_remaps(rc):
    """{type: {old: (new, from_xy or None)}} one receipt carries; malformed parts are ignored (they cover nothing)"""
    out = {}
    rep = rc.get("report") if isinstance(rc.get("report"), dict) else {}
    tc = rep.get("tap_check") if isinstance(rep.get("tap_check"), dict) else {}
    if isinstance(tc.get("remap"), dict) and isinstance(rep.get("type"), str):
        for old, new in tc["remap"].items():
            if isinstance(new, str):
                out.setdefault(rep["type"], {})[old] = (new, None)
    trm = rc.get("tap_remap") if isinstance(rc.get("tap_remap"), dict) else {}
    for tn, m in trm.items():
        if not isinstance(m, dict):
            continue
        for old, v in m.items():
            if isinstance(v, str):
                out.setdefault(tn, {})[old] = (v, None)
            elif isinstance(v, dict) and isinstance(v.get("to"), str):
                out.setdefault(tn, {})[old] = (v["to"], _xy(v.get("from_um")))
    return out


def chain_site_moves(chain):
    """{type: {name: (from_xy, to_xy)}} of every receipt's site moves in PLAN's chain, composed OLDEST hop first (as chain_remaps):
    a later hop that moves the tap on from where an earlier hop left it extends that move (root `from`, newest `to`); a later hop that
    does not start there replaces it (its `from` is then not the root site, so the judge does not let it cover a base rebind)"""
    out = {}
    for _rp, rc in reversed(chain):
        rep = rc.get("report") if isinstance(rc.get("report"), dict) else {}
        blocks = []
        tf = rep.get("tap_freeze") if isinstance(rep.get("tap_freeze"), dict) else {}
        if isinstance(rep.get("type"), str):
            blocks.append((rep["type"], tf))                     # apply_hard_core_move_override.py: one type per receipt
        top = rc.get("tap_freeze") if isinstance(rc.get("tap_freeze"), dict) else {}
        blocks += [(tn, b) for tn, b in top.items() if isinstance(b, dict)]   # rows_kv_hubrepack.py: {type: {site_moves}}
        for tn, b in blocks:
            for m in b.get("site_moves") or []:
                if not isinstance(m, dict) or not isinstance(m.get("name"), str):
                    continue
                fx, tx = _xy(m.get("from")), _xy(m.get("to"))
                if not (fx and tx):
                    continue
                cur = out.setdefault(tn, {}).get(m["name"])
                if cur and _d(cur[1], fx) <= TOL_UM:
                    out[tn][m["name"]] = (cur[0], tx)          # chained: root from, newest to
                else:
                    out[tn][m["name"]] = (fx, tx)
    return out


def receipt_chain(plan):
    """[(receipt path, receipt dict)] from PLAN back through every sha-verified override hop: PLAN.receipt.json whose out_sha256 is
    PLAN's sha256, then its plan_in (plan_in_sha256 must match the file) and that plan's receipt, ...  Newest first."""
    chain, p, seen = [], Path(plan), set()
    while len(chain) < MAX_CHAIN:
        rp = Path(str(p) + RECEIPT_SUFFIX)
        try:
            rc = json.loads(rp.read_text())
            if not isinstance(rc, dict) or rc.get("out_sha256") != _sha(p) or str(p.resolve()) in seen:
                break
        except (OSError, ValueError, AttributeError):
            break
        seen.add(str(p.resolve()))
        chain.append((rp, rc))
        nxt = rc.get("plan_in")
        if not isinstance(nxt, str):
            break
        try:
            if not nxt or not Path(nxt).is_file() or rc.get("plan_in_sha256") != _sha(nxt):
                break
        except OSError:
            break
        p = Path(nxt)
    return chain


def receipt_mismatch(plan):
    """a FAIL line when PLAN has its own receipt (PLAN.receipt.json) that does not bind PLAN's bytes (out_sha256 != file sha256):
    the plan was rewritten after the receipt (a caller edit after the tool), so the receipt's remaps / site moves certify another
    file.  None when there is no receipt or it binds.  (The receipt chain itself still stops there: nothing it says is used.)"""
    rp = Path(str(plan) + RECEIPT_SUFFIX)
    if not rp.is_file():
        return None
    try:
        rc = json.loads(rp.read_text())
    except (OSError, ValueError) as e:
        return f"FAIL TAPREBIND-RECEIPT {rp}: unreadable ({e}); its tap remaps / site moves cover nothing"
    got = _sha(plan)
    if not isinstance(rc, dict) or rc.get("out_sha256") != got:
        return (f"FAIL TAPREBIND-RECEIPT {rp}: out_sha256 {str((rc or {}).get('out_sha256'))[:12]} does not bind {plan} "
                f"(sha256 {got[:12]}): the plan was edited after its receipt was written; re-run the tool's finalize step as the "
                f"last write (rows_kv_hubrepack.py finalize / the override tool), its remaps and site moves cover nothing until then")
    return None


def chain_root(chain):
    """the plan the override chain was derived from (the oldest verified plan_in), else None"""
    return chain[-1][1].get("plan_in") if chain else None


def chain_remaps(chain):
    """the receipts' remaps composed oldest hop first, keyed by ROOT (chain base) names: old -> new of hop 1, then new -> newer of
    hop 2, ...  A later hop's key that an earlier hop created (a remap target) names an intermediate tap, not the root tap of that
    name, so it only composes and never covers the root name; a root name an earlier hop left alone is covered by a later hop's key."""
    out = {}
    for _rp, rc in reversed(chain):
        hop = _receipt_remaps(rc)
        for tn in set(out) | set(hop):
            cur, h = out.get(tn, {}), hop.get(tn, {})
            created = {v[0] for v in cur.values()}
            comp = {k: ((h[v[0]][0] if v[0] in h else v[0]), v[1]) for k, v in cur.items()}
            for k, v in h.items():
                if k not in created:
                    comp.setdefault(k, v)
            out[tn] = comp
    return out


# ------------------------------------------------------------------------------------------------------------- check
def _d(a, b):
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5


def nearest_tap(xy, sites):
    """the tap retap.tap_map picks for an old site: nearest by Manhattan distance, ties by name"""
    return min(sites.items(), key=lambda kv: (abs(kv[1][0] - xy[0]) + abs(kv[1][1] - xy[1]), kv[0]))[0]


def judge(tn, before, after, moves, remap, tol=TOL_UM, frame_dx=0.0, site_moves=None):
    """-> dict(rebound, vanished, rode, remapped, bad_remap) for one type; remap {old: (new, from_xy or None)}.
    from_xy is the OLD site in the base plan's own frame or in the candidate's declared frame (frame_dx = the frame_shift dx between
    them).  A remap target must be the candidate tap nearest OLD's base site (retap.tap_map: Manhattan, ties by name; or
    Euclidean within tol) or OLD's site
    ridden with a moved core: a remap onto any other tap is FAIL TAPREBIND-REMAP."""
    r = tap_rebinds(before, after, tol)
    res = dict(rebound=[], vanished=[], rode=[], remapped=[], bad_remap=[], added=r["added"], site_moved=[])
    for n, o, w, d in r["rebound"]:
        if rides(o, w, moves, tol):
            res["rode"].append(n)
            continue
        sm = (site_moves or {}).get(n)
        if sm and _d(sm[0], o) <= tol and _d(sm[1], w) <= tol:
            res["site_moved"].append((n, o, w, d))
            continue
        res["rebound"].append((n, o, w, d))
    res["vanished"] = list(r["removed"])

    def covered(n):
        v = remap.get(n)
        if not v:
            return False
        new, fx = v
        o = before[n]
        if fx is not None and _d(fx, o) > tol and _d((fx[0] + frame_dx, fx[1]), o) > tol:
            return False                                 # a remap recorded for another base site: stale, does not cover
        if new not in after:
            res["bad_remap"].append((n, new, "names no tap of the plan's tap grid"))
            return True                                  # reported as its own finding
        near = min(_d(o, xy) for xy in after.values())
        # retap.tap_map's own rule (Manhattan, ties by name), from OLD's site in the candidate's frame and in the base plan's frame
        tmap = {nearest_tap(site, after) for site in (o, (o[0] - frame_dx, o[1]))}
        if (new not in tmap and _d(o, after[new]) > near + tol and not rides(o, after[new], moves, tol)):
            res["bad_remap"].append((n, new, f"lands {_d(o, after[new]):.3f} um from the old site ({o[0]:g},{o[1]:g}); the "
                                             f"nearest plan tap is {near:.3f} um away"))
            return True
        res["remapped"].append((n, new))
        return True
    res["rebound"] = [x for x in res["rebound"] if not covered(x[0])]
    res["vanished"] = [n for n in res["vanished"] if not covered(n)]
    return res


def _shift_declared(raw, braw):
    """types whose frame_shift_um declaration differs between raw and braw (the ones shifted_base would move)"""
    a, b = raw.get("frame_shift_um") or {}, braw.get("frame_shift_um") or {}
    return {tn for tn in set(a) | set(b) if a.get(tn) != b.get(tn)}


def _frame_dx(raw, braw, tn):
    """uniform frame_shift dx of tn declared by raw against braw (0 for none / CUTS form)"""
    try:
        a = ((raw.get("frame_shift_um") or {}).get(tn) or [0.0])[0]
        b = ((braw.get("frame_shift_um") or {}).get(tn) or [0.0])[0]
        return float(a) - float(b)
    except (TypeError, ValueError, IndexError):
        return 0.0


UNCHECKED_ENV = "OT_PRE_TAPREBIND_UNCHECKED"


def unchecked_level(env=None):
    """TAPREBIND-UNLOADABLE-1216 (KV-PV-REBUILD: tools mis-staged, ModuleNotFoundError goal_table, PRE printed WARN ... not loadable
    and exited 0): a plan / base the check cannot load or solve is FAIL TAPREBIND-UNCHECKED (non-zero); $OT_PRE_TAPREBIND_UNCHECKED=warn
    demotes it to WARN (or --skip TAPREBIND)."""
    env = os.environ if env is None else env
    return "WARN" if str(env.get(UNCHECKED_ENV, "")).lower() == "warn" else "FAIL"


def describe_error(e):
    """'ModuleNotFoundError: missing module goal_table (No module named ...)' for import failures, else 'Type: message'"""
    if isinstance(e, ModuleNotFoundError) and getattr(e, "name", None):
        return (f"{type(e).__name__}: missing module {e.name!r} ({str(e)[:120]}); the tools this check runs from are mis-staged "
                f"(run PRE from a tree whose tools carry it)")
    if isinstance(e, ImportError):
        return (f"{type(e).__name__}: {str(e)[:160]}; a staged module lacks a name another imports (tool version skew: stage one "
                f"consistent tools tree)")
    return f"{type(e).__name__}: {str(e)[:160]}"


CRASH = "CRASH"


def load_level(e, side, env=None):
    """level of a solve failure on one side:
         SchemaLoadError (schema.Plan refused the plan)   base: WARN (an older plan of record; the candidate cannot fix it)
                                                          plan: unchecked_level
         OSError (a plan-folder input not readable)       base: WARN (same reason)       plan: unchecked_level
         ImportError (mis-staged tools)                   unchecked_level on either side
         anything else                                    CRASH: a checker bug, FAIL that no env demotes
    unchecked_level = FAIL, or WARN with $OT_PRE_TAPREBIND_UNCHECKED=warn."""
    if isinstance(e, ImportError):
        return unchecked_level(env)
    if isinstance(e, (SchemaLoadError, OSError)):
        return "WARN" if side == "base" else unchecked_level(env)
    return CRASH


def _import_why(why):
    """a type_ports why string that is an import failure (the solver could not even run)"""
    return isinstance(why, str) and why.startswith(("ModuleNotFoundError", "ImportError"))


class SchemaLoadError(ValueError):
    """schema.Plan refused to build the plan (an older / malformed plan: it reads required keys directly, so the refusal arrives as
    KeyError / TypeError / IndexError / ValueError).  Raised only around the Plan construction, so a bug in the solve after it stays a
    checker crash."""


def solve_sites(raw, plan_path, tns, mapper=None):
    """{type: (sites, core, why)} via tap_offset_cover.type_ports (the TAPOFF solver, as tap_reach.solve_tap_sites).  A refusal of
    schema.Plan is raised as SchemaLoadError; import / read errors pass through unchanged."""
    import tap_offset_cover as TC
    try:
        P = TC.S.Plan(raw, Path(plan_path))
    except (ImportError, OSError):
        raise
    except (KeyError, TypeError, IndexError, ValueError, AttributeError) as e:
        raise SchemaLoadError(f"schema.Plan refused {plan_path}: {type(e).__name__}: {str(e)[:160]}") from e
    names = sorted(tns)
    fn = lambda tn: TC.type_ports(P, raw, tn)  # noqa: E731
    return mapper(fn, names) if mapper else {tn: fn(tn) for tn in names}


def findings(plan, base, tol=TOL_UM, types=None, solve=None, max_list=6, receipt_remaps=None, env=None):
    """FAIL / WARN / LIST lines.  solve(raw, plan_path, tns) -> {type: (sites, core, why)} (injectable; default the TAPOFF solver).
    receipt_remaps: precomputed chain_remaps (default: read PLAN's receipt chain)."""
    env = os.environ if env is None else env
    loaded = {}
    for side, p_ in (("plan", plan), ("base", base)):
        try:
            loaded[side] = json.loads(Path(p_).read_text())
        except (OSError, ValueError) as e:
            return [f"{unchecked_level(env)} TAPREBIND-UNCHECKED {side} {p_} not readable ({describe_error(e)}); tap names not "
                    f"compared ({UNCHECKED_ENV}=warn or --skip TAPREBIND to proceed)"]
    raw, braw0 = loaded["plan"], loaded["base"]
    try:
        import frame_shift as FS
        braw = FS.shifted_base(braw0, raw, base)
    except Exception as e:  # noqa: BLE001 - an undefined second cut row: the frame-shifted types cannot be compared, say so
        braw = braw0
        noshift = _shift_declared(raw, braw0)
        lvl = unchecked_level(env) if isinstance(e, ImportError) else "WARN"
        shift_note = [f"{lvl} TAPREBIND-UNCHECKED frame_shift base not applied ({describe_error(e)}); frame-shifted "
                      f"types not compared: {', '.join(sorted(noshift)[:6])}"] if noshift else []
    else:
        shift_note, noshift = [], set()
    tns = [tn for tn in changed_types(raw, braw) if tn not in noshift
           and (not types or (re.search(types, tn) if isinstance(types, str) else tn in types))]
    if not tns:
        return shift_note + [f"LIST TAPREBIND 0 changed type(s) vs base {base}"]
    solve = solve or solve_sites
    sides = {}
    for side, r_, p_ in (("plan", raw, plan), ("base", braw, base)):
        try:
            sides[side] = solve(r_, p_, tns)
        except Exception as e:  # noqa: BLE001 - not loadable: FAIL (never a silent pass), $OT_PRE_TAPREBIND_UNCHECKED=warn demotes
            lvl = load_level(e, side, env)
            if lvl == CRASH:
                return shift_note + [f"FAIL TAPREBIND-UNCHECKED {side} {p_}: checker crash while solving its taps "
                                     f"({describe_error(e)}); tap names not compared (--skip TAPREBIND to proceed)"]
            return shift_note + [f"{lvl} TAPREBIND-UNCHECKED {side} {p_} not loadable ({describe_error(e)}); "
                                 f"tap names not compared ({UNCHECKED_ENV}=warn or --skip TAPREBIND to proceed)"]
    new_sites, old_sites = sides["plan"], sides["base"]
    remaps = plan_remaps(raw)
    chain = receipt_chain(plan)
    site_moves = chain_site_moves(chain)
    for tn, m in (receipt_remaps if receipt_remaps is not None else chain_remaps(chain)).items():
        for k, v in m.items():
            remaps.setdefault(tn, {}).setdefault(k, v)
    block_reshaped = env.get("OT_PRE_TAPREBIND_RESHAPED_BLOCK") == "1"
    out, warn = [], list(shift_note)
    n_rebound = n_vanished = n_rode = n_remapped = 0
    for tn in tns:
        ns, _nc, nwhy = new_sites.get(tn) or ({}, set(), "not solved")
        os_, _oc, owhy = old_sites.get(tn) or ({}, set(), "not solved")
        if nwhy or owhy:
            why = ('plan: ' + nwhy if (nwhy and (_import_why(nwhy) or not _import_why(owhy))) else 'base: ' + owhy)
            if _import_why(nwhy) or _import_why(owhy):   # the solver could not run at all: as not loadable
                (out if unchecked_level(env) == "FAIL" else warn).append(
                    f"{unchecked_level(env)} TAPREBIND-UNCHECKED {tn}: tap grid not solved ({why}); tools mis-staged? tap names not "
                    f"compared ({UNCHECKED_ENV}=warn or --skip TAPREBIND to proceed)")
            else:                                        # a solver refusal of this type: the bind / TAPOFF report it themselves
                warn.append(f"WARN TAPREBIND-UNCHECKED {tn}: tap grid not solved ({why}); tap names not compared")
            continue
        pt, bt = raw["partition_types"][tn], braw["partition_types"][tn]
        res = judge(tn, os_, ns, core_moves(pt, bt), remaps.get(tn) or {}, tol, frame_dx=_frame_dx(raw, braw0, tn),
                    site_moves=site_moves.get(tn))
        for n, o, w, d in res["site_moved"]:
            warn.append(f"LIST TAPREBIND-SITEMOVE {tn}: {n} ({o[0]:g},{o[1]:g})->({w[0]:g},{w[1]:g}) {d:g} um, name kept by a "
                        f"receipted --stable-tap-names freeze; die clock landings must follow the new site")
        n_rode += len(res["rode"])
        n_remapped += len(res["remapped"])
        for n, new, why in res["bad_remap"]:
            out.append(f"FAIL TAPREBIND-REMAP {tn}: remap {n} -> {new} {why}")
        if not res["rebound"] and not res["vanished"]:
            continue
        n_rebound += len(res["rebound"])
        n_vanished += len(res["vanished"])
        reshaped = pt.get("outline_um") != bt.get("outline_um")
        lvl = "FAIL" if (not reshaped or block_reshaped) else "WARN"
        cls = "TAPREBIND" if not reshaped else "TAPREBIND-RESHAPED"
        worst = sorted(res["rebound"], key=lambda x: -x[3])
        body = []
        if worst:
            body.append(f"{len(worst)} tap name(s) now name another site (> {tol:g} um): "
                        + "; ".join(f"{n} ({o[0]:g},{o[1]:g})->({w[0]:g},{w[1]:g}) {d:g} um" for n, o, w, d in worst[:max_list])
                        + (" ..." if len(worst) > max_list else ""))
        if res["vanished"]:
            body.append(f"{len(res['vanished'])} base tap name(s) vanished: {', '.join(res['vanished'][:max_list])}"
                        + (" ..." if len(res["vanished"]) > max_list else ""))
        if res["added"]:
            body.append(f"added {', '.join(res['added'][:max_list])}")
        out_ = out if lvl == "FAIL" else warn
        out_.append(f"{lvl} {cls} {tn}: " + "; ".join(body) + " -- name-keyed records (clock.tap_offset / tap_window per_port_ps rows, "
                    "forwarded-clock export sources, die clock landings) would point at other taps; record the remap "
                    f"(plan tap_remap.{tn}.OLD = {{to: NEW, from_um: [x, y]}}, or the override receipt) and re-key those records, "
                    "or keep the tap sites")
    out.append(f"LIST TAPREBIND types {len(tns)} vs base {base}: rebound {n_rebound} vanished {n_vanished} rode-with-core {n_rode} "
               f"remapped {n_remapped}")
    return out + warn


def base_sites(raw, braw, base_path, tns, solve=None):
    """{type: {name: (x, y)}} of the BASE's taps for tns, the base seen in raw's declared frame (frame_shift.shifted_base); types
    whose base tap grid does not solve are left out.  tap_offset_cover fill reads it (WARN TAPOFF-REBIND)."""
    try:
        import frame_shift as FS
        braw2 = FS.shifted_base(braw, raw, base_path)
    except Exception as e:  # noqa: BLE001 - the frame-shifted types cannot be compared: leave them out, say so
        skip = _shift_declared(raw, braw)
        if skip & set(tns):
            print(f"WARN TAPOFF-REBIND frame_shift base not applied ({type(e).__name__}: {str(e)[:120]}); frame-shifted types "
                  f"not compared: {', '.join(sorted(skip & set(tns))[:6])}")
        tns = [tn for tn in tns if tn not in skip]
    else:
        braw = braw2
    tns = [tn for tn in tns if tn in (braw.get("partition_types") or {})]
    got = (solve or solve_sites)(braw, base_path, tns)
    return {tn: v[0] for tn, v in got.items() if v and not v[2]}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("plan")
    c.add_argument("--base", help="base plan (default: the root of PLAN's sha-verified override receipt chain)")
    c.add_argument("--tol-um", type=float, default=TOL_UM)
    c.add_argument("--types")
    a = ap.parse_args(argv)
    base = a.base or chain_root(receipt_chain(a.plan))
    if not base:
        print("TAPREBIND no base: pass --base", file=sys.stderr)
        return 2
    lines = findings(a.plan, base, a.tol_um, a.types)
    stale = receipt_mismatch(a.plan)
    if stale:
        lines = [stale] + lines
    for x in lines:
        print(x)
    return 1 if any(x.startswith("FAIL ") for x in lines) else 0


if __name__ == "__main__":
    sys.exit(main())
