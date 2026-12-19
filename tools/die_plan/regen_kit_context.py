#!/usr/bin/env python3
"""regen_kit_context.py PLAN TYPE OUTDIR [--db-sdc 6_final.sdc] [--strict]   (CLOSURE-QC-STAGE 12-19)

Regenerates the SDC context of a swept kit with the kit generator's own functions (imported, never copied) and nothing else:
  constraint.sdc    gen_phys.sdc(P, TYPE, gen_phys.type_pins(P, TYPE))        (write_type_kit: 'constraint.sdc')
  core_taps_ff.sdc  gen_phys.core_tap_ff_sdc + edge_clock_latency_tcl(ff)     (written when the SDC carries the generator's
                                                                               OT_CORE_TAP_CORNER_FILE marker, the same condition
                                                                               write_type_kit tests)
  sdc_lint.json     sdc_lint.kit_context(P, TYPE)
and lints the result (sdc_lint.lint, the gate of kit generation).  The output directory is then given to
`kitless.py --donor OUT` (no --allow-postroute-sdc): the kit gets the golden-form SDC (no current_design, no [list ...]),
sdc_lint PASS and insertion_ff_ps.

With --db-sdc it also CHECKS the routed database's own post-route SDC against the generated one:
  * every `set_clock_latency -source` target (port or clock, early and late) of the database SDC is compared, exactly (no
    rounding), with the generated value.  A routed database holds the tap latencies of the LAST corner its session applied
    (the FF overlay), so the reference is the generated FF overlay where one exists, the generated TT SDC otherwise.
  * every port of the database's `create_clock -name clk` list is looked up in the context's clock_ports, and every port of the
    generated SDC's own `-name clk` list in the database's (the reverse check).
  * bus-bit port names are read: `{x[0]}`, `{a[0] a[1]}`, `x\\[0\\]`.  A routed database names a one-bit bus `NAME[0]` where the
    generator declares the scalar `NAME`: that pair is matched (reported as one_bit_bus_aliases) only when the database has no other
    bit of NAME and the generator no NAME[..].
  A difference means the plan given here is not the plan the database was built from (the 12-11 donors had 44 taps against
  the database's 46 -> 2,709 unclocked register pins, signed anyway): the output must not be used without a ruling.

Exit status (the first row that applies):
  3  bad input (no such partition type, sink_bins_file leaving the plan tree, unreadable file)
  5  UNPARSED: a `set_clock_latency -source` statement (in the database SDC or in a generated file) that this tool does not
     recognise, or a database SDC without any `create_clock -name clk` port list.  Fail closed: a form the parser does not know
     must never shrink the comparison silently.  The count of such statements in the file is compared with the count parsed.
  4  MISMATCH: a latency target both sides have, with different values (stale plan; includes WINDOW: the database holds ONE latency
     per tap, early == late, where the generator emits an early/late window; reported per target, never silently equal)
  7  MISSING (only when no value mismatch): a target / clock port the database SDC has and the regenerated SDC lacks (extra tap: the
     44-vs-46 case), or the reverse (regenerated, absent from the database).  A different class from a value mismatch.
  1  sdc_lint errors on the generated SDC
  6  only with --strict: some latency targets were NOT COMPARED (see below) and nothing else failed
  0  PASS
Without --strict, NOT COMPARED never changes the exit status; it is printed (`REGEN PASS ... NOT COMPARED n`) and recorded
in REGEN.json (db_sdc.not_compared, n_not_compared), so a PASS with n > 0 is a pass on the compared targets only.

NOT COMPARED (known gap 3): when the generated side has an FF overlay, targets that only the generated TT SDC carries (not
overridden by the overlay) are not compared, because the database SDC holds FF values for the taps.  Compare them against a
TT-corner post-route SDC (5_1_grt.sdc) when one exists; this tool does not read one.

Known gaps that remain (not blockers):
  1. ordering: the latency parser reads statement by statement; a later statement overrides an earlier one for the same target
     (SDC semantics) on both sides; Tcl control flow around a statement is not evaluated (such a line is UNPARSED, rc 5).
  4. the child views are not checked.  The plan tree can still name pre-rebuild lane cores (LEF/lib sha differ from the counted
     cores); kitless picks files by name.  A sibling check (child lib/LEF sha against the counted child record) belongs in
     kitless.py or signoff.py, not here.
  5. only QC types were run on a real database (CLOSURE-QC-STAGE 12-19).  No S81/HEAD/KV type was tried; the tests use the
     repository's tiny_plan.json fixture and duck-typed text, not a real kit.
Relative clock.sink_bins_file rows resolve as in kitless.regen_core_taps_ff (taps.input_path)."""
import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

