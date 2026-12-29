#!/usr/bin/env python3
"""Torn words of a bound S81 plan: bits that belong together and arrive in different cycles.

usage: word_check.py BUS_GROUPS.json PLAN.json KNOWN.tsv [ARRIVAL.json] [--latency bind_latency.json] [--json OUT]
exit:  0 every finding has a valid reason, 1 a finding without one, 2 an input is not usable or a part of the plan could not be judged (a lane
       with bits that end nowhere, unread lanes without bind_latency.json, a lane into an OR / AND join).

PORT  parts of one sink port that ride different lanes and arrive in different cycles.
PAIR  all bits from one source instance to one sink instance, when they arrive in different cycles (a valid and its data that end in
      different cells; may also hold two independent words, so each needs a reason).
WORD  torn words of svc_arrival_check.py --json.

KNOWN.tsv: key <TAB> reason <TAB> lanes and cycles the reason was given for ("lane=cycles lane=cycles ..."; WORD: "cycles=bits ...").
  * A reason holds for exactly these lanes and cycles.  Anything else on the same key is a finding ("reason given for other cycles").
  * A row without the third column, and a key listed twice, make the file unusable.
  * A reason that names a define with a value (OT_NAME=123) holds only when the plan sets it: asbuilt.defines or the verilog_defines of a
    partition type, with that value, and nowhere with another one.
  * A reason with the word CALENDAR is printed as its own class: the unequal arrival is allowed only if the slot rule of the compiler uses
    this plan's cycles, which nothing here checks.  It is never counted as passed.

Lanes.  Every plan lane is judged at a receiver of this table, or passed on: a lane whose bits a partition only forwards has no receiver of its
own, and its cycles are part of the bound depth of the lane that follows (bind.py bitcyc).  With --latency each lane of the second kind is
followed bit by bit to the lanes that judge it.  A lane with even one bit that ends nowhere is named NOT JUDGED.

In the bind (bind_step): OT_BIND_WORD_CHECK=KNOWN.tsv runs it on the finished bind and writes bind_word_check.json; the findings are printed.
They stop the bind only with OT_BIND_WORD_CHECK_STOP=1 as well.  Without OT_BIND_WORD_CHECK nothing runs."""
import argparse
import collections
import json
import os
import re
import sys
from pathlib import Path

DEFINE = re.compile(r"\b(OT_[A-Z0-9_]+)=([0-9]+)\b")
CALENDAR = re.compile(r"\bCALENDAR\b")


class NotUsable(ValueError):
    pass


def findings(groups, arrival=None):
    """-> {key: [(lane or cycle, cycles or bits), ...]} of everything that arrives in more than one cycle"""
    port, pair = collections.defaultdict(set), collections.defaultdict(set)
    for x in groups["landing"]:
        for m in x["members"]:
            v = (m["lane"], m["landed_stages"])
            port["PORT:%s:%s:%s" % (x["sink_part"], x["sink"], m["sink_port"])].add(v)
            pair["PAIR:%s:%s:%s:%s" % (x["sink_part"], x["sink"].split(".")[0], x["src_part"], m["source"].split(".")[0])].add(v)
    out = {}
    for d in (port, pair):
        for k, v in d.items():
            if len({c for _, c in v}) > 1:
                out[k] = sorted(v, key=lambda z: (z[1], z[0]))
    for t in (arrival or {}).get("torn", []):
        out["WORD:" + t["word"]] = sorted((str(a), b) for a, b in t["stages"].items())
    return out


def read_known(path):
    known = {}
    with open(path) as fh:
        for n, line in enumerate(fh, 1):
            if not line.strip() or line.startswith("#"):
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) != 3 or not all(x.strip() for x in f):
                raise NotUsable(f"{path}:{n}: needs key, reason and the lanes with their cycles: {f[0][:80]}")
            try:
                at = frozenset((a, int(b)) for a, b in (x.rsplit("=", 1) for x in f[2].split()))
            except ValueError:
                raise NotUsable(f"{path}:{n}: cannot read lanes and cycles of {f[0][:80]}") from None
            if f[0] in known:
                raise NotUsable(f"{path}:{n}: {f[0][:80]} is listed twice")
            known[f[0]] = (f[1], at)
    return known


