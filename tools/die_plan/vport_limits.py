#!/usr/bin/env python3
"""KV V port (qkd_pv16_vport_b) static-schedule limits of a bind (KV-PV 2026-12-25).

The port's DQ (request wait) and RT (round trip) parameters are HARDWARE BOUNDS: a boot age above them sets the port's sticky
fault at the first request.  13 routed kv3_pv types carry DQ 15 / RT 31 while their own bind lands RT 112..133, and nothing
stopped: regen_constants judged RT against an environment variable, never against the parameter in the bound port.  It also took
the longer of the two sides, but the port has ONE slot tap for both, so unequal sides fault as well.  Per port, landed stages:

    RT_g = 9 + D(vq_g) + D(rsp_g)      both sides g equal, RT <= the port's RT
    RL_p = 4 + D(request) + RT + D(return)      DQ_p = max(RL) - RL_p <= the port's DQ     (kv_static_params.schedule)
    FIRST_INPUT_AGE = max(RL) + 1      reported (its bound belongs to the pair control, not to the port)

Errors (never latency-advisory: a compiled limit, no boot image can cure it): VPORT_RT_LIMIT, VPORT_DQ_LIMIT, VPORT_SIDES,
VPORT_LANE_MISSING, VPORT_TYPE_UNKNOWN.  A scoped bind (--types) is judged on the ports of the emitted types and on ports of
unknown type; the other ports are reported.
A --trial bind reports the same list without a stop and is DO_NOT_COUNT (see bind_check).

    python3 tools/die_plan/vport_limits.py BIND_DIR [--dq N --rt N] [--json OUT]      exit 0 clean, 3 on a finding
--dq / --rt judge a bind against planned bounds instead of the bound parameters.
"""
import argparse
import json
import re
import sys
from pathlib import Path

RT_SEG, RL_BASE = 9, 4            # = regen_constants.VPORT_RT_SEG / VPORT_RL_BASE (kv_static_params: 4 + W + RT)
MODULE = re.compile(r"qkd_pv16_vport_b\b")
CTL = re.compile(r"pvw_\d(__|\.)u_ctl$")


HELP = ("VPORT_LIMITS_HELP {n} finding(s) stop this bind; per port in bind_vport_limits.json.  A type WITHOUT a V port (hub_*, hgi, pc, "
        "sys_c, ...) is not affected: bind it scoped (--types TYPE).  A type WITH one needs lanes that fit, its own DQ / RT raised "
        "(partition_types[T].leaf_params, module qkd_pv16_vport_b; OT_KV_VPORT_DQ / OT_KV_VPORT_RT for the boot tables), or, for a space "
        "trial that never counts, --trial (OT_BIND_TRIAL=1)")


def is_vport(module):
    return bool(MODULE.match(str(module).lstrip("\\")))


def _int(v):
    import latency_consumers as LC
    return v if isinstance(v, int) else LC._int(v)


def lanes(landing):
    """bus_groups.json landing -> {port: dict(vq {slg: stages}, rsp {slg: stages}, req stages, ret stages)}; every value is a set"""
    out = {}

    def rec(p):
        return out.setdefault(p, dict(vq={}, rsp={}, req=set(), ret=set()))
    for g in landing:
        sink = g["sink"]
        for m in g["members"]:
            src, pin = m["source"].rsplit(".", 1)
            d = m.get("landed_stages", m["bound_stages"])
            if m["sink_port"] == "vreq" and re.fullmatch(r"vq[01]_valid", pin):
                rec(src)["vq"].setdefault(sink, set()).add(d)
            elif pin == "rsp" and re.fullmatch(r"in[01]_valid", m["sink_port"]):
                rec(sink)["rsp"].setdefault(src, set()).add(d)
            elif m["sink_port"] == "pr_t" and pin == "req_t" and CTL.search(src):
                rec(sink)["req"].add(d)
            elif pin == "out_valid" and m["sink_port"] == "in_valid" and CTL.search(sink):
                rec(src)["ret"].add(d)
    return out


