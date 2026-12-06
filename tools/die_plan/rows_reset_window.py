#!/usr/bin/env python3
"""rows_reset_window.py PLAN_IN PLAN_OUT REPORT --table TYPE=TT_DUMP.tsv [--table ...] [--c 2] [--limit -42] [--reset-re RE]

MULTICYCLE-ROWS 12-06 (OWNER 12-03 / 12-05: multicycle and extra cycles are pre-approved for closure at 833 ps).
Plan row: script:<tree>/tools/die_plan/rows_reset_window.py::'{in} {out} {report} --table <type>=<dump.tsv>'

RESET RELEASE WINDOW.  A reset release leg (reset relay register -> reset relay register, or reset register -> the
asynchronous reset pins it drives) changes value once per reset and rst_n is held >= 64 clocks (owner 10-29,
reset_leg_plan.py).  The row gives such a leg C clocks instead of one: partition_types[<type>].mcp rows
{name "rstwin_<sha>", c, from, to} -- the EXISTING key (schema.py AUTOLOOP MCP); gen_phys writes
set_multicycle_path -setup C / -hold C-1 into the kit constraint.sdc, sdc_lint accepts exactly those lines and sign-off
times against them.  Netlist, bind, latency table and every schedule date are unchanged (0 cycles, rate 1).

The row never guesses names: the legs come from a MEASURED endpoint table of the type's own kit (tt_path_dump v1:
"E <endpoint pin> <slack> ... <startpoint pin> ..."), and only pairs that are reset on BOTH tests below are taken:
  launch   the launch register is a reset register: a plan relay_split flop / clone of the type, or a name the reset
           generators emit (RESET_RE: u_rrl_<n>, u_srl_<n>, *rst_n*, g_rsreg.rq, u_lrg_*, u_prg_*, u_crr_*).
  capture  either a reset register by the same test (its D pin), or an asynchronous RESETN / SETN pin; in the second case
           the launch glob itself must still be reset-only after its bit index is dropped.
  A reset register that feeds the D pin of a non-reset flop is a synchronous reset CONSUMER: it is counted in the report
  (skipped_sync_consumer) and NOT relaxed.  Data paths are never matched (skipped_data).
Without --table, or with no reset pair below --limit: PLAN_OUT is a byte copy of PLAN_IN.

CONTRACT the row declares (report "contract"; equivalence PENDING until the bench exists): every flop released by a
relaxed leg may leave reset up to C-1 clocks after its published release cycle (METHODOLOGY 4.3), each flop on its own.
That is exact only when the flop's D equals its reset value for those C-1 clocks, i.e. the first START / frame start
reaches the type at least C-1 clocks after release (4.4).  Proof owed: the boot bench with a per-relay release skew of
0..C-1 clocks (reset_boot_contract.py family) and a mutant that starts inside the window.  exact_mcp.py does not cover
it (a capture that samples every cycle / an asynchronous pin is CHECK-BLIND there).
Idempotent: a row of the same name and content is kept; a different row of that name is an error.
"""
import argparse
import hashlib
import json
import re
import shutil
import sys

RESET_RE = (r"(^|[./_])u_rrl_\d+($|[./*])|(^|[./_])u_srl_\d+($|[./*])|rst_n|(^|[./])g_rsreg\.rq|(^|[./])u_lrg_\w+|"
            r"(^|[./])u_prg_\w+|(^|[./])u_crr_\w+|\.u_rr\.relay_q")
ASYNC_PINS = ("RESETN", "SETN")
GLOB_OK = re.compile(r"^[A-Za-z0-9_.$*]+(/[A-Za-z0-9_.$*]+)?$")
MAX_ROWS = 64


class RowError(ValueError):
    pass


def split_point(point):
    """'a.b/q[3]$_DFF_P_/D' -> (cell 'a.b/q[3]$_DFF_P_', pin 'D'); a port has pin ''"""
    if "/" not in point:
        return point, ""
    cell, pin = point.rsplit("/", 1)
    if re.fullmatch(r"[A-Z][A-Z0-9]*", pin):
        return cell, pin
    return point, ""


def base_name(cell):
    """register name without the yosys cell suffix and CTS tap suffix"""
    return re.sub(r"\$_[A-Z0-9_]+_.*$", "", cell)


def cell_glob(cell):
    """word glob of a register cell: bit indices dropped, '/' (a pin separator to the emitter) -> '*'"""
    g = base_name(cell)
    g = re.sub(r"\[\d+\]", "*", g).replace("/", "*")
    g = re.sub(r"\*+", "*", g)
    return g if g.endswith("*") else g + "*"


def is_reset(name, rx, plan_names):
    b = base_name(name)
    return b in plan_names or b.split(".", 1)[-1] in plan_names or bool(rx.search(b))


def plan_reset_names(t):
    out = set()
    for r in t.get("relay_split") or []:
        if isinstance(r, dict):
            out.add(r.get("flop", ""))
            out.update(c.get("name", "") for c in r.get("clones") or [])
    out.discard("")
    return out


def read_table(path, limit):
    rows = []
    with open(path) as f:
        head = f.readline()
        if not head.startswith("#tt_path_dump v1"):
            raise RowError("%s: not a tt_path_dump v1 table" % path)
        for ln in f:
            w = ln.rstrip("\n").split("\t")
            if len(w) < 12 or w[0] != "E" or w[11] not in ("setup", "recovery"):   # recovery = the async-pin check; -setup covers it
                continue
            if float(w[2]) < limit:
                rows.append((w[10], w[1], float(w[2])))
    return rows


