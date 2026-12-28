"""PAD-TABLE-STOP 12-25 (COORD, KV-PV): the landing pads of a bind come from tables (asbuilt.land_r8, land_r8_extra).  Where a lane arrives at another cycle than its
table entry says, the bind leaves that pad out.  Since 12-06 the finding (R8_STALE, R8_UNCOVERED) is a latency advisory, so 30 KV pv binds went through with "errors 0",
among them the routed kv3_pv_v7: its data may arrive before the header.

    stop      an entry of a type this bind builds that was not used and whose pad is > 0, or whose needed pad is no longer the table's; a table made for another plan
              that pads such a type
    report    a table that pads such a type and names no plan: loud, with file and number of pads in the bind record (no_plan), not a stop until NO_PLAN_STOPS is
              switched (COORD 12-25: after DIE-S81, DIE-KV and DIE-HEAD-QC deliver tables with the plan sha)
    warning   the same with pad 0 before and after (QC dvs_W5 rs_s, 25 -> 27)
    trial     bind.py --trial / OT_BIND_TRIAL=1: no stop; OUT/DO_NOT_COUNT_STALE_PADS.json marks the bind and its kits

A type's pads sit where its lanes land, so an entry belongs to the type of its sink partition.  A table names its plan in plan_binding.plan_sha256 = sha256 of the plan
file's bytes; r8.py pads, land_r8_derive.py and `bind.py r8-prepass` write it."""
import fnmatch
import json
import re
from pathlib import Path

CLASS = "PAD_TABLE_STALE"                  # not R8_*: latency_policy would make it an advisory
PV_RULE = 2                                # kv_pv_v_pads.RULE_VERSION
NO_PLAN_STOPS = False                      # COORD's switch: True = a table that names no plan stops the bind like one of another plan
MARKER = "DO_NOT_COUNT_STALE_PADS.json"
RECORD = "bind_pad_tables.json"
REFRESH = ("derive the tables on this plan and bind again (bind.py r8-prepass; land_r8_derive.py; extra tables: their own tool); "
           "a bind of a copy of the plan the tables name: --parent-plan-sha256 SHA OF THAT PLAN (never edit the sha in a table); --trial or OT_BIND_TRIAL=1 binds without counting")


def plan_binding(sha):
    return dict(plan_sha256=sha)


def table_plan(js):
    return str((js.get("plan_binding") or {}).get("plan_sha256") or "").strip().lower() or None


def canon(x):
    """cell names Yosys numbers ($procdff$123, $or$a.sv:12$34) without the numbers"""
    return re.sub(r"\$(\w+)\$(?:[\w.]+:\d+\$)?\d+", r"$\1$#", str(x))


class Needed:
    """pads of a table derived on this bind's own bus groups: (sink, port, bit) -> set of pads, or None where the derivation says nothing"""
    def __init__(self, members=None, error=None):
        self.error, self.at = error, {}
        for m in members or ():
            for a, b in m["sink_bits"]:
                for i in range(a, b + 1):
                    self.at.setdefault((canon(m["sink"]), m["sink_port"], i), set()).add(m["pad"])

    def of(self, sink, port, bits):
        got = [self.at.get((canon(sink), port, i)) for i in bits]
        return None if not got or None in got else set().union(*got)


def pad_of(row):
    """the pad a table entry stands for; an INNER: entry re-sizes a delay inside the partition"""
    if row.get("pad") is not None:
        return int(row["pad"])
    if row.get("landed") is not None and row.get("rec_asbuilt") is not None:
        return abs(int(row["landed"]) - int(row["rec_asbuilt"]))
    return 0


def judge(row, needed):
    """-> (stops, needed pads for the text).  row = one line of bind.write_r8_all"""
    pad = pad_of(row)
    if row["kind"] in ("no_sink", "not_crossing", "inner_no_leaf", "inner_no_edge"):      # the place of the pad is gone from this bind
        return pad > 0, "none, no such landing in this bind"
    want = needed.of(row.get("sink"), row.get("sink_port"), row["bit_list"])
    if want is None:
        return True, "not known" + (f" ({needed.error})" if needed.error else "")
    return pad > 0 or want != {pad}, "/".join(map(str, sorted(want)))


def own_types(planned, requested):
    """planned types a scoped bind builds, None = all.  requested: bind.only_types_requested(), names or patterns, a split variant T__v<n> for T.  A request that
    matches no planned type asks for every type: a name this check cannot place must not switch it off (bind.only_types_select refuses a typo later)"""
    if requested is None:
        return None
    hit = {r: {t for t in planned if fnmatch.fnmatchcase(t, r) or fnmatch.fnmatchcase(t, re.sub(r"__v\d+$", "", r))} for r in requested}
    return set().union(*hit.values()) if all(hit.values()) else None


def types_of(part, part_types):
    """the type(s) of the partition an entry lands in; an unknown partition belongs to every type (nobody can say it is not ours)"""
    return part_types.get(part) or "?"


