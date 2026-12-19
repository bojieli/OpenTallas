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
  * every port of the database's `create_clock -name clk` list is looked up in the context's clock_ports.
  A difference means the plan given here is not the plan the database was built from (the 12-11 donors had 44 taps against
  the database's 46 -> 2,709 unclocked register pins, signed anyway): the output must not be used without a ruling.

Exit status (the first row that applies):
  3  bad input (no such partition type, sink_bins_file leaving the plan tree, unreadable file)
  5  UNPARSED: a `set_clock_latency -source` statement (in the database SDC or in a generated file) that this tool does not
     recognise, or a database SDC without any `create_clock -name clk` port list.  Fail closed: a form the parser does not know
     must never shrink the comparison silently.  The count of such statements in the file is compared with the count parsed.
  4  MISMATCH: latency or clock-port difference against the database (stale plan)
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

RC_PASS, RC_LINT, RC_INPUT, RC_MISMATCH, RC_UNPARSED, RC_NOT_COMPARED = 0, 1, 3, 4, 5, 6

_SEL = re.compile(r"\[get_(ports|clocks)\s+(\{[^{}\[\]$*?]*\}|[^\s{}\[\]$*?]+)\s*\]")
_CLOCK_ARG = re.compile(r"-clock\s+(?:\[get_clocks\s+(?:\{[^{}\[\]]*\}|\S+?)\s*\]|\S+)")
_NUM = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?\Z")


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
        rest = _CLOCK_ARG.sub(" ", st)
        sels = _SEL.findall(rest)
        rest = _SEL.sub(" ", rest)
        toks = rest.split()
        flags = [t for t in toks if t.startswith("-") and not _NUM.match(t)]
        nums = [t for t in toks if _NUM.match(t)]
        head_ok = toks[:1] == ["set_clock_latency"] and flags.count("-source") == 1
        other = [t for t in toks if t not in ("set_clock_latency", "-source", "-early", "-late") and t not in nums]
        if (not head_ok or other or len(sels) != 1 or len(nums) != 1 or flags.count("-early") > 1 or flags.count("-late") > 1):
            res.unparsed.append(st)
            continue
        kind = "port" if sels[0][0] == "ports" else "clock"
        names = sels[0][1].strip("{}").split()
        if not names:
            res.unparsed.append(st)
            continue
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
        for m in re.finditer(r"get_ports\s+(\{[^{}]*\}|[^\s\]{}]+)", st):
            ports.update(m.group(1).strip("{}").split())
    return ports if seen else None


def _flat(values):
    return {f"{k}:{n}.{w}": v for (k, n), d in values.items() for w, v in d.items()}


def compare_latency(db, tt, ff):
    """db, tt, ff: parse_latency values (ff = {} without an overlay).  Returns (diff, compared, not_compared); keys 'port:NAME.early'.
    Reference = ff where an overlay exists else tt.  Targets only the TT SDC has (overlay present) are NOT COMPARED, except that a
    database target the generator knows nowhere is a difference."""
    a, t, f = _flat(db), _flat(tt), _flat(ff)
    if f:
        ref = f
        not_compared = sorted(k for k in t if k not in f)
        skip = set(not_compared)
    else:
        ref, not_compared, skip = t, [], set()
    diff = {}
    for k in sorted(set(a) | set(ref)):
        if k in skip and k in a:
            continue
        if a.get(k) != ref.get(k):
            diff[k] = (a.get(k), ref.get(k))
    return diff, sorted(k for k in ref if k in a and k not in diff), not_compared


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
    unparsed = mismatch = False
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
        diff, compared, nc = compare_latency(pdb.values, ptt.values, pff.values)
        dbck = dbck or set()
        extra_ck = sorted(dbck - gck)
        n_nc = len(nc)
        rep["latency_reference"] = "generated FF overlay" if ov_text else "generated TT SDC"
        rep["db_sdc"] = dict(path=str(db_sdc), sha256=_sha(db_sdc), statements_seen_parsed=counts,
                             latency_ports_db=len(pdb.values), n_compared=len(compared), latency_diff=dict(list(diff.items())[:12]),
                             n_latency_diff=len(diff), not_compared=nc[:12], n_not_compared=n_nc,
                             clk_ports_db=len(dbck), clk_ports_db_not_in_ctx=extra_ck[:12],
                             unparsed={k: v[:5] for k, v in bad.items() if v})
        unparsed = bool(short)
        mismatch = bool(diff or extra_ck)
        for k, (seen, parsed) in short.items():
            msgs.append(f"REGEN UNPARSED: {k}: parsed {parsed} of {seen} set_clock_latency -source statements"
                        + ("" if k != "db_create_clock" else " (no create_clock -name clk port list)"))
        for k, v in diff.items():
            msgs.append(f"REGEN MISMATCH: {k} database {v[0]} generated {v[1]}")
        for p in extra_ck:
            msgs.append(f"REGEN MISMATCH: clock port {p} in the database create_clock list, not in the context clock_ports")
    rc = (RC_UNPARSED if unparsed else RC_MISMATCH if mismatch else RC_LINT if err else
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