def check(landing, ports, scope=None):
    """ports: {leaf path: dict(DQ, RT, type)}; scope: emitted types of a scoped bind or None -> (record, errors)"""
    got = lanes(landing)
    rows, errs = {}, []

    def finding(p, cls, text):
        row = rows[p]
        row["findings"].append(f"{cls} {text}")
        if row["judged"]:
            errs.append(f"{cls} {p} ({row['type']}): {text}")

    def one(p, what, vals):
        if len(vals) != 1:
            finding(p, "VPORT_LANE_MISSING", f"{what}: " + (f"lands at {sorted(vals)} stages (one depth required)" if vals
                                                            else "no such lane in bus_groups.json"))
            return None
        return next(iter(vals))
    for p in sorted(ports):
        q = ports[p]
        g = got.get(p) or dict(vq={}, rsp={}, req=set(), ret=set())
        row = rows[p] = dict(type=q.get("type"), judged=scope is None or q.get("type") in scope or not q.get("type"), limit=dict(DQ=q["DQ"], RT=q["RT"]),
                             sides={}, RT=None, request=None, ret=None, DQ=None, findings=[])
        if not q.get("type"):           # a scoped bind cannot tell whether this port is its own: never silently "another type's"
            finding(p, "VPORT_TYPE_UNKNOWN", "the port's partition type cannot be determined")
        slgs = sorted(set(g["vq"]) | set(g["rsp"]))
        if len(slgs) != 2:
            finding(p, "VPORT_LANE_MISSING", f"{len(slgs)} answering group(s) {slgs}, need 2")
        for s in slgs:
            a, b = one(p, f"request to {s}", g["vq"].get(s, set())), one(p, f"answer from {s}", g["rsp"].get(s, set()))
            row["sides"][s] = None if None in (a, b) else RT_SEG + a + b
        row["request"], row["ret"] = one(p, "request lane pr_t", g["req"]), one(p, "return lane out_valid", g["ret"])
        t = list(row["sides"].values())
        if t and None not in t:
            row["RT"] = max(t)
            if min(t) != max(t):
                finding(p, "VPORT_SIDES", f"round trips differ {row['sides']} (the port has one slot tap for both sides)")
        lim = q["RT"]
        if lim is None or q["DQ"] is None:
            finding(p, "VPORT_LANE_MISSING", f"compiled limits unreadable DQ={q['DQ']} RT={lim}")
        if row["RT"] is not None and lim is not None and row["RT"] > lim:
            finding(p, "VPORT_RT_LIMIT", f"round trip {row['RT']} > compiled RT {lim}")
        if None not in (row["RT"], row["request"], row["ret"]):
            row["RL"] = RL_BASE + row["request"] + row["RT"] + row["ret"]
    rl = [r["RL"] for r in rows.values() if "RL" in r]
    for p, row in rows.items():
        if "RL" not in row:
            continue
        row["DQ"] = max(rl) - row["RL"]
        lim = row["limit"]["DQ"]
        if lim is not None and row["DQ"] > lim:
            finding(p, "VPORT_DQ_LIMIT", f"request wait {row['DQ']} > compiled DQ {lim}")
    rec = dict(schema="opentallas.die_plan.vport_limits.v1", ports=rows, complete=len(rl) == len(rows),
               FIRST_INPUT_AGE=max(rl) + 1 if rl else None, findings=sum(len(r["findings"]) for r in rows.values()), errors=len(errs))
    return rec, errs


def binder_ports(B):
    """the bind's own V ports with the parameters they are bound with (hook / plan leaf_params applied)"""
    out = {}
    for ci, c in enumerate(B.F.cells):
        if c.kind == "leaf" and is_vport(c.module):
            ps = {**B.param_defaults.get((c.ytype, c.module), {}), **c.params}
            part = B.cpart.get(ci)
            out[c.path] = dict(DQ=_int(ps.get("DQ")), RT=_int(ps.get("RT")), type=B.parts[part]["type"] if part in B.parts else None)
    return out


def bind_check(B, bg, scope=None, out=None, trial=None, plan_sha=None):
    """bind.py hook -> (record or None when the die has no V port, errors that stop the bind).  A bind marked as a trial (the one
    switch of all bind stops: bind.py --trial / OT_BIND_TRIAL=1; trial=None reads the environment) reports the same list, does
    not stop and leaves svc_arrival_check.VPORT_MARKER in OUT: the kit RTL, and so the kit, is DO_NOT_COUNT."""
    import svc_arrival_check as SAC
    if out is not None:
        (Path(out) / SAC.VPORT_MARKER).unlink(missing_ok=True)       # of an earlier bind in the same OUT
    ports = binder_ports(B)
    if not ports:
        return None, []
    rec, errs = check(bg["landing"], ports, scope)
    trial = SAC.trial_from_env() if trial is None else bool(trial)
    rec["trial"] = bool(errs and trial and out is not None)
    if not rec["trial"]:
        return rec, errs + ([HELP.format(n=len(errs))] if errs else [])
    for e in errs:
        print(f"bind: DO_NOT_COUNT {e}", flush=True)
    (Path(out) / SAC.VPORT_MARKER).write_text(json.dumps(dict(do_not_count=True, flag="V port limits (--trial)", plan_sha256=plan_sha, findings=errs), indent=1) + "\n")
    return rec, []


def dir_ports(d):
    import regen_constants as RC
    b = RC.Bound(d)
    ap, part = b.applied(), {}
    for g in b.landing:
        part[g["sink"]] = g.get("sink_part")
    out = {}
    for path, leaf in (b.leaves() or {}).items():
        if is_vport(leaf["module"]):
            v = {k: ap[(path, k)][1] if (path, k) in ap else leaf["params"].get(k) for k in ("DQ", "RT")}
            out[path] = dict(DQ=_int(v["DQ"]), RT=_int(v["RT"]), type=part.get(path))
    return b, out


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("bind_dir")
    a.add_argument("--dq", type=int)
    a.add_argument("--rt", type=int)
    a.add_argument("--json")
    o = a.parse_args(argv)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    b, ports = dir_ports(o.bind_dir)
    if not ports:
        print("VPORT_LIMITS ERROR no qkd_pv16_vport_b leaf in", o.bind_dir)
        return 2
    for q in ports.values():
        q["DQ"], q["RT"] = q["DQ"] if o.dq is None else o.dq, q["RT"] if o.rt is None else o.rt
    rec, errs = check(b.landing, ports)
    for p, r in rec["ports"].items():
        print(f"{p} sides {list(r['sides'].values())} request {r['request']} return {r['ret']} DQ {r['DQ']} limit {r['limit']}")
    for e in errs:
        print("FAIL", e)
    print(f"VPORT_LIMITS {'FAIL ' + str(len(errs)) if errs else 'PASS'} ports {len(ports)} FIRST_INPUT_AGE {rec['FIRST_INPUT_AGE']}")
    if o.json:
        Path(o.json).write_text(json.dumps(rec, indent=1) + "\n")
    return 3 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