def rows_for(t, table, c, limit, rx):
    names = plan_reset_names(t)
    rep = dict(taken=0, skipped_data=0, skipped_sync_consumer=0, skipped_broad=0, worst_taken_ps=None, worst_left_ps=None)
    pairs = {}
    for start, end, slack in table:
        sc, _ = split_point(start)
        ec, epin = split_point(end)
        key = None
        if not is_reset(sc, rx, names):
            rep["skipped_data"] += 1
        elif is_reset(ec, rx, names) and rx.search(cell_glob(ec)):
            key = (cell_glob(sc), cell_glob(ec))
        elif epin in ASYNC_PINS:
            if rx.search(cell_glob(sc)):
                key = (cell_glob(sc), cell_glob(ec) + "/" + epin)
            else:
                rep["skipped_broad"] += 1
        else:
            rep["skipped_sync_consumer"] += 1
        if key is None:
            rep["worst_left_ps"] = slack if rep["worst_left_ps"] is None else min(rep["worst_left_ps"], slack)
            continue
        for g in key:
            if not GLOB_OK.match(g) or not g.strip("*./"):
                raise RowError("glob %r from %s -> %s is outside the mcp vocabulary" % (g, start, end))
        rep["taken"] += 1
        rep["worst_taken_ps"] = slack if rep["worst_taken_ps"] is None else min(rep["worst_taken_ps"], slack)
        pairs.setdefault(key, 0)
        pairs[key] += 1
    out = []
    for (frm, to), n in sorted(pairs.items()):
        name = "rstwin_" + hashlib.sha256(("%s|%s|%d" % (frm, to, c)).encode()).hexdigest()[:10]
        out.append({"name": name, "c": c, "from": [frm], "to": [to]})
    if len(out) > MAX_ROWS:
        raise RowError("%d reset legs: more than %d rows for one type; this is a reset-tree plan problem, not a window" % (len(out), MAX_ROWS))
    return out, rep


def apply(raw, tables, c=2, limit=-42.0, reset_re=None):
    """edits raw in place; -> report.  tables: {type: [(start, end, slack)]}"""
    if not 2 <= c <= 4:
        raise RowError("c must be 2..4 (rst_n is held >= 64 clocks; a longer leg takes a relay_depth stage)")
    if tables and (raw.get("reset") or {}).get("release") != "wavefront":
        raise RowError("plan reset.release is not 'wavefront': no published release cycle to hang the window on")
    rx = re.compile(RESET_RE + ("|" + reset_re if reset_re else ""))
    rep = {"schema": "opentallas.rows_reset_window.v1", "c": c, "limit_ps": limit, "types": {}, "changed": [], "lag": [],
           "contract": {"release_window_clocks": c - 1, "equivalence": "PENDING",
                        "needs": "first START / frame start >= %d clock(s) after the published release of the type; proof = boot "
                                 "bench with per-relay release skew 0..%d and an in-window start mutant" % (c - 1, c - 1),
                        "latency": "0 cycles, rate 1: no lane price, schedule date or token period changes"}}
    for tn in sorted(tables):
        if tn not in raw["partition_types"]:
            raise RowError("%s: no such type" % tn)
        t = raw["partition_types"][tn]
        new, r = rows_for(t, tables[tn], c, limit, rx)
        have = {x["name"]: x for x in t.get("mcp") or []}
        added = []
        for row in new:
            if row["name"] in have:
                if have[row["name"]] != row:
                    raise RowError("%s: the plan already holds a different mcp row %s" % (tn, row["name"]))
                continue
            t.setdefault("mcp", []).append(row)
            added.append(row["name"])
            rep["lag"].append({"scope": "mcp:%s:%s" % (tn, row["name"]), "delta_cycles": 0, "rate": 1, "access_cycles": c})
        r["rows"] = [x["name"] for x in new]
        r["added"] = added
        rep["types"][tn] = r
        if added:
            rep["changed"].append(tn)
    return rep


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("plan_in")
    a.add_argument("plan_out")
    a.add_argument("report")
    a.add_argument("--table", action="append", default=[], metavar="TYPE=FILE")
    a.add_argument("--c", type=int, default=2)
    a.add_argument("--limit", type=float, default=-42.0)
    a.add_argument("--reset-re")
    x = a.parse_args(argv)
    try:
        tables = {}
        for s in x.table:
            if "=" not in s:
                raise RowError("--table takes TYPE=FILE")
            tn, p = s.split("=", 1)
            tables.setdefault(tn, []).extend(read_table(p, x.limit))
        raw = json.load(open(x.plan_in))
        rep = apply(raw, tables, x.c, x.limit, x.reset_re)
    except RowError as e:
        print("rows_reset_window REFUSED: %s" % e, file=sys.stderr)
        return 1
    if rep["changed"]:
        with open(x.plan_out, "w") as f:
            json.dump(raw, f, indent=1)
            f.write("\n")
    else:
        shutil.copyfile(x.plan_in, x.plan_out)
    with open(x.report, "w") as f:
        json.dump(rep, f, indent=1, sort_keys=True)
        f.write("\n")
    print("rows_reset_window: %d type(s) changed, %d row(s)" % (len(rep["changed"]), len(rep["lag"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
