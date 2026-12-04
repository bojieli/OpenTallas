#!/usr/bin/env python3
"""AUTOLOOP/GEN-KV 12-03: opt-in KV plan row written by tools/autoloop/adapters/kv.py (the KV constructs of the automatic loop).

Usage (row_gate script row):  rows_kv_autoloop.py PLAN_IN PLAN_OUT REPORT SPEC.json
Exactness check:              rows_kv_autoloop.py check PLAN_IN PLAN_OUT SPEC.json      (exit 0 pass / 1 FAIL)

SPEC = {"schema": "autoloop.kv_row.v1", "ops": [...]}; no ops = PLAN_OUT is PLAN_IN byte for byte.
  {"op": "dly_no_latch", "type": T, "latches": [u_fl_..._i | u_fl_..._sg<j>]}   0 cycles.  The named delay -> delay hop
        lockup latches of budgets.r_dly_lockup are plain wires (budgets.r_dly_lockup.<base>.no_latch[T] ->
        kit_dly_lockup no_latch_re): the leg is a full-cycle flop -> flop path again.  The out latches in front of hard
        cores (u_fl_*_o) are refused.  FF hold on the leg is the normal hold flow's job (pregrt_ff_hold + hold sign-off).
  Exactness on the RTL:  rows_kv_autoloop.py rtl-check PLAN_OUT T BOUND.sv [--mutate]  (A = kit pass without the knob,
        B = with it; both with every latch read as a wire must be the same netlist; --mutate drops one delay stage: FAIL)
  {"op": "relay_sites", "type": T, "sites": {flop key: [x_um, y_um]}}   0 cycles, placement seats only.
"""
import copy
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
SPEC_SCHEMA = "autoloop.kv_row.v1"
LATCH_RE = re.compile(r"u_fl_\w+_(i|sg\d+)")
OPS = ("dly_no_latch", "relay_sites")


class RowError(ValueError):
    pass


def _dly_base(plan, t):
    """the budgets.r_dly_lockup entry that covers type t (longest prefix, as gen_phys.dly_lockup_cfg)"""
    v = plan.get("budgets", {}).get("r_dly_lockup") or {}
    hit = [b for b in v if b and t.startswith(b)]
    if not hit:
        raise RowError(f"KV-AUTOLOOP: {t} has no budgets.r_dly_lockup (no hop latch to wire through)")
    return max(hit, key=len)


def apply(plan, spec):
    if spec.get("schema") != SPEC_SCHEMA:
        raise RowError(f"KV-AUTOLOOP: spec schema must be {SPEC_SCHEMA}")
    out = copy.deepcopy(plan)
    rep = {"row": "KV-AUTOLOOP", "ops": []}
    for op in spec.get("ops", []):
        kind, t = op.get("op"), op.get("type")
        if kind not in OPS:
            raise RowError(f"KV-AUTOLOOP: unknown op {kind!r}")
        if t not in out["partition_types"]:
            raise RowError(f"KV-AUTOLOOP: no partition type {t}")
        if kind == "dly_no_latch":
            names = op.get("latches") or []
            bad = [n for n in names if not isinstance(n, str) or not LATCH_RE.fullmatch(n)]
            if not names or bad:
                raise RowError(f"KV-AUTOLOOP: dly_no_latch needs delay -> delay latch names u_fl_*_i / u_fl_*_sg<j>, got {bad[:3]}")
            e = out["budgets"]["r_dly_lockup"][_dly_base(out, t)]
            have = e.setdefault("no_latch", {}).get(t, [])
            e["no_latch"][t] = have + [x for x in names if x not in have]
            rep["ops"].append(dict(op=kind, type=t, added=len([x for x in names if x not in have]), delta_cycles=0))
        else:
            sites = out["partition_types"][t].setdefault("relay_sites", {})
            for k, v in (op.get("sites") or {}).items():
                if k in sites and sites[k] != list(v):
                    raise RowError(f"KV-AUTOLOOP: {t}: {k} already seated at {sites[k]} (a seat is never overwritten)")
                sites[k] = list(v)
            rep["ops"].append(dict(op=kind, type=t, seats=len(op.get("sites") or {}), delta_cycles=0))
    return out, rep


def _strip_allowed(plan, spec):
    """the plan with exactly the keys the spec may change removed: everything left must be identical"""
    p = copy.deepcopy(plan)
    for op in spec.get("ops", []):
        t = op["type"]
        if op["op"] == "dly_no_latch":
            e = p["budgets"]["r_dly_lockup"][_dly_base(p, t)]
            nl = e.get("no_latch")
            if nl is not None:
                nl.pop(t, None)
                if not nl:
                    del e["no_latch"]
        else:
            sites = p["partition_types"][t].get("relay_sites")
            if sites is not None:
                for k in op.get("sites", {}):
                    sites.pop(k, None)
                if not sites:
                    del p["partition_types"][t]["relay_sites"]
    return p