def plan_defines(plan):
    """-> {name: set of values} over the die-wide defines and every partition type's own"""
    out = collections.defaultdict(set)
    rows = list((plan.get("asbuilt") or {}).get("defines") or [])
    for t in (plan.get("partition_types") or {}).values():
        rows += (t or {}).get("verilog_defines") or []
    for r in rows:
        k, _, v = str(r).removeprefix("-D").partition("=")
        out[k.strip()].add(v.strip())
    return out


def bad_reason(reason, defines):
    """-> why the reason does not hold for this plan, or None"""
    for name, val in DEFINE.findall(reason):
        have = defines.get(name, set())
        if have != {val}:
            return f"the reason needs {name}={val}, the plan has {'/'.join(sorted(have)) or 'no such define'}"
    return None


def passed_on(latency, judged):
    """-> ({lane: sorted lanes that judge it}, {lane: bits that end nowhere}) for the lanes of LATENCY that no receiver reads"""
    buses = latency["buses"]
    nxt = collections.defaultdict(lambda: collections.defaultdict(list))        # (partition, incoming lane) -> bit -> [(bus index, bit)]
    for i, b in enumerate(buses):
        for j, s in enumerate(b["source_bits"]):
            if s[0] == "forward":
                nxt[(b["src"], s[1])][s[2]].append((i, j))

    def reach(i, bits, seen):
        b = buses[i]
        if b["lane"] in judged:
            return set(bits), {b["lane"]}
        if i in seen:
            return set(), set()
        ok, by, per = set(), set(), collections.defaultdict(list)
        for q in bits:
            for n, j in nxt.get((b["dst"], b["lane"]), {}).get(q, ()):
                per[n].append((q, j))
        for n, v in per.items():
            r, l = reach(n, [j for _, j in v], seen | {i})
            ok |= {q for q, j in v if j in r}
            by |= l
        return ok, by
    on, lost = {}, {}
    for i, b in enumerate(buses):
        if b["lane"] in judged:
            continue
        ok, by = reach(i, range(b["width"]), frozenset())
        if len(ok) < b["width"]:
            lost[b["lane"]] = lost.get(b["lane"], 0) + b["width"] - len(ok)
        on[b["lane"]] = sorted(set(on.get(b["lane"], ())) | by)
    return {k: v for k, v in on.items() if k not in lost}, lost


def join_sinks(B):
    """{sink port: lanes} of the leaf inputs that read a lane through a re-emitted OR / AND join: bus_groups has no row for them"""
    out = collections.defaultdict(set)
    for (ci, pn, _i), d in B.sinks.items():
        if d[0] in ("or", "and"):
            for u in d[1]:
                if u[0] == "x":
                    L, _j = B.bitpos[(u[1], u[6], u[2], u[3], u[4])]
                    out[f"{B.F.cells[ci].path}.{pn}"].add(L.get("lane") or "no plan lane")
    return {k: sorted(v) for k, v in sorted(out.items())}


def check(groups, plan, known, arrival=None, latency=None, joins=None):
    if not groups.get("landing"):
        raise NotUsable("bus_groups has no landing rows")
    lanes = plan["lanes"]
    want = set(lanes) if isinstance(lanes, dict) else {x["id"] for x in lanes}
    if not want:
        raise NotUsable("the plan has no lanes")
    if arrival is not None and not isinstance(arrival.get("torn"), list):
        raise NotUsable("the arrival record has no list of torn words")
    defines, f = plan_defines(plan), findings(groups, arrival)
    torn, calendar, reasoned = [], [], []
    for k in sorted(f):
        at = " ".join(f"{a}={b}" for a, b in f[k])
        if k not in known:
            torn.append((k, "no reason", at))
            continue
        reason, given = known[k]
        if given != frozenset((a, int(b)) for a, b in f[k]):
            torn.append((k, "reason given for other cycles", at))
            continue
        why = bad_reason(reason, defines)
        if why:
            torn.append((k, why, at))
        else:
            (calendar if CALENDAR.search(reason) else reasoned).append((k, reason, at))
    judged = {m["lane"] for x in groups["landing"] for m in x["members"]}
    on, lost = passed_on(latency, judged) if latency is not None else ({}, {})
    left = sorted(want - judged - set(on))
    idle = [x for x in left if latency is not None and x not in lost]
    missing = {x: f"{lost[x]} bit(s) end at no judged lane" if x in lost else "chain not checked, bind_latency.json not read" for x in left if x not in idle}
    return dict(torn=torn, calendar=calendar, reasoned=reasoned, unused=sorted(set(known) - set(f)), lanes=len(want), judged=len(want & judged),
                passed_on={k: v for k, v in sorted(on.items()) if k in want}, not_judged=missing, idle=idle, joins=joins or {}, arrival=arrival is not None)


