#!/usr/bin/env python3
"""reclass_next_iteration: re-classify a stopped kit with the CURRENT failfast_rules.py (rt/current), because a kit bound to an old rt
snapshot (KIT_RT_BIND kept) keeps an old kit copy of the classifier (clock-only 'Total 0/0/0' bug: cong.total 0 -> NOT-CONGESTED / fix none).
Read-only on the kit: writes K/NEXT_ITERATION.reclass.json next to NEXT_ITERATION.json; never edits NEXT_ITERATION.json or the kit copy.
    python3 -I reclass_next_iteration.py KIT [--rules PATH/failfast_rules.py] [--out FILE|-]"""
import importlib.util, json, sys
from pathlib import Path
DEFAULT = Path(__file__).resolve().parents[2] / "physical/common_flow/failfast_rules.py"
def reclass(kit, rules=DEFAULT, out_path=None):
    kit = Path(kit)
    s = importlib.util.spec_from_file_location("ffr_cur", str(rules)); R = importlib.util.module_from_spec(s); s.loader.exec_module(R)
    ni = json.loads((kit / "NEXT_ITERATION.json").read_text())
    dec = {k: ni[k] for k in ("overflow", "iteration", "log") if ni.get(k) is not None}
    rep = None
    if dec.get("log"):
        for p in kit.glob("run/reports/asap7/*/base/" + dec["log"]):
            rep = str(p)
    if rep:
        dec["report"] = rep
    new = R.cong_work(str(kit), dec)
    shares = new.get("shares") or {}
    out = {"schema": "opentallas.next_iteration_reclass.v1", "type": ni.get("type"), "was": {"cong_class": ni.get("cong_class"), "fix": ni.get("fix"), "cong_total": (ni.get("cong") or {}).get("total")},
           "now": {"cong_class": new.get("class"), "fix": new.get("fix"), "cong_total": new.get("total"), "evidence": new.get("evidence"), "shares": shares, "over": new.get("over"), "blocked": new.get("blocked")}, "rules": str(rules)}
    if out_path != "-":      # "-" = print only (no file written into the kit)
        Path(out_path or kit / "NEXT_ITERATION.reclass.json").write_text(json.dumps(out, indent=1) + "\n")
    return out
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    rules = sys.argv[sys.argv.index("--rules") + 1] if "--rules" in sys.argv else DEFAULT
    if "--rules" in sys.argv: a.remove(str(rules))
    outp = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else None
    if outp: a.remove(outp)
    print(json.dumps(reclass(a[0], rules, outp), indent=1))
