"""SIGN-QC-HEAD-R2 fallback rip set (when eol_ripset finds no two-net EOL marker): every drc_truth REAL-CANDIDATE marker of ANY rule
(judged exactly as eol_ripset judges one: drc_truth.classify with the class-D patches, counted as the difference), ripping the
signal nets named in its srcs (same-net markers: their one net). Clock-pattern and supply nets are never ripped (reported).
usage: python3 -I real_nets.py DIE_PLAN_DIR MARKS_JSON OUTDIR   -> OUTDIR/{nets.txt, ft.txt (empty), fz_skip.txt (empty), plan.json}; exit 3 = nothing"""
import json, re, sys
from pathlib import Path
dp, marks_f, out = sys.argv[1:4]
sys.path.insert(0, dp)
import drc_truth as T                      # noqa: E402
CLOCK_RE = re.compile(r"(^|/)(clk|clknet|fclk|otstb_cnet|cts_|clkbuf)")
marks = json.load(open(marks_f))
def ns(m): return [s[4:] for s in m.get("srcs", ()) if s.startswith("net:")]
patches = [x for x in marks if x.get("rule") in ("Min Width", "Min Step") and len(ns(x)) == 1 and len(x["srcs"]) == 1]
base = T.classify(patches)["real_candidates"]
rows, nets, skipped = [], [], []
for i, m in enumerate(marks):
    if m in patches:
        continue
    if T.classify(patches + [m])["real_candidates"] - base != 1:
        continue
    keep = []
    for n in ns(m):
        if n in ("VDD", "VSS") or CLOCK_RE.search(n):
            skipped.append(n); continue
        keep.append(n)
        if n not in nets: nets.append(n)
    rows.append(dict(index=i, rule=m.get("rule"), layer=m.get("layer"), box=m.get("box") or m.get("bbox"), nets=ns(m), ripped=keep))
o = Path(out); o.mkdir(parents=True, exist_ok=True)
(o / "nets.txt").write_text(" ".join("{%s}" % n for n in nets) + ("\n" if nets else ""))
(o / "ft.txt").write_text(""); (o / "fz_skip.txt").write_text("")
json.dump({"schema": "sqh2.real_nets.v1", "markers": rows, "skipped_clock_or_supply": skipped}, open(o / "plan.json", "w"), indent=1)
print("REAL markers", len(rows), "nets", len(nets), "skipped", len(skipped), {r["rule"]: 0 for r in rows})
sys.exit(0 if nets else 3)
