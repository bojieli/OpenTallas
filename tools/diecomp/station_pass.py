"""Station insertion as a compile pass, driven by die_lock.json entries "<type>|ft:<slot>" (default off).

    station_pass.py run  --plan PLAN --lock die_lock.json --out DIR [--sidecar SC] [--tools DIR] [--plan-root PLAN]
    station_pass.py list --plan PLAN [--tools DIR]          every ft slot: expressible, or the named refusal reason

No lock / no "ft:" entry with min_stages > 0: PLAN (and SC) are copied byte for byte and nothing else is written.
With entries (all-or-nothing; any refusal writes only station_report.json and exits 1):
  seated slot (bit_sites_um)  one ft_add_station.py run per added stage (legal sites; its hop limit is the generator's)
  siteless slot               stations += n (the kit places them; the hop is checked on the plan route)
  both                        the type's reset rows are re-derived on the re-solved tree (landing START branches and local
                              resets: same physical relay if it exists, else the nearest relay of the same role and release
                              offset by REACH to the row; export rows by tools/s81_head/head_reset_exports.py), lane table
                              by gen.latency_table, credit-loop budget by head_loops.py.
Refusals (named, per slot): NO-SLOT NO-LANE SHARED-SLOT HAS-REGS-UM EXPLICIT-STAGE0 BITSITE-FORM NO-SEAT HOP-OVER-LIMIT
RESET-DEPTH RESET-REACH RESET-UNKNOWN-NET RESET-UNHANDLED-REF EXPORT-ROWS OTHER-TYPE-CHANGED CREDIT-BUDGET CREDIT-UNKNOWN.
Writes plan.json, sidecar.json (unchanged bytes), station_report.json, EQUIVALENCE_PENDING.json (INPUT-SCHEMA v1.7).
It edits the PLAN only: no view, record or kit.  Every changed type needs a re-harden and re-sign; the report names them.
"""
import argparse
import contextlib
import copy
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = Path(os.environ.get("DIECOMP_DIE_PLAN_TOOLS") or HERE.parent / "die_plan")
SCOPE = re.compile(r"^ft:([A-Za-z_]\w*)$")
ROW_KEYS = ("landing_reader_start", "landing_writer_start", "landing_local_resets", "landing_raw_branches")
RESET_NET = re.compile(r"^(rst_rl_\d+|rr_t\d+)$")
MAN = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])   # noqa: E731


class Refuse(ValueError):
    def __init__(self, code, where, why):
        super().__init__(f"{code} {where}: {why}")
        self.code, self.where, self.why = code, where, why


def modules(tools=None):
    t = Path(tools or TOOLS)
    for p in (str(t.parent), str(t), str(HERE)):
        if p not in sys.path:
            sys.path.insert(0, p)
    import schema
    return schema


def sha(data):
    return hashlib.sha256(data if isinstance(data, bytes) else Path(data).read_bytes()).hexdigest()


def requests(lock):
    """lock -> [(type, slot, n, key)] of the station entries; other entries are not this pass's"""
    out = []
    for key, e in sorted(((lock or {}).get("entries") or {}).items()):
        tn, _, scope = key.partition("|")
        m = SCOPE.match(scope)
        if m and int(e.get("min_stages", 0)) > 0:
            out.append((tn, m[1], int(e["min_stages"]), key))
    return out


# ---------------------------------------------------------------------------------------------- what a plan can express
def crossings(P):
    """(type, slot) -> sorted [(lane, partition)]"""
    x = {}
    for lid in P.lanes:
        for part, slot, _, _ in P.lane_crossings(lid):
            if slot:
                x.setdefault((P.parts[part]["type"], slot), []).append((lid, part))
    return {k: sorted(v) for k, v in x.items()}


def slot_reason(slot, users):
    """-> None (expressible) or (code, why)"""
    if "regs_um" in slot:
        return "HAS-REGS-UM", "the slot carries station waypoints (regs_um); no pass chooses a new waypoint"
    if slot.get("explicit_stage0"):
        return "EXPLICIT-STAGE0", "explicit_stage0 slot (stage 0 is a placed site)"
    lanes = sorted({l for l, _ in users})
    if not users:
        return "NO-LANE", "no plan lane crosses the slot"
    if len(users) > 1:
        return "SHARED-SLOT", f"{len(users)} crossings (lanes {', '.join(lanes[:6])}{' ...' if len(lanes) > 6 else ''}) share it"
    sites = slot.get("bit_sites_um")
    if sites is not None and len(sites) != int(slot.get("stations", 1)) - 1:
        return "BITSITE-FORM", f"{len(sites)} site stages for {slot.get('stations', 1)} stations"
    if sites == []:
        return "BITSITE-FORM", "empty bit_sites_um: nothing to seat from"
    return None