RC_PASS, RC_LINT, RC_INPUT, RC_MISMATCH, RC_UNPARSED, RC_NOT_COMPARED, RC_MISSING = 0, 1, 3, 4, 5, 6, 7

_SELSTART = re.compile(r"\[get_(ports|clocks)\s+")
_UNBRACED = re.compile(r"(?:\\.|[^\s\[\]{}\\])+")
_NAME = re.compile(r"[\w.:/\-]+(?:\[\d+\])*\Z")
_NUM = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?\Z")


def _unescape(n):
    return n.replace("\\[", "[").replace("\\]", "]")


def take_selectors(st):
    """split a statement into ([(kind, [names], is_clock_arg)], remainder).  Reads [get_ports X] / [get_clocks X] where X is NAME,
    NAME[3] (bus bit), NAME\\[3\\] (escaped) or {N1 N2[0] ..}.  A selector it cannot read (variables, [list ..], wildcards, a bad
    name) is returned with names None, so the caller fails closed.  is_clock_arg: the selector is the argument of -clock."""
    sels, out, i = [], [], 0
    while True:
        m = _SELSTART.search(st, i)
        if not m:
            out.append(st[i:])
            break
        out.append(st[i:m.start()])
        j, names = m.end(), None
        if j < len(st) and st[j] == "{":
            k = st.find("}", j)
            if k >= 0 and "{" not in st[j + 1:k]:
                names, j = st[j + 1:k].split(), k + 1
        else:
            u = _UNBRACED.match(st, j)
            if u:
                names, j = [u.group(0)], u.end()
        while j < len(st) and st[j] in " \t":
            j += 1
        if names is not None and j < len(st) and st[j] == "]":
            names = [_unescape(n) for n in names]
            if not names or not all(_NAME.match(n) for n in names):
                names = None
            j += 1
        else:
            names = None
            e = st.find("]", j)
            j = e + 1 if e >= 0 else len(st)
        pre = "".join(out)
        isck = bool(re.search(r"-clock\s+\Z", pre))
        if isck:
            out = [re.sub(r"-clock\s+\Z", " ", pre)]
        sels.append((m.group(1), names, isck))
        out.append(" ")
        i = j
    return sels, "".join(out)


class LatencyParse:
    """values {(kind, name): {"early": v, "late": v}}; n_source = non-comment statements that mention `set_clock_latency` and
    `-source` (independent count); unparsed = those that the grammar above did not recognise (never silently dropped)."""

    def __init__(self):
        self.values, self.n_source, self.unparsed, self.n_parsed = {}, 0, [], 0


def _statements(text):
    cur = ""
    for raw in text.splitlines():
        line = cur + raw
        if line.rstrip().endswith("\\"):
            cur = line.rstrip()[:-1] + " "
            continue
        cur = ""
        yield line.strip()
    if cur:
        yield cur.strip()