def check(before, after, spec):
    """list of reasons the pair is NOT the exact 0-cycle form of SPEC (empty = pass)"""
    bad = []
    want, _ = apply(before, spec)
    if want != after:
        bad.append("PLAN_OUT is not apply(PLAN_IN, SPEC)")
    if _strip_allowed(before, spec) != _strip_allowed(after, spec):
        diff = [k for k in sorted(set(before) | set(after)) if _strip_allowed(before, spec).get(k) != _strip_allowed(after, spec).get(k)]
        bad.append(f"plan differs outside the physical keys of the spec: {diff}")
    for k in ("lanes", "latency", "ports", "partitions"):
        if before.get(k) != after.get(k):
            bad.append(f"{k} changed: a 0-cycle construct must not touch it")
    return bad


def wired(text):
    """canonical statement list of kit RTL with every ot_dp_lk instance read as a wire (lec.py latch_to_wire)"""
    text = re.sub(r"//[^\n]*", "", text)
    alias = {}

    def take(m):
        alias[m.group(2).strip()] = m.group(1).strip()
        return ""
    text = re.sub(r"\bot_dp_lk\s*#\(\.W\(\d+\)\)\s*\w+\s*\(\.clk\(\w+\),\s*\.d\(([^()]*)\),\s*\.q\(([^()]*)\)\);", take, text)
    text = re.sub(r"\bwire\s*(?:\[[^\]]*\])?\s*([A-Za-z_]\w*)\s*;", lambda m: "" if m.group(1) in alias else m.group(0), text)

    def root(n):
        seen = set()
        while n in alias and n not in seen:
            seen.add(n)
            n = alias[n]
        return n
    text = re.sub(r"(?<![\w.$])[A-Za-z_]\w*", lambda m: root(m.group(0)) if m.group(0) in alias else m.group(0), text)
    return sorted(" ".join(x.split()) for x in text.split(";") if x.strip())


def rtl_check(plan, t, bound_text, mutate=False):
    """list of reasons the knob on type t is not the exact (wires-only) change of the kit RTL (empty = pass)"""
    import gen_phys
    import kit_dly_lockup as DL
    cfg = gen_phys.dly_lockup_cfg(plan.get("budgets", {}), t)
    if not cfg or not cfg.get("no_latch_re"):
        return [f"{t}: the plan names no no_latch for this type"]
    names = cfg.pop("no_latch_re")
    cores = {h["module"] for h in plan["partition_types"][t].get("hard_cores") or [] if h.get("module")}
    kw = dict(seg=cfg.get("seg", 8), tail_groups=cfg.get("tail_groups", 0), pad_min_stations=cfg.get("pad_min_stations", 0),
              inst_seg=cfg.get("inst_seg"), core_re=cfg.get("core_re"), core_types=cores)
    a, lat_a, _ = DL.apply(bound_text, **kw)
    b, lat_b, st = DL.apply(bound_text, no_latch_re=names, **kw)
    bad = []
    if sorted(st.get("dropped", [])) != sorted(names):
        bad.append(f"dropped {len(st.get('dropped', []))} of {len(names)} named latches")
    if len(lat_a) - len(lat_b) != len(names):
        bad.append(f"latch count {len(lat_a)} -> {len(lat_b)}, expected -{len(names)}")
    if mutate:
        b, n = re.subn(r"\.D\((\d+)\)", lambda m: ".D(%d)" % (int(m.group(1)) + 1), b, count=1)
        if not n:
            return []
    if wired(a) != wired(b):
        bad.append("netlists differ with every hop latch read as a wire")
    return bad


def main(argv):
    if len(argv) in (4, 5) and argv[0] == "rtl-check":
        bad = rtl_check(json.loads(Path(argv[1]).read_text()), argv[2], Path(argv[3]).read_text(), argv[4:] == ["--mutate"])
        print("KV-AUTOLOOP rtl-check " + ("PASS" if not bad else "FAIL: " + "; ".join(bad)))
        return 1 if bad else 0
    if len(argv) == 4 and argv[0] == "check":
        bad = check(*(json.loads(Path(a).read_text()) for a in argv[1:3]), json.loads(Path(argv[3]).read_text()))
        print("KV-AUTOLOOP check " + ("PASS" if not bad else "FAIL: " + "; ".join(bad)))
        return 1 if bad else 0
    if len(argv) != 4:
        print(__doc__, file=sys.stderr)
        return 2
    src, dst, report, spec = argv
    spec = json.loads(Path(spec).read_text())
    if not spec.get("ops"):
        Path(dst).write_bytes(Path(src).read_bytes())
        rep = {"row": "KV-AUTOLOOP", "ops": []}
    else:
        plan, rep = apply(json.loads(Path(src).read_text()), spec)
        Path(dst).write_text(json.dumps(plan, indent=1) + "\n")
    Path(report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
