#!/usr/bin/env python3
"""probe pvr_receipt: plan-visual receipts survive a tool release (tools/autopilot/plan_visual_review.py request / verdict of the rt).

Two properties on frozen, really receipted forms (spec.json + the request digests + the ledger rows of that item):
  EXACT    the receipt recorded for the exact spec still decides it (GOOD stays GOOD, BAD stays BAD): a release that re-keys the
           form ("form-sha refresh") without a legacy match invalidates every receipt and re-queues every type for review.
  RESPELL  a receipt the rt itself writes for the spec still decides the same form when only a path spelling changes and the
           content is the same: the die tree through its post-bind copy <src>_postbind_<stamp>/, the tools through another
           rt/<sha12>/ (REVIEW-NOW-QC sle_fw_v2__cl69f5e854 11-28: same plan, manifest and tools, receipts cb172ed6 / a2ecc8b5).

Fixture (fixtures/pvr_receipts.json): {"forms": [{"name", "spec": {...}, "plan_sha256", "overlay_sha256", "floorplan_sha256"?,
"ledger": [tsv lines], "expect": "GOOD"|"BAD", "respell": [[from, to], ...]}]}
"""
import argparse
import importlib.util
import json
import sys
from pathlib import Path


def emit(status, detail, **data):
    print(json.dumps({"status": status, "detail": detail[:600], "data": data}, sort_keys=True))
    return 0


def load_pvr(rt, name="plan_visual_review"):
    p = Path(rt) / "tools/autopilot/plan_visual_review.py"
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def respell(value, a, b):
    if isinstance(value, dict):
        return {k: respell(v, a, b) for k, v in value.items()}
    if isinstance(value, list):
        return [respell(v, a, b) for v in value]
    if isinstance(value, str):
        return value.replace(a, b)
    return value


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rt", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--args", default="{}")
    a = ap.parse_args()
    args = json.loads(a.args)
    fx = json.loads(Path(args["fixture"]).read_text())
    P = load_pvr(a.rt)
    R = load_pvr(args["ref"], "plan_visual_review_ref") if args.get("ref") and Path(args["ref"]).is_dir() else None
    bad, n, notes = [], 0, []

    def req(spec, f, mod=None):
        kw = {"plan_sha": f["plan_sha256"], "overlay_sha": f.get("overlay_sha256") or ""}
        if f.get("floorplan_sha256"):
            kw["floorplan_sha256"] = f["floorplan_sha256"]
        return (mod or P).request(spec, **kw)

    for f in fx["forms"]:
        base = req(f["spec"], f)
        # EXACT is differential: a receipt the reference rt still honours must stay honoured (a receipt written later with a newer
        # key is not the candidate's to know); without a reference the frozen expectation is the golden value
        want = R.verdict("\n".join(f["ledger"]), req(f["spec"], f, R)) if R else f["expect"]
        n += 1
        got = P.verdict("\n".join(f["ledger"]), base)
        if want in ("GOOD", "BAD") and got != want:
            bad.append(f"EXACT {f['name']}: receipt {want} -> {got or 'no receipt'} (form {base['form_sha256'][:12]})")
        elif R and want != f["expect"]:
            notes.append(f"{f['name']}: reference already lost its {f['expect']} receipt")
        own = "\t".join([base.get("time", "2026-01-01T00:00:00-08:00"), base["die"], base["item"], base["form_sha256"], "GOOD",
                         "host:/x.png", "0" * 64, "TOOL-RELEASE", "probe"])
        for frm, to in f.get("respell", []):
            n += 1
            alt = req(respell(f["spec"], frm, to), f)
            got = P.verdict(own, alt)
            if got != "GOOD":
                bad.append(f"RESPELL {f['name']}: {Path(frm).name or frm} -> {Path(to).name or to} re-keys the form "
                           f"({base['form_sha256'][:12]} -> {alt['form_sha256'][:12]})")
    if bad:
        return emit("FAIL", f"{len(bad)}/{n} receipts would be lost: " + "; ".join(bad[:4]), lost=bad[:20])
    return emit("PASS", f"{n} receipt decisions kept over {len(fx['forms'])} frozen forms" + (f"; NOTE {'; '.join(notes[:3])}" if notes else ""))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:                                  # noqa: BLE001
        emit("FAIL", f"probe error: {type(e).__name__}: {e}")
        sys.exit(0)