def parse_latency(text):
    """parse every `set_clock_latency -source ...` statement of an SDC.  Recognised grammar (the forms gen_phys emits and the
    write_sdc form of a routed database): set_clock_latency -source [-early|-late] [-clock NAME|[get_clocks {NAME}]] VALUE
    [get_ports NAME|{N1 N2 ..}] | [get_clocks NAME|{..}]; no -early/-late = both.  Anything else is recorded in .unparsed."""
    res = LatencyParse()
    for st in _statements(text):
        if st.startswith("#") or "set_clock_latency" not in st or "-source" not in st:
            continue
        res.n_source += 1
        sels, rest = take_selectors(st)
        rest = re.sub(r"-clock\s+[^\s\[\]{}]+", " ", rest)         # -clock NAME
        ck = [x for x in sels if x[2]]
        sels = [x for x in sels if not x[2]]
        toks = rest.split()
        flags = [t for t in toks if t.startswith("-") and not _NUM.match(t)]
        nums = [t for t in toks if _NUM.match(t)]
        head_ok = toks[:1] == ["set_clock_latency"] and flags.count("-source") == 1
        other = [t for t in toks if t not in ("set_clock_latency", "-source", "-early", "-late") and t not in nums]
        if (not head_ok or other or len(sels) != 1 or sels[0][1] is None or len(nums) != 1 or len(ck) > 1 or any(c[1] is None for c in ck)
                or flags.count("-early") > 1 or flags.count("-late") > 1):
            res.unparsed.append(st)
            continue
        kind = "port" if sels[0][0] == "ports" else "clock"
        names = sels[0][1]
        which = [w for w in ("early", "late") if "-" + w in flags] or ["early", "late"]
        for n in names:
            d = res.values.setdefault((kind, n), {})
            for w in which:
                d[w] = float(nums[0])
        res.n_parsed += 1
    return res


def parse_clk_ports(text):
    """the ports of the database SDC's `create_clock -name clk ...` statements (one port, a {a b ..} list, or several statements);
    None when the SDC has no such statement"""
    ports, seen = set(), False
    for st in _statements(text):
        if st.startswith("#") or not re.match(r"create_clock\b.*-name\s+clk\s", st + " "):
            continue
        seen = True
        sels, _ = take_selectors(st)
        for kind, names, _isck in sels:
            if kind == "ports":
                if names is None:
                    return None      # an unreadable port list: no usable list (rc 5)
                ports.update(names)
    return ports if seen else None


def _flat(values):
    return {f"{k}:{n}.{w}": v for (k, n), d in values.items() for w, v in d.items()}


def one_bit_aliases(db_names, gen_names):
    """{database name: generated name}: the routed database names a one-bit bus port NAME[0] where the generator declares the scalar NAME.
    Only when the database has no other bit of that bus, the database does not also hold the scalar NAME (a collision: both stay
    distinct, so the extra NAME[0] is reported as MISSING instead of being overwritten by, or overwriting, the scalar) and the generator
    has no NAME[..] of its own.  Only index 0: a lone NAME[3] is never the scalar NAME."""
    out = {}
    for n in db_names:
        m = re.match(r"(.+)\[0\]\Z", n)
        if not m or m.group(1) not in gen_names:
            continue
        base = m.group(1)
        if base in db_names or any(x.startswith(base + "[") and x != n for x in db_names) or any(x.startswith(base + "[") for x in gen_names):
            continue
        out[n] = base
    return out


def compare_latency(db, tt, ff):
    """db, tt, ff: parse_latency values (ff = {} without an overlay).  Reference = ff where an overlay exists else tt.  Returns a dict:
      value_diff            {key: (database, generated)} both sides have the target, values differ (key 'port:NAME.early')
      window                the subset of value_diff where the database holds ONE latency (early == late) and the generator a window
      missing_in_generated  database targets the generator has nowhere (stale plan: extra tap)
      missing_in_database   generated reference targets the database lacks (the reverse check)
      compared / not_compared / aliases
    Targets only the generated TT SDC has (overlay present) are NOT COMPARED: the database holds FF values for them."""
    names = lambda v: {n for (_k, n) in v}                                        # noqa: E731
    al = one_bit_aliases(names(db), names(tt) | names(ff))
    db = {(k, al.get(n, n)): v for (k, n), v in db.items()}
    a, t, f = _flat(db), _flat(tt), _flat(ff)
    ref, not_compared = (f, sorted(k for k in t if k not in f)) if f else (t, [])
    skip = set(not_compared)
    vd, mg, md = {}, {}, {}
    for k in sorted(set(a) | set(ref)):
        if k in skip and k in a:
            continue
        if k not in ref and k not in t:
            mg[k] = (a[k], None)
        elif k not in a:
            md[k] = (None, ref[k])
        elif k in ref and a[k] != ref[k]:
            vd[k] = (a[k], ref[k])
    win = {}
    for k, (d, g) in vd.items():
        base, w = k.rsplit(".", 1)
        o = base + (".late" if w == "early" else ".early")
        if a.get(base + ".early") == a.get(base + ".late") and ref.get(base + ".early") != ref.get(base + ".late") and o in ref:
            win[k] = (d, g)
    return dict(value_diff=vd, window=win, missing_in_generated=mg, missing_in_database=md, aliases=al, not_compared=not_compared,
                compared=sorted(k for k in ref if k in a and k not in vd))


