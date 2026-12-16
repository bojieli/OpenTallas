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
A type whose outline changed against the (frame-shifted) base is a reshape: the reshape tools (rigid_refloor / rows_kv_xgrow /
rows_kv_hgstrip tap_renames) rename the name-keyed records themselves, so its rebinds are WARN TAPREBIND-RESHAPED
($OT_PRE_TAPREBIND_RESHAPED_BLOCK=1: FAIL).  A type whose tap grid does not solve on either side is WARN TAPREBIND-UNCHECKED (the solve
failure is TAPOFF's finding).  Seconds per changed type."""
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
    bc = {h.get("inst"): h for h in (b.get("hard_cores") or []) if isinstance(h, dict)}
    out = []
    for h in t.get("hard_cores") or []:
        o = bc.get(h.get("inst")) if isinstance(h, dict) else None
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
                fx = v.get("from_um")
                fx = (float(fx[0]), float(fx[1])) if isinstance(fx, (list, tuple)) and len(fx) == 2 else None
                out.setdefault(tn, {})[old] = (v["to"], fx)
    return out


def _receipt_remaps(rc):
    """{type: {old: (new, from_xy or None)}} one receipt carries"""
    out = {}
    rep = rc.get("report") or {}
    tc = rep.get("tap_check") or {}
    if isinstance(tc.get("remap"), dict) and rep.get("type"):
        for old, new in tc["remap"].items():
            if isinstance(new, str):
                out.setdefault(rep["type"], {})[old] = (new, None)
    for tn, m in (rc.get("tap_remap") or {}).items():
        for old, v in (m or {}).items():
            if isinstance(v, str):
                out.setdefault(tn, {})[old] = (v, None)
            elif isinstance(v, dict) and isinstance(v.get("to"), str):
                fx = v.get("from_um")
                out.setdefault(tn, {})[old] = (v["to"], (float(fx[0]), float(fx[1])) if isinstance(fx, (list, tuple)) and len(fx) == 2 else None)
    return out


def receipt_chain(plan):
    """[(receipt path, receipt dict)] from PLAN back through every sha-verified override hop: PLAN.receipt.json whose out_sha256 is
    PLAN's sha256, then its plan_in (plan_in_sha256 must match the file) and that plan's receipt, ...  Newest first."""
    chain, p, seen = [], Path(plan), set()
    while len(chain) < MAX_CHAIN:
        rp = Path(str(p) + RECEIPT_SUFFIX)
        try:
            rc = json.loads(rp.read_text())
            if rc.get("out_sha256") != _sha(p) or str(p.resolve()) in seen:
                break
        except (OSError, ValueError, AttributeError):
            break
        seen.add(str(p.resolve()))
        chain.append((rp, rc))
        nxt = rc.get("plan_in")
        try:
            if not nxt or not Path(nxt).is_file() or rc.get("plan_in_sha256") != _sha(nxt):
                break
        except OSError:
            break
        p = Path(nxt)
    return chain


def chain_root(chain):
    """the plan the override chain was derived from (the oldest verified plan_in), else None"""
    return chain[-1][1].get("plan_in") if chain else None


def chain_remaps(chain):
    """the receipts' remaps composed oldest hop first: old -> new of hop 1, then new -> newer of hop 2, ..."""
    out = {}
    for _rp, rc in reversed(chain):
        hop = _receipt_remaps(rc)
        for tn in set(out) | set(hop):
            cur, h = out.get(tn, {}), hop.get(tn, {})
            comp = {k: ((h[v[0]][0] if v[0] in h else v[0]), v[1]) for k, v in cur.items()}
            for k, v in h.items():
                comp.setdefault(k, v)
            out[tn] = comp
    return out


# ------------------------------------------------------------------------------------------------------------- check
def judge(tn, before, after, moves, remap, tol=TOL_UM):
    """-> dict(rebound, vanished, rode, remapped, bad_remap) for one type; remap {old: (new, from_xy or None)}"""
    r = tap_rebinds(before, after, tol)
    res = dict(rebound=[], vanished=[], rode=[], remapped=[], bad_remap=[], added=r["added"])
    for n, o, w, d in r["rebound"]:
        if rides(o, w, moves, tol):
            res["rode"].append(n)
            continue
        res["rebound"].append((n, o, w, d))
    res["vanished"] = list(r["removed"])

    def covered(n):
        v = remap.get(n)
        if not v:
            return False
        new, fx = v
        if fx is not None and ((fx[0] - before[n][0]) ** 2 + (fx[1] - before[n][1]) ** 2) ** 0.5 > tol:
            return False                                 # a remap recorded for another base site: stale, does not cover
        if new not in after:
            res["bad_remap"].append((n, new))
            return True                                  # reported as its own finding
        res["remapped"].append((n, new))
        return True
    res["rebound"] = [x for x in res["rebound"] if not covered(x[0])]
    res["vanished"] = [n for n in res["vanished"] if not covered(n)]
    return res


def solve_sites(raw, plan_path, tns, mapper=None):
    """{type: (sites, core, why)} via tap_offset_cover.type_ports (the TAPOFF solver)"""
    import tap_reach as TR
    return TR.solve_tap_sites(raw, plan_path, tns, mapper=mapper)


def findings(plan, base, tol=TOL_UM, types=None, solve=None, max_list=6, receipt_remaps=None, env=None):
    """FAIL / WARN / LIST lines.  solve(raw, plan_path, tns) -> {type: (sites, core, why)} (injectable; default the TAPOFF solver).
    receipt_remaps: precomputed chain_remaps (default: read PLAN's receipt chain)."""
    env = os.environ if env is None else env
    raw = json.loads(Path(plan).read_text())
    braw0 = json.loads(Path(base).read_text())
    try:
        import frame_shift as FS
        braw = FS.shifted_base(braw0, raw, base)
    except Exception as e:  # noqa: BLE001 - an undefined second cut row: compare unshifted, say so
        braw = braw0
        shift_note = [f"WARN TAPREBIND frame_shift base not applied ({type(e).__name__}: {str(e)[:120]}); compared unshifted"]
    else:
        shift_note = []
    tns = [tn for tn in changed_types(raw, braw) if not types or (re.search(types, tn) if isinstance(types, str) else tn in types)]
    if not tns:
        return shift_note + [f"LIST TAPREBIND 0 changed type(s) vs base {base}"]
    solve = solve or solve_sites
    sides = {}
    for side, r_, p_ in (("plan", raw, plan), ("base", braw, base)):
        try:
            sides[side] = solve(r_, p_, tns)
        except Exception as e:  # noqa: BLE001 - a plan schema.Plan cannot load is SCHEMA's finding (as TAPOFF-UNCHECKED)
            return shift_note + [f"WARN TAPREBIND-UNCHECKED {side} {p_} not loadable ({type(e).__name__}: {str(e)[:160]}); "
                                 f"tap names not compared"]
    new_sites, old_sites = sides["plan"], sides["base"]
    remaps = plan_remaps(raw)
    for tn, m in (receipt_remaps if receipt_remaps is not None else chain_remaps(receipt_chain(plan))).items():
        for k, v in m.items():
            remaps.setdefault(tn, {}).setdefault(k, v)
    block_reshaped = env.get("OT_PRE_TAPREBIND_RESHAPED_BLOCK") == "1"
    out, warn = [], list(shift_note)
    n_rebound = n_vanished = n_rode = n_remapped = 0
    for tn in tns:
        ns, _nc, nwhy = new_sites.get(tn) or ({}, set(), "not solved")
        os_, _oc, owhy = old_sites.get(tn) or ({}, set(), "not solved")
        if nwhy or owhy:
            warn.append(f"WARN TAPREBIND-UNCHECKED {tn}: tap grid not solved ({'plan: ' + nwhy if nwhy else 'base: ' + owhy}); "
                        f"tap names not compared")
            continue
        pt, bt = raw["partition_types"][tn], braw["partition_types"][tn]
        res = judge(tn, os_, ns, core_moves(pt, bt), remaps.get(tn) or {}, tol)
        n_rode += len(res["rode"])
        n_remapped += len(res["remapped"])
        for n, new in res["bad_remap"]:
            out.append(f"FAIL TAPREBIND-REMAP {tn}: remap {n} -> {new} names no tap of the plan's {tn} tap grid")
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
        braw = FS.shifted_base(braw, raw, base_path)
    except Exception:  # noqa: BLE001 - compare unshifted
        pass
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
    for x in lines:
        print(x)
    return 1 if any(x.startswith("FAIL ") for x in lines) else 0


if __name__ == "__main__":
    sys.exit(main())