def expressibility(raw, P):
    x = crossings(P)
    rows = []
    for tn, t in sorted(raw["partition_types"].items()):
        for s in t.get("ft_slots", []):
            users = x.get((tn, s["name"]), [])
            why = slot_reason(s, users)
            rows.append(dict(type=tn, slot=s["name"], stations=int(s.get("stations", 1)),
                             form="seated" if s.get("bit_sites_um") else "siteless", lanes=sorted({l for l, _ in users}),
                             expressible=why is None, reason=None if why is None else why[0],
                             detail=None if why is None else why[1]))
    return rows


# ---------------------------------------------------------------------------------------------- reset rows
def type_rows(clock):
    """every name-keyed reset reference of a type's landing rows: (container dict, key, name, xy, label, local?)"""
    out = []
    for key in ("landing_reader_start", "landing_writer_start"):
        for bus, b in sorted(((clock.get(key) or {}).get("branches") or {}).items()):
            for i, st in enumerate(b.get("stages") or []):
                if "raw_reset" in st:
                    out.append((st, "raw_reset", st["raw_reset"], st.get("xy_um"), f"{key}.{bus}[{i}]", False))
    for r in clock.get("landing_local_resets") or []:
        out.append((r, "raw", r.get("raw"), r.get("xy_um"), f"landing_local_resets.{r.get('name')}", True))
    return out


