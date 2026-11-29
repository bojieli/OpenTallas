#!/usr/bin/env python3
"""capture_pvr_fixture: freeze really receipted plan-visual forms into fixtures/pvr_receipts.json (run on the hub, read-only).

  capture_pvr_fixture.py --specs PRIVATE_SPECS_DIR --ledger LEDGER.tsv --rt RT --out FIXTURE [--per-die N] [--item ITEM ...]

A form is taken only when the rt's own request() reproduces the request digest recorded beside the spec and verdict() finds its
receipt in the ledger, so the fixture is golden for that rt.  Respell pairs: the die tree <src>/ <-> its post-bind copy
<src>_postbind_<stamp>/ when the spec names either spelling.
"""
import argparse
import importlib.util
import json
import re
from pathlib import Path

STAMP = "_postbind_1127090641/"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--specs", required=True)
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--rt", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--per-die", type=int, default=3)
    ap.add_argument("--item", action="append", default=[])
    a = ap.parse_args()
    spec_ = importlib.util.spec_from_file_location("pvr", Path(a.rt) / "tools/autopilot/plan_visual_review.py")
    P = importlib.util.module_from_spec(spec_)
    spec_.loader.exec_module(P)
    ledger = Path(a.ledger).read_text().splitlines()
    forms, per = [], {}
    reqs = sorted(Path(a.specs).glob("*/*/plan_visual_request.json"), key=lambda p: -p.stat().st_mtime)
    for rq in reqs:
        try:
            r = json.loads(rq.read_text())
            spec = json.loads((rq.parent / "spec.json").read_text())
        except (OSError, ValueError):
            continue
        forced = any(i in str(rq) for i in a.item)
        if per.get(r["die"], 0) >= a.per_die and not forced:
            continue
        try:
            got = P.request(spec, plan_sha=r["plan_sha256"], overlay_sha=r.get("overlay_sha256") or "")
        except Exception:                                  # noqa: BLE001 - a spec this rt cannot key is not a fixture
            continue
        if r["form_sha256"] not in (got["form_sha256"], got.get("legacy_form_sha256")):
            continue
        lines = [l for l in ledger if "\t".join([r["die"], r["item"]]) in l]
        v = P.verdict("\n".join(lines), got)
        if v not in ("GOOD", "BAD"):
            continue
        src = str(spec.get("src") or "").rstrip("/")
        text = json.dumps(spec)
        pairs = []
        if src and re.search(re.escape(src) + r"_postbind_[0-9]+/", text):
            m = re.search(re.escape(src) + r"(_postbind_[0-9]+/)", text)
            pairs.append([src + m.group(1), src + "/"])
        elif src and (src + "/") in json.dumps(spec.get("gen_args") or []):
            pairs.append([src + "/", src + STAMP])
        forms.append({"name": f"{r['die']}/{r['item']}/{rq.parent.name}", "spec": spec, "plan_sha256": r["plan_sha256"],
                      "overlay_sha256": r.get("overlay_sha256") or "", "ledger": lines, "expect": v, "respell": pairs})
        per[r["die"]] = per.get(r["die"], 0) + 1
    Path(a.out).write_text(json.dumps({"captured_with": Path(a.rt).name, "forms": forms}, indent=1, sort_keys=True) + "\n")
    print(f"{len(forms)} forms: {per}; respell pairs {sum(len(f['respell']) for f in forms)}")


if __name__ == "__main__":
    main()