def _sha(p, n=12):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:n]


def regen(plan, tn, out, db_sdc=None, strict=False, tools=None):
    """returns (rc, report dict, messages)"""
    plan, out = Path(plan), Path(out)
    tools = Path(tools or os.environ.get("OT_TOOLS") or Path(__file__).resolve().parent)
    if str(tools) not in sys.path:
        sys.path.insert(0, str(tools))
    import gen_phys
    import schema
    import sdc_lint
    import taps
    msgs = []
    try:
        raw = json.loads(plan.read_text())
    except (OSError, ValueError) as e:
        return RC_INPUT, {}, [f"REGEN FAILED-INPUT: plan {plan}: {e}"]
    if tn not in raw.get("partition_types", {}):
        return RC_INPUT, {}, [f"REGEN FAILED-INPUT: plan has no partition type {tn}"]
    if db_sdc is not None and not Path(db_sdc).is_file():
        return RC_INPUT, {}, [f"REGEN FAILED-INPUT: --db-sdc {db_sdc} is not a file"]
    for name, r in raw["partition_types"].items():
        f = (r.get("clock") or {}).get("sink_bins_file")
        if f and not os.path.isabs(f):
            # same rule as kitless KITLESS-DOTDOT-1219
            if os.path.normpath(f).split(os.sep)[0] == os.pardir:
                return RC_INPUT, {}, [f"REGEN FAILED-INPUT: {name} sink_bins_file {f} leaves the plan tree ('..'): refused"]
            r["clock"]["sink_bins_file"] = str(taps.input_path(f, plan.resolve().parent))
    P = schema.Plan(raw, path=plan)
    text = gen_phys.sdc(P, tn, gen_phys.type_pins(P, tn))
    out.mkdir(parents=True, exist_ok=True)
    (out / "constraint.sdc").write_text(text)
    ov = out / "core_taps_ff.sdc"
    if ov.exists():
        ov.unlink()                     # never leave an overlay of an earlier run beside a SDC that does not ask for one
    ov_text = ""
    if "OT_CORE_TAP_CORNER_FILE" in text:
        ov_text = gen_phys.core_tap_ff_sdc(P, tn) + gen_phys.edge_clock_latency_tcl(P, tn, "ff")
        ov.write_text(ov_text)
    ctx = sdc_lint.kit_context(P, tn)
    (out / "sdc_lint.json").write_text(json.dumps(ctx, indent=1) + "\n")
    err = sdc_lint.lint(text, **ctx)
    rep = dict(plan=str(plan), plan_sha256=_sha(plan), type=tn, lint_errors=list(err),
               clock_ports=len(ctx.get("clock_ports", [])), insertion_ps=ctx.get("insertion_ps"),
               insertion_ff_ps=ctx.get("insertion_ff_ps"),
               files={f.name: _sha(f) for f in sorted(out.iterdir()) if f.is_file() and f.name != "REGEN.json"})
    unparsed = mismatch = missing = False
    n_nc = 0
    if db_sdc is not None:
        db_text = Path(db_sdc).read_text()
        pdb, ptt, pff = parse_latency(db_text), parse_latency(text), parse_latency(ov_text)
        bad = {"db": pdb.unparsed, "generated_tt": ptt.unparsed, "generated_ff": pff.unparsed}
        counts = {"db": (pdb.n_source, pdb.n_parsed), "generated_tt": (ptt.n_source, ptt.n_parsed), "generated_ff": (pff.n_source, pff.n_parsed)}
        # the denominator: statements seen vs statements parsed, per file; a difference of any size fails (never "parsed 0 of N" -> PASS)
        short = {k: v for k, v in counts.items() if v[0] != v[1] or bad[k]}
        dbck, gck = parse_clk_ports(db_text), set(ctx.get("clock_ports", []))
        if dbck is None or (not dbck and gck):
            short["db_create_clock"] = (None, 0)
        cmp = compare_latency(pdb.values, ptt.values, pff.values)
        diff, nc = cmp["value_diff"], cmp["not_compared"]
        miss_g, miss_d = cmp["missing_in_generated"], cmp["missing_in_database"]
        dbck = dbck or set()
        ck_al = one_bit_aliases(dbck, gck)
        dbck = {ck_al.get(n, n) for n in dbck}
        gen_ck = parse_clk_ports(text) or set()                      # the generated SDC's own `create_clock -name clk` list
        ck_extra, ck_lack = sorted(dbck - gck), sorted(gen_ck - dbck)      # database-only (vs the context) / generated-only (reverse)
        n_nc = len(nc)
        rep["latency_reference"] = "generated FF overlay" if ov_text else "generated TT SDC"
        rep["db_sdc"] = dict(path=str(db_sdc), sha256=_sha(db_sdc), statements_seen_parsed=counts,
                             latency_ports_db=len(pdb.values), n_compared=len(cmp["compared"]),
                             latency_diff=dict(list(diff.items())[:12]), n_latency_diff=len(diff),
                             window_vs_single=dict(list(cmp["window"].items())[:12]), n_window_vs_single=len(cmp["window"]),
                             missing_in_generated=dict(list(miss_g.items())[:12]), n_missing_in_generated=len(miss_g),
                             missing_in_database=dict(list(miss_d.items())[:12]), n_missing_in_database=len(miss_d),
                             one_bit_bus_aliases=dict(list({**cmp["aliases"], **ck_al}.items())[:12]),
                             not_compared=nc[:12], n_not_compared=n_nc,
                             clk_ports_db=len(dbck), clk_ports_db_not_in_ctx=ck_extra[:12], clk_ports_generated_not_in_db=ck_lack[:12],
                             unparsed={k: v[:5] for k, v in bad.items() if v})
        unparsed = bool(short)
        mismatch = bool(diff)
        missing = bool(miss_g or miss_d or ck_extra or ck_lack)
        for k, (seen, parsed) in short.items():
            msgs.append(f"REGEN UNPARSED: {k}: parsed {parsed} of {seen} set_clock_latency -source statements"
                        + ("" if k != "db_create_clock" else " (no create_clock -name clk port list)"))
        for k, v in diff.items():
            msgs.append(f"REGEN MISMATCH: {k} database {v[0]} generated {v[1]}" + (" (WINDOW: database holds a single latency)" if k in cmp["window"] else ""))
        for k, v in miss_g.items():
            msgs.append(f"REGEN MISSING: {k} in the database SDC ({v[0]}), not in the regenerated SDC")
        for k, v in miss_d.items():
            msgs.append(f"REGEN MISSING: {k} in the regenerated SDC ({v[1]}), not in the database SDC")
        for p_ in ck_extra:
            msgs.append(f"REGEN MISSING: clock port {p_} in the database create_clock list, not in the context clock_ports")
        for p_ in ck_lack:
            msgs.append(f"REGEN MISSING: clock port {p_} in the regenerated create_clock list, not in the database create_clock list")
    rc = (RC_UNPARSED if unparsed else RC_MISMATCH if mismatch else RC_MISSING if missing else RC_LINT if err else
          RC_NOT_COMPARED if (strict and n_nc) else RC_PASS)
    rep["rc"] = rc
    (out / "REGEN.json").write_text(json.dumps(rep, indent=1) + "\n")
    msgs.append(json.dumps(rep, indent=1)[:3000])
    nc_note = f" (NOT COMPARED {n_nc} latency targets: TT-only, database holds FF)" if n_nc else ""
    msgs.append("REGEN PASS" + nc_note if rc == 0 else f"REGEN FAIL rc={rc}" + nc_note)
    return rc, rep, msgs


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan")
    ap.add_argument("type")
    ap.add_argument("out")
    ap.add_argument("--db-sdc", default=None, help="the routed database's post-route SDC (6_final.sdc) to check the tap latencies against")
    ap.add_argument("--strict", action="store_true", help="exit 6 when any latency target was NOT COMPARED")
    a = ap.parse_args(argv)
    rc, _rep, msgs = regen(a.plan, a.type, a.out, a.db_sdc, a.strict)
    print("\n".join(msgs))
    return rc


if __name__ == "__main__":
    sys.exit(main())