def unhandled_refs(clock, rows):
    """reset-net strings in the type's clock block that type_rows does not own"""
    owned = {(id(c), k) for c, k, *_ in rows}
    bad = []

    def walk(o, path):
        if isinstance(o, dict):
            for k, v in o.items():
                if isinstance(v, str) and RESET_NET.match(v) and (id(o), k) not in owned:
                    bad.append(f"{path}.{k}={v}")
                walk(v, f"{path}.{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o):
                if isinstance(v, str) and RESET_NET.match(v):
                    bad.append(f"{path}[{i}]={v}")
                walk(v, f"{path}[{i}]")
    for key in ROW_KEYS:
        if key in clock:
            walk(clock[key], key)
    return bad


def relay_info(relays, name):
    """the relay a row names.  rr_t<i> = raw copy of tap i: emitted only when a row asks, so a row's tap may show only
    as its gated relay rst_n_t<i> (same site, same depth)."""
    by = {r["q"]: r for r in relays}
    if name in by:
        return by[name]
    m = re.match(r"^rr_t(\d+)$", name)
    return by.get(f"rst_n_t{m[1]}") if m else None


def choose_relay(name, xy, old, old_depth, new_relays, new_depth, limit, avoid=()):
    """-> (new name, reach um, how).  Same physical relay (role, release offset, site) if the new tree has it and it is
    within `limit` of the row; else the nearest relay of the same role and release offset to the row.  Never beyond limit.
    Both relay numbers (rst_rl_N) and tap numbers (rr_t<i>) are indices of the SOLVED tree: neither survives a re-solve."""
    o = relay_info(old, name)
    if o is None:
        raise LookupError("UNKNOWN")
    off = old_depth - o["depth"]
    if name.startswith("rr_t"):                   # candidates = every tap of the new tree (by its gated relay)
        cand = [("rr_t" + r["q"][len("rst_n_t"):], r) for r in new_relays if re.match(r"^rst_n_t\d+$", r["q"])]
    else:
        cand = [(r["q"], r) for r in new_relays if r.get("role") == o.get("role")]
    cand = [(q, r) for q, r in cand if new_depth - r["depth"] == off and q not in avoid]
    same = sorted(q for q, r in cand if MAN(r["xy"], o["xy"]) < 1e-3)
    if same and MAN(o["xy"], xy) <= limit:
        return (name if name in same else same[0]), MAN(o["xy"], xy), "same site"
    if not cand:
        raise OverflowError(float("inf"))
    q, best = min(cand, key=lambda c: (MAN(c[1]["xy"], xy), c[0]))
    d = MAN(best["xy"], xy)
    if d > limit:
        raise OverflowError(d)
    return q, d, "nearest by reach"


def verify_rows(raw_new, tn, rows_before, new_tree, relays_of, limit):
    """re-solved tree of the REWRITTEN plan: every row names a relay at its release offset within reach"""
    rel = relays_of(new_tree)
    clock = raw_new["partition_types"][tn].get("clock", {})
    for (c, k, name, xy, label, _), want in zip(type_rows(clock), rows_before):
        r = relay_info(rel, name)
        if r is None or new_tree["depth"] - r["depth"] != want:
            raise Refuse("RESET-UNVERIFIED", f"{tn}.{label}", f"{name} does not resolve at release offset {want} on the "
                         "tree of the rewritten plan")
        if MAN(r["xy"], xy) > limit:
            raise Refuse("RESET-REACH", f"{tn}.{label}", f"{name} is {MAN(r['xy'], xy):.1f} um > {limit:g} um on the "
                         "tree of the rewritten plan")


def rederive_rows(raw_new, tn, old_tree, new_tree, relays_of, ported, limit):
    """rewrite the type's landing rows in raw_new; -> report rows.  Raises Refuse."""
    if old_tree["depth"] != new_tree["depth"]:
        raise Refuse("RESET-DEPTH", tn, f"the reset tree depth moves {old_tree['depth']} -> {new_tree['depth']}: "
                     "the type's release edge would move")
    clock = raw_new["partition_types"][tn].get("clock", {})
    rows = type_rows(clock)
    loose = unhandled_refs(clock, rows)
    if loose:
        raise Refuse("RESET-UNHANDLED-REF", tn, "reset-net references the pass does not re-derive: " + ", ".join(loose[:4]))
    old, new = relays_of(old_tree), relays_of(new_tree)
    out = []
    for c, k, name, xy, label, local in rows:
        if not isinstance(xy, list) or len(xy) != 2:
            raise Refuse("RESET-UNKNOWN-NET", f"{tn}.{label}", "row has no xy_um to judge reach")
        try:
            q, d, how = choose_relay(name, xy, old, old_tree["depth"], new, new_tree["depth"], limit,
                                     ported(new) if local else ())
        except LookupError:
            raise Refuse("RESET-UNKNOWN-NET", f"{tn}.{label}", f"{name} is not a relay of the solved tree") from None
        except OverflowError as exc:
            raise Refuse("RESET-REACH", f"{tn}.{label}", f"nearest legal relay is {exc.args[0]:.1f} um > {limit:g} um") from None
        c[k] = q
        out.append(dict(row=label, was=name, now=q, reach_um=round(d, 2), how=how,
                        release_offset=old_tree["depth"] - relay_info(old, name)["depth"]))
    return out


# ---------------------------------------------------------------------------------------------- credit loops
def credit_check(record, lanes_added):
    """record = head_loops.derive(); lanes_added {lane: n}.  Refuse a station beyond a loop lane's station budget."""
    budget = record["kcred"]["station_budget_cycles"]
    out = []
    for loop in record["loops"]:
        members = {**loop["return_lanes"], **loop["forward_lanes"]}
        add = sum(n for l, n in lanes_added.items() if l in members)
        if not add:
            continue
        left = budget[str(loop["lane"])]
        hit = sorted(l for l in lanes_added if l in members)
        if add > left:
            raise Refuse("CREDIT-BUDGET", ",".join(hit), f"credit loop lane {loop['lane']} has a station budget of {left}, "
                         f"{add} asked (KCRED hard maximum {record['kcred']['hard_max']})")
        out.append(dict(loop=loop["lane"], lanes=hit, added=add, budget_before=left, budget_after=left - add))
    return out


def loops_record(raw, cycles):
    """-> record, or None when the plan has no LEP hub to trace (not a die with these loops)"""
    import head_loops as HL
    if not any("lep" in p["type"] for p in raw["partitions"]):
        return None
    try:
        return HL.derive(raw, cycles)
    except HL.LoopError as exc:
        raise Refuse("CREDIT-UNKNOWN", "lep", f"head_loops could not trace the credit loops: {exc}") from None


# ---------------------------------------------------------------------------------------------- the pass
def quiet(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*a, **k)


def hop_rows(S, P, lids):
    """longest register-to-register hop of each lane on the plan, and its limit (check.py's own geometry and rule)"""
    import check as C
    out = {}
    for lid in lids:
        _, regs, _ = C.lane_geometry(P, lid)
        hops = C.lane_pin_hops(P, lid, regs)
        reach = min(float(P.lanes[lid].get("reach_um", P.reach)), P.reach)
        out[lid] = dict(max_hop_um=round(max(hops), 2) if hops else 0.0, limit_um=reach)
    return out


def reset_tools(S):
    import reset_tree as RT
    import clock_landings as LC

    def relays_of(T):
        return RT.start_relays(T) if T.get("start") else []

    def tree(raw, tn, path):
        return RT.for_type(S.Plan(copy.deepcopy(raw), path), tn)
    return RT, tree, relays_of, LC.LOCAL_RESET_REACH_UM


def ported_of(RT, P, tn):
    """-> fn(relays) -> relay nets that also drive an rst_o port (a local-reset copy must not take one)"""
    outs = [(o[1], o[2]) for o in RT.out_pins(P, tn)]

    def ported(relays):
        bad = set()
        for xy in outs:
            at = [r for r in relays if r.get("role") == "raw" and MAN(r["xy"], xy) < 1e-3]
            if at:
                bad.add(max(at, key=lambda r: (r["depth"], r["q"]))["q"])
        return bad
    return ported


def seat_station(raw, tn, sn, lanes, tools, work, env):
    """ft_add_station.py once (legal bit sites); plan note and slot note are left as the pass writes them"""
    src, out, led = work / "seat_in.json", work / "seat_out.json", work / "seat_ledger.json"
    src.write_text(json.dumps(raw))
    r = subprocess.run([sys.executable, "-B", str(Path(tools) / "ft_add_station.py"), str(src), str(out), str(led),
                        f"{tn}:{sn}", ",".join(lanes)], capture_output=True, text=True, env=env)
    if not out.is_file() or not led.is_file():
        raise Refuse("NO-SEAT", f"{tn}.{sn}", (r.stderr or r.stdout).strip().splitlines()[-1][:300])
    ledger = json.loads(led.read_text())
    row = ledger[0]
    if r.returncode or row.get("failed"):
        raise Refuse("NO-SEAT", f"{tn}.{sn}", f"{len(row.get('failed') or [])} bits without a legal site inside the hop limit")
    new = json.loads(out.read_text())
    new["note"] = raw.get("note", "")
    slot = next(s for s in new["partition_types"][tn]["ft_slots"] if s["name"] == sn)
    old = next(s for s in raw["partition_types"][tn]["ft_slots"] if s["name"] == sn)
    if "note" in old:
        slot["note"] = old["note"]
    else:
        slot.pop("note", None)
    for p in (src, out, led):
        p.unlink()
    return new, row["worst_hop_um"]


def derive_exports(raw, tn, old_path, tools, work, env):
    src, out = work / "exports_in.json", work / "exports_out.json"
    src.write_text(json.dumps(raw))
    tool = Path(tools).parent / "s81_head" / "head_reset_exports.py"
    if not any(t.get("reset_start_raw_exports") for t in raw["partition_types"].values()):
        src.unlink()
        return raw, []
    r = subprocess.run([sys.executable, "-B", str(tool), "fix", str(old_path), str(src), str(out)], capture_output=True,
                       text=True, env=env)
    if r.returncode or not out.is_file():
        raise Refuse("EXPORT-ROWS", tn, "head_reset_exports fix: " + (r.stderr or r.stdout)[-300:])
    new = json.loads(out.read_text())
    c = subprocess.run([sys.executable, "-B", str(tool), "check", str(out)], capture_output=True, text=True, env=env)
    if c.returncode:
        raise Refuse("EXPORT-ROWS", tn, "head_reset_exports check: " + (c.stdout or c.stderr)[-300:])
    log = [x for x in r.stdout.splitlines() if x.startswith(tn + ".")]
    for p in (src, out):
        p.unlink()
    return new, log


def apply(raw, reqs, plan_path, tools=None, work=None, env=None):
    """-> (new raw, report).  Raises Refuse; `raw` is not modified."""
    S = modules(tools)
    tools = Path(tools or TOOLS)
    import gen
    RT, tree, relays_of, reset_limit = reset_tools(S)
    plan_path = str(plan_path)
    env = dict(env or os.environ)
    own = tempfile.TemporaryDirectory() if work is None else None
    work = Path(own.name if own else work)
    P0 = quiet(S.Plan, copy.deepcopy(raw), plan_path)
    before = quiet(gen.latency_table, P0)
    express = expressibility(raw, P0)
    by = {(r["type"], r["slot"]): r for r in express}
    refused, todo = [], []
    for tn, sn, n, key in reqs:
        row = by.get((tn, sn))
        if row is None:
            refused.append(dict(slot=f"{tn}.{sn}", code="NO-SLOT", why="the plan has no such type / ft slot"))
        elif not row["expressible"]:
            refused.append(dict(slot=f"{tn}.{sn}", code=row["reason"], why=row["detail"]))
        else:
            todo.append((tn, sn, n, key, row))
    report = dict(schema="diecomp.station_pass.v1", slots_total=len(express),
                  slots_expressible=sum(r["expressible"] for r in express), stations=[], refused=refused, slots=express)
    if refused:
        report["status"] = "REFUSED"
        return None, report
    try:
        lanes_added = {}
        for tn, sn, n, key, row in todo:
            for lid in row["lanes"]:
                lanes_added[lid] = lanes_added.get(lid, 0) + n
        rec = loops_record(raw, {k: v["cycles"] for k, v in before.items()})
        report["credit_loops"] = dict(checked=False, why="no LEP hub in this plan") if rec is None else \
            dict(checked=True, hit=credit_check(rec, lanes_added), station_budget_cycles=rec["kcred"]["station_budget_cycles"])
        new = copy.deepcopy(raw)
        types = sorted({t[0] for t in todo})
        old_trees = {tn: tree(raw, tn, plan_path) for tn in types}
        for tn, sn, n, key, row in todo:
            entry = dict(key=key, type=tn, slot=sn, form=row["form"], added=n, lanes=row["lanes"],
                         stations=[row["stations"], row["stations"] + n], resign_types=[tn])
            if row["form"] == "seated":
                worst = []
                for _ in range(n):
                    new, w = seat_station(new, tn, sn, row["lanes"], tools, work, env)
                    worst.append(w)
                entry["seat_worst_hop_um"] = max(worst)
            else:
                slot = next(s for s in new["partition_types"][tn]["ft_slots"] if s["name"] == sn)
                slot["stations"] = row["stations"] + n
            report["stations"].append(entry)
        new_trees = {}
        report["reset_rows"] = {}
        for tn in types:
            P1 = quiet(S.Plan, copy.deepcopy(new), plan_path)
            new_trees[tn] = quiet(RT.for_type, P1, tn)
            report["reset_rows"][tn] = rederive_rows(new, tn, old_trees[tn], new_trees[tn], relays_of,
                                                     ported_of(RT, P1, tn), reset_limit)
            P1b = quiet(S.Plan, copy.deepcopy(new), plan_path)
            verify_rows(new, tn, [r["release_offset"] for r in report["reset_rows"][tn]], quiet(RT.for_type, P1b, tn),
                        relays_of, reset_limit)
        old_path = work / "exports_old.json"
        old_path.write_text(json.dumps(raw))
        penv = dict(env, OT_PLAN_ROOT=os.pathsep.join(x for x in (str(Path(plan_path).parent), env.get("OT_PLAN_ROOT")) if x))
        new, report["export_log"] = derive_exports(new, ",".join(types), old_path, tools, work, penv)
        old_path.unlink()
        changed = sorted(t for t in raw["partition_types"] if raw["partition_types"][t] != new["partition_types"][t])
        if set(changed) - set(types):
            raise Refuse("OTHER-TYPE-CHANGED", ",".join(sorted(set(changed) - set(types))), "a type without a requested station changed")
        P2 = quiet(S.Plan, copy.deepcopy(new), plan_path)
        after = quiet(gen.latency_table, P2)
        new["latency"] = dict(raw.get("latency") or {}, lanes=after)
        lag = {lid: after[lid]["cycles"] - before[lid]["cycles"] for lid in sorted(after)
               if after[lid]["cycles"] != before[lid]["cycles"]}
        hops_before = hop_rows(S, P0, sorted(lanes_added))
        hops = hop_rows(S, quiet(S.Plan, copy.deepcopy(new), plan_path), sorted(lanes_added))
        for lid, h in hops.items():
            h["max_hop_before_um"] = hops_before[lid]["max_hop_um"]
            if h["max_hop_um"] > h["limit_um"] + 1e-6:
                slots = ",".join(f"{e['type']}.{e['slot']}" for e in report["stations"] if lid in e["lanes"])
                raise Refuse("HOP-OVER-LIMIT", slots, f"lane {lid}: longest hop {h['max_hop_um']} um > {h['limit_um']} um")
        report["lane_hops"] = hops
        report["lag_delta_cycles"] = lag
        report["lag_not_requested"] = {l: d for l, d in lag.items() if l not in lanes_added}
        report["lag_absorbed"] = {l: n for l, n in lanes_added.items() if lag.get(l, 0) != n}
        report["resign_types"] = changed
        if rec is not None:
            r2 = loops_record(new, {k: v["cycles"] for k, v in after.items()})
            report["credit_loops"]["kcred_edits_needed"] = r2["kcred"]["plan_edits"]
    except Refuse as exc:
        report["refused"].append(dict(slot=exc.where, code=exc.code, why=exc.why))
        report["status"] = "REFUSED"
        return None, report
    finally:
        if own:
            own.cleanup()
    report["status"] = "APPLIED"
    return new, report


def pending(report, plan_sha, lane):
    """INPUT-SCHEMA v1.7 marker: built first, equivalence not shown"""
    return dict(equivalence="PENDING",
                changes=[dict(kind="stage", where=f"{e['type']}.ft:{e['slot']}", cycles=e["added"]) for e in report["stations"]],
                lag_consumers_missing=["bind lag read-back (v1.4: lag is measured)", "die model transport rows",
                                       "HEAD calendar / lep calendar", "count-align re-solve", "transport depth bench run"],
                plan_sha=plan_sha, lane=lane, lag_delta_cycles=report.get("lag_delta_cycles", {}),
                resign_types=report.get("resign_types", []))


def run(plan, lock, out, sidecar=None, tools=None, plan_root=None, lane="diecomp/station_pass"):
    """-> exit code.  No station entry: byte copies only."""
    plan, out = Path(plan), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    lk = json.loads(Path(lock).read_text()) if lock and Path(lock).is_file() else None
    reqs = requests(lk)
    dst = out / "plan.json"
    if dst.resolve() == plan.resolve():
        raise SystemExit("station_pass: refusing to overwrite the input plan")
    if not reqs:
        shutil.copyfile(plan, dst)
        if sidecar:
            shutil.copyfile(sidecar, out / "sidecar.json")
        return 0
    raw = json.loads(plan.read_text())
    new, report = apply(raw, reqs, plan_root or plan, tools)
    report["plan_in_sha256"], report["lock_sha256"] = sha(plan), sha(Path(lock))
    if new is not None:
        dst.write_text(json.dumps(new, indent=1) + "\n")
        report["plan_out_sha256"] = sha(dst)
        if sidecar:
            shutil.copyfile(sidecar, out / "sidecar.json")
        (out / "EQUIVALENCE_PENDING.json").write_text(json.dumps(pending(report, report["plan_out_sha256"], lane), indent=1) + "\n")
    (out / "station_report.json").write_text(json.dumps(report, indent=1) + "\n")
    for r in report["refused"]:
        print(f"station_pass REFUSED {r['code']} {r['slot']}: {r['why']}")
    print(f"station_pass {report['status']}: {len(report['stations'])} slot(s), {report['slots_expressible']} of "
          f"{report['slots_total']} ft slots expressible -> {out}")
    return 0 if new is not None else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("run", "list"))
    ap.add_argument("--plan", required=True)
    ap.add_argument("--lock")
    ap.add_argument("--out")
    ap.add_argument("--sidecar")
    ap.add_argument("--tools")
    ap.add_argument("--plan-root", help="plan path whose directory resolves relative pin tables")
    ap.add_argument("--lane", default="diecomp/station_pass", help="owner string written into EQUIVALENCE_PENDING.json")
    a = ap.parse_args(argv)
    if a.cmd == "list":
        S = modules(a.tools)
        raw = json.loads(Path(a.plan).read_text())
        rows = expressibility(raw, quiet(S.Plan, copy.deepcopy(raw), str(a.plan_root or a.plan)))
        for r in rows:
            print(f"{r['type']}\t{r['slot']}\t{r['form']}\t{'OK' if r['expressible'] else r['reason']}\t{','.join(r['lanes'][:4])}")
        print(f"{sum(r['expressible'] for r in rows)} of {len(rows)} ft slots expressible")
        return 0
    if not a.out:
        ap.error("run needs --out")
    return run(a.plan, a.lock, a.out, a.sidecar, a.tools, a.plan_root, a.lane)


if __name__ == "__main__":
    sys.exit(main())
