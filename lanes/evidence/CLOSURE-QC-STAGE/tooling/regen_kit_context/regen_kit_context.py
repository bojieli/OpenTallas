#!/usr/bin/env python3
"""regen_kit_context.py PLAN TYPE OUTDIR [--db-sdc 6_final.sdc]   (CLOSURE-QC-STAGE 12-19)

Regenerates the SDC context of a swept kit with the kit generator's own functions and nothing else:
  constraint.sdc    gen_phys.sdc(P, TYPE, gen_phys.type_pins(P, TYPE))        (write_type_kit line 'constraint.sdc')
  core_taps_ff.sdc  gen_phys.core_tap_ff_sdc + edge_clock_latency_tcl(ff)     (written when the SDC marks OT_CORE_TAP_CORNER_FILE)
  sdc_lint.json     sdc_lint.kit_context(P, TYPE)
and lints the result (sdc_lint.lint, the gate of kit generation).  With --db-sdc it also compares, port by port, the clock
source latencies of the generated SDC with the routed database's own post-route SDC: a difference means the plan given here
is not the plan the database was built from, and the output must not be used (exit 4).
Relative clock.sink_bins_file rows resolve as in kitless.regen_core_taps_ff (taps.input_path).  Exit 0 only when lint passes
(and the comparison, when asked, finds no difference)."""
import json, os, re, sys, hashlib
from pathlib import Path

def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    plan, tn, out = Path(args[0]), args[1], Path(args[2])
    db_sdc = argv[argv.index("--db-sdc") + 1] if "--db-sdc" in argv else None
    if db_sdc: args.remove(db_sdc) if db_sdc in args else None
    tools = Path(os.environ.get("OT_TOOLS", Path(__file__).resolve().parent))
    sys.path.insert(0, str(tools))
    import gen_phys, schema, sdc_lint, taps
    raw = json.loads(plan.read_text())
    if tn not in raw.get("partition_types", {}):
        print(f"REGEN FAILED-INPUT: plan has no partition type {tn}"); return 3
    for name, r in raw["partition_types"].items():
        f = (r.get("clock") or {}).get("sink_bins_file")
        if f and not os.path.isabs(f):
            if os.path.normpath(f).split(os.sep)[0] == os.pardir:
                print(f"REGEN FAILED-INPUT: {name} sink_bins_file leaves the plan tree"); return 3
            r["clock"]["sink_bins_file"] = str(taps.input_path(f, plan.resolve().parent))
    P = schema.Plan(raw, path=plan)
    pins = gen_phys.type_pins(P, tn)
    text = gen_phys.sdc(P, tn, pins)
    out.mkdir(parents=True, exist_ok=True)
    (out / "constraint.sdc").write_text(text)
    if "OT_CORE_TAP_CORNER_FILE" in text:
        (out / "core_taps_ff.sdc").write_text(gen_phys.core_tap_ff_sdc(P, tn) + gen_phys.edge_clock_latency_tcl(P, tn, "ff"))
    ctx = sdc_lint.kit_context(P, tn)
    (out / "sdc_lint.json").write_text(json.dumps(ctx, indent=1) + "\n")
    err = sdc_lint.lint(text, **ctx)
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()[:12]
    rep = dict(plan=str(plan), plan_sha256=sha(plan), type=tn, lint_errors=list(err), clock_ports=len(ctx.get("clock_ports", [])),
               insertion_ps=ctx.get("insertion_ps"), insertion_ff_ps=ctx.get("insertion_ff_ps"),
               files={f.name: sha(f) for f in sorted(out.iterdir()) if f.is_file() and f.name != "REGEN.json"})
    rc = 1 if err else 0
    if db_sdc:
        def lat(t):
            d = {}
            for m in re.finditer(r"set_clock_latency -source -(early|late)\s+(?:-clock \S+\s+)?(-?[\d.]+)\s+(?:-clock \[get_clocks \{\w+\}\]\s+)?\[get_ports \{?(\w+)\}?\]", t):
                d.setdefault(m.group(3), {})[m.group(1)] = float(m.group(2))
            return d
        # the post-route SDC of a routed database holds the tap latencies of the LAST corner its session applied (the FF overlay), so the
        # reference is the generated FF overlay where one exists, the generated TT SDC otherwise; ports only one side has are differences too
        ov = out / "core_taps_ff.sdc"
        a = lat(Path(db_sdc).read_text()); tt = lat(text); ff = lat(ov.read_text()) if ov.is_file() else {}
        b = {p: ff.get(p, tt.get(p)) for p in set(tt) | set(ff) if p in a or p in ff}
        b = {p: v for p, v in b.items() if p in a} if ff else tt
        rep["latency_reference"] = "generated FF overlay" if ff else "generated TT SDC"
        missing_in_gen = sorted(set(a) - set(tt) - set(ff))
        diff = {p: (a.get(p), b.get(p)) for p in sorted(set(a) | set(b)) if a.get(p) != b.get(p)}
        diff.update({p: (a[p], None) for p in missing_in_gen})
        dbck = set(re.findall(r"\[get_ports \{(clk\w*)\}\]", Path(db_sdc).read_text().split("create_clock -name clk", 1)[1].split("create_clock", 1)[0]))
        gck = set(ctx.get("clock_ports", []))
        rep["db_sdc"] = dict(path=db_sdc, sha256=sha(db_sdc), latency_ports_db=len(a), latency_ports_gen=len(b), latency_diff=dict(list(diff.items())[:12]),
                             n_latency_diff=len(diff), clk_ports_db=len(dbck), clk_ports_db_not_in_ctx=sorted(dbck - gck)[:12])
        if diff or (dbck - gck):
            rc = 4
    (out / "REGEN.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep, indent=1)[:3000]); print("REGEN", "PASS" if rc == 0 else f"FAIL rc={rc}")
    return rc

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