def lines(r):
    out = [f"TORN {k}: {why}: {at}" for k, why, at in r["torn"]]
    out += [f"CALENDAR {k}: slot rule must use these cycles: {at}" for k, _, at in r["calendar"]]
    out += [f"UNUSED {k}: listed, but it arrives in one cycle or not at all" for k in r["unused"]]
    out += [f"PASSED ON {k}: judged at {', '.join(v)}" for k, v in r["passed_on"].items()]
    out += [f"IDLE lane {k}: carries nothing in this bind" for k in r["idle"]]
    out += [f"NOT JUDGED lane {k}: {w}" for k, w in r["not_judged"].items()]
    out += [f"NOT CHECKED {k}: OR / AND join of lanes {', '.join(v)}" for k, v in r["joins"].items()]
    out.append(f"word check: {len(r['torn'])} without a valid reason, {len(r['calendar'])} CALENDAR (open, not passed), {len(r['reasoned'])} with a reason; "
               f"lanes: {r['judged']} judged and {len(r['passed_on'])} passed on, {len(r['idle'])} idle, {len(r['not_judged'])} NOT judged, of {r['lanes']}; {len(r['joins'])} join(s) not checked; "
               f"arrival check {'read' if r['arrival'] else 'NOT read'}")
    return out


def verdict(r):
    return 1 if r["torn"] else 2 if r["not_judged"] or r["joins"] else 0


def bind_step(B, groups, latency, plan, out, env=None):
    """-> (summary for bind_report.json or None when switched off, lines to print, errors that stop the bind)"""
    env = os.environ if env is None else env
    known = env.get("OT_BIND_WORD_CHECK")
    if not known:
        return None, [], []
    stop = env.get("OT_BIND_WORD_CHECK_STOP") == "1"
    rec = Path(out) / "bind_word_check.json"
    rec.unlink(missing_ok=True)
    try:
        arr = Path(out) / "bind_svc_arrival.json"
        r = check(groups, plan, read_known(known), json.loads(arr.read_text()) if arr.is_file() else None, latency, join_sinks(B))
    except (OSError, ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
        msg = f"WORD_CHECK not usable: {type(e).__name__}: {e}"[:400]
        return dict(verdict="NOT USABLE", why=msg), [msg], [msg] if stop else []
    rc = verdict(r)
    rec.write_text(json.dumps(dict(known=str(known), stop=stop, rc=rc, **r), indent=1) + "\n")
    text = lines(r)
    bad = [x for x in text if x.startswith(("TORN ", "NOT JUDGED ", "NOT CHECKED "))]
    return (dict(verdict=("PASS", "TORN", "NOT JUDGED")[rc], stop=stop, torn=len(r["torn"]), calendar=len(r["calendar"]), not_judged=len(r["not_judged"]),
                 joins=len(r["joins"])), bad[:40] + text[-1:], [f"WORD_CHECK {x}"[:400] for x in bad] if stop else [])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for x in ("groups", "plan", "known"):
        ap.add_argument(x)
    ap.add_argument("arrival", nargs="?")
    ap.add_argument("--latency")
    ap.add_argument("--json", dest="out")
    a = ap.parse_args(argv)

    def load(p):
        with open(p) as fh:
            return json.load(fh)
    try:
        r = check(load(a.groups), load(a.plan), read_known(a.known), load(a.arrival) if a.arrival else None, load(a.latency) if a.latency else None)
    except (OSError, ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
        print("NOT USABLE:", type(e).__name__, e)
        return 2
    print("\n".join(lines(r)))
    if a.out:
        with open(a.out, "w") as fh:
            json.dump(r, fh, indent=1)
    return verdict(r)


if __name__ == "__main__":
    sys.exit(main())