def pv_rule_faults(js):
    """PV-V-RULE-2 12-25: a KV PV V table (kind kv_pv_v_landing) of the older rule leaves three of four bank groups 1 or 2 cycles wrong (simulated)"""
    if js.get("kind") != "kv_pv_v_landing":
        return []
    out, r, own = [], js.get("pv_rule") or {}, js.get("own_vport") or {}
    if not isinstance(r.get("version"), int) or r["version"] < PV_RULE:
        out.append(f"PV V table of rule version {r.get('version')} (at least {PV_RULE} needed: V words follow the source RTL, not the as-built strip)")
    if not re.fullmatch(r"[0-9a-f]{64}", str(r.get("netlist_sha256"))) or len(r.get("extra_stages") or {}) != 4:
        out.append(f"PV V table without the netlist sha256 and the four repeater counts (extra_stages {r.get('extra_stages')})")
    if (js.get("coverage") or {}).get("complete") is not True:
        out.append(f"PV V table that does not cover the V words of all 512 banks (coverage {js.get('coverage')})")
    n = sum(1 for m in js.get("members", []) if m["id"].startswith("INNER:"))
    if not own.get("parts") or not n or n != own.get("rows"):
        out.append(f"PV V table without the V words of vports in the banks' own partition (own_vport {own.get('rows')} rows, {n} INNER: entries)")
    return out


def check(rows, tables, part_types, own, plan_sha, parent=None, needed=None):
    """rows: stale entries (write_r8_all); tables: [dict(table, plan_sha256, padded={partition: entries with pad > 0})]; part_types: {partition: type};
    own: the types this bind builds, None = all.  -> dict(stop=[lines], warn=[lines], tables=[..])"""
    needed = needed or Needed(error="no derivation")
    ok = {str(x).lower() for x in (plan_sha, parent) if x}
    ours = lambda t: own is None or t == "?" or t in own      # noqa: E731
    stop, warn, info, other, no_plan = [], [], [], {}, []
    for t in tables:
        if any(ours(types_of(p, part_types)) for p in t.get("parts") or ()):
            stop += [f"{CLASS} table {t['table']}: {x}: derive it again (kv_pv_v_pads.py pads)" for x in t.get("faults") or ()]
        sha = t.get("plan_sha256")
        fresh = sha in ok
        info.append(dict(table=t["table"], plan_sha256=sha, for_this_plan=fresh))
        if fresh:
            continue
        by = {}
        for part, n in (t.get("padded") or {}).items():
            tn = types_of(part, part_types)
            if ours(tn):
                by[tn] = by.get(tn, 0) + n
        why = f"was made for plan {sha}" if sha else "names no plan (plan_binding.plan_sha256)"
        if by and not sha:
            no_plan.append(dict(table=t["table"], file=t.get("file"), sha256=t.get("sha256"), padded_entries=sum(by.values()), types=by))
        for tn, n in sorted(by.items()):
            (stop if sha or NO_PLAN_STOPS else warn).append(f"{CLASS} {tn}: table {t['table']} {why}, this bind reads {plan_sha}; {n} of its entries with pad > 0 land in {tn}")
        if not by:
            warn.append(f"{CLASS} table {t['table']} {why}, this bind reads {plan_sha}; none of its pads lands in a type of this bind")
    for r in rows:
        tn = types_of(r.get("sink_part"), part_types)
        if not ours(tn):
            n = other.setdefault(tn, [0, 0])
            n[0] += 1
            n[1] += pad_of(r) > 0
            continue
        bad, want = judge(r, needed)
        bits = r["bit_list"]
        line = (f"{CLASS} {tn}: lane {r.get('lane')} {r['id']} bits {ranges(bits)} ({r['bits']}): table {r.get('table')} source {r.get('rec_source')} as-built "
                f"{r.get('rec_asbuilt')} bound {r.get('rec_bound')} pad {pad_of(r) if r.get('kind') != 'uncovered' else 'no entry'}; bind source {r.get('bind_source')} as-built "
                f"{r.get('bind_asbuilt')} bound {r.get('bind_bound') if r.get('bind_bound') is not None else r.get('bind_bounds')}, needed pad {want}")
        (stop if bad else warn).append(line)
    if other:
        warn.insert(0, f"{CLASS} {sum(n for n, _ in other.values())} stale entries land in types this bind does not build (entries, with pad > 0): "
                    + ", ".join(f"{t} {n} ({p})" for t, (n, p) in sorted(other.items())))
    return dict(stop=stop, warn=warn, tables=info, no_plan=no_plan, other_types={t: dict(entries=n, padded=p) for t, (n, p) in sorted(other.items())})


def ranges(bits):
    out = []
    for b in sorted(set(bits)):
        if out and out[-1][1] == b - 1:
            out[-1][1] = b
        else:
            out.append([b, b])
    return ",".join(f"{a}" if a == b else f"{a}-{b}" for a, b in out) or "-"


def finish(out, res, plan_sha, trial):
    """write the record, and the marker of a trial; -> the lines that stop this bind"""
    out = Path(out)
    (out / MARKER).unlink(missing_ok=True)
    (out / RECORD).write_text(json.dumps(dict(schema="opentallas.bind_pad_tables.v1", plan_sha256=plan_sha, trial=bool(trial and res["stop"]), **res), indent=1) + "\n")
    if res["stop"] and trial:
        (out / MARKER).write_text(json.dumps(dict(do_not_count=True, flag="stale landing pads (--trial)", plan_sha256=plan_sha, findings=res["stop"]), indent=1) + "\n")
        return []
    return res["stop"]
