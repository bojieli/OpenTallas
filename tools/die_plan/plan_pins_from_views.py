#!/usr/bin/env python3
"""plan_pins_from_views.py PLAN OUT --views VIEWDIR [--types a,b] [--exclude a,b] [--tol UM] [--receipt R.json]

Writes the COUNTED block's pin positions back into a die plan copy: for every partition type with a view (VIEWDIR/<type>/*.lef or
VIEWDIR/<type>.lef, one macro, SIZE = the plan outline), clock.edge_clocks[].tap_um and clock.landing_contract.pins[].xy_um whose
pin centre in the view differs by more than --tol (0.1 um) are set to the view's pin centre.  DIE-KV 12-22: counted blocks carry
pins the plan never learned (62 tap leaves + 382 landing pins in 45 types differed; one of two taps on one site slid by 2.176 um, group
slides up to 58 um), so every tool that reads the plan JSON (datapin_fit, tap_pitch_gate, the die route) saw other sites than the blocks.
Raw-text edit confined to each type's span (the rest of the file is byte-identical); a name that does not match exactly once is a REFUSAL.
OUT is a NEW file (never the input); a receipt lists the changes. exit 0 written/nothing to do, 2 refused.
"""
import argparse
import collections
import hashlib
import json
import os
import re
import sys


def fmt(v):
    s = repr(round(float(v), 6))
    return s[:-2] if s.endswith(".0") else s


def view_pins(path):
    d, cur, inobs, size = {}, None, False, None
    for ln in open(path):
        s = ln.strip()
        if s.startswith("SIZE"):
            a = s.split()
            size = (float(a[1]), float(a[3]))
        elif s.startswith("PIN "):
            cur, inobs = s.split(None, 1)[1], False
        elif s == "OBS":
            inobs, cur = True, None
        elif s.startswith("RECT") and cur and not inobs and cur not in d:
            a = list(map(float, s.split()[1:5]))
            d[cur] = ((a[0] + a[2]) / 2, (a[1] + a[3]) / 2)
    return size, d


def type_span(raw, t):
    k = raw.index('"%s":{' % t, raw.index('"partition_types"'))
    i = raw.index("{", k)
    d, j, ins, esc = 0, i, False, False
    while True:
        c = raw[j]
        if ins:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                ins = False
        elif c == '"':
            ins = True
        elif c == "{":
            d += 1
        elif c == "}":
            d -= 1
            if d == 0:
                return i, j + 1
        j += 1


def num(v):
    return re.escape(fmt(v)) + r"(?:\.0)?"


def plan_changes(plan, viewdir, types, exclude, tol):
    out = []
    for t, ty in sorted(plan["partition_types"].items()):
        if t in exclude or (types and t not in types) or "outline_um" not in ty:
            continue
        cands = [os.path.join(viewdir, t + ".lef")] + sorted(
            os.path.join(viewdir, t, f) for f in (os.listdir(os.path.join(viewdir, t)) if os.path.isdir(os.path.join(viewdir, t)) else []) if f.endswith(".lef"))
        path = next((c for c in cands if os.path.exists(c)), None)
        if not path:
            continue
        size, pins = view_pins(path)
        if not size or abs(size[0] - ty["outline_um"][0]) > 0.01 or abs(size[1] - ty["outline_um"][1]) > 0.01:
            continue
        clk = ty.get("clock") or {}
        for e in clk.get("edge_clocks") or []:
            q = pins.get(e["port"]) or pins.get(e["port"] + "[0]")
            if q and max(abs(q[0] - e["tap_um"][0]), abs(q[1] - e["tap_um"][1])) > tol:
                out.append(dict(type=t, table="edge_clocks", name=e["port"], old=list(e["tap_um"]), new=[round(q[0], 6), round(q[1], 6)]))
        for p in (clk.get("landing_contract") or {}).get("pins") or []:
            q = pins.get(p["name"]) or pins.get(p["name"] + "[0]")
            if q and "xy_um" in p and max(abs(q[0] - p["xy_um"][0]), abs(q[1] - p["xy_um"][1])) > tol:
                out.append(dict(type=t, table="landing_contract", name=p["name"], old=list(p["xy_um"]), new=[round(q[0], 6), round(q[1], 6)]))
    return out


def apply(raw, changes):
    by = collections.defaultdict(list)
    for c in changes:
        by[c["type"]].append(c)
    for t, cs in by.items():
        i, j = type_span(raw, t)
        seg = raw[i:j]
        for c in cs:
            if c["table"] == "edge_clocks":
                pat = r'("port":"%s","tap_um":\[)%s,%s(\])' % (re.escape(c["name"]), num(c["old"][0]), num(c["old"][1]))
            else:
                pat = r'("name":"%s"[^{}]*?"xy_um":\[)%s,%s(\])' % (re.escape(c["name"]), num(c["old"][0]), num(c["old"][1]))
            rx = re.compile(pat)
            n = len(rx.findall(seg))
            if n != 1:
                raise SystemExit("REFUSED %s %s %s matches %d" % (t, c["table"], c["name"], n))
            seg = rx.sub(lambda m: m.group(1) + fmt(c["new"][0]) + "," + fmt(c["new"][1]) + m.group(2), seg)
        raw = raw[:i] + seg + raw[j:]
    return raw


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("out")
    ap.add_argument("--views", required=True)
    ap.add_argument("--types", default="")
    ap.add_argument("--exclude", default="")
    ap.add_argument("--tol", type=float, default=0.1)
    ap.add_argument("--receipt")
    a = ap.parse_args(argv)
    if os.path.abspath(a.out) == os.path.abspath(a.plan) or os.path.exists(a.out):
        print("REFUSED: OUT must be a new file", file=sys.stderr)
        return 2
    raw = open(a.plan, encoding="utf-8").read()
    ch = plan_changes(json.loads(raw), a.views, set(filter(None, a.types.split(","))), set(filter(None, a.exclude.split(","))), a.tol)
    new = apply(raw, ch)
    open(a.out, "w", encoding="utf-8").write(new)
    rec = dict(plan=a.plan, plan_sha256=hashlib.sha256(raw.encode()).hexdigest(), out=a.out, out_sha256=hashlib.sha256(new.encode()).hexdigest(),
               views=a.views, tol_um=a.tol, changes=len(ch), types=len({c["type"] for c in ch}), detail=ch)
    json.dump(rec, open(a.receipt or a.out + ".pins.receipt.json", "w"), indent=1)
    print("plan_pins_from_views: %d pins in %d types; out sha256 %s" % (len(ch), rec["types"], rec["out_sha256"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
