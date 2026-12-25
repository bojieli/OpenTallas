#!/usr/bin/env python3
"""ring_stage_rows.py PLAN.json [--require TYPE,... | --require-all] : the register stage between the ring stop and the control plane
(ot_s81sl_xrt1 / xrt3, instance u_xr) of a slice type is one set of eight relay_depth rows, all with the same D (--ci-depth: the two ci rows
have their own):

    {"inst": "<..>u_xr", "port": "ci_b",   "side": "source", "D": 1}      control beat, with its direction bits
    {"inst": "<..>u_xr", "port": "ci_dir", "side": "source", "D": 1}
    {"inst": "<..>u_xr", "port": P,        "side": "sink",   "D": 1}      P = dl_ev dl_e dl_wv dl_w dl_vv dl_vb

A beat whose valid, data or direction misses the stage is a wrong beat, not a late one (tools/s81_slice/ring_stage_bench.sh), so a type with
some of the rows is refused.  Refused: a missing port, D other than --depth (default 1), a port on the other side, listed twice, bits that
do not cover the port (the binder ignores bits on a source row: relay_depth_map), rows on two different u_xr instances, and a type that
does not hold a control plane core.  Exit 0 = every type with rows, and every required type, is complete; 1 = findings; 2 = usage."""
import argparse
import json
import re
import sys

WIDTH = {"ci_b": 1076, "ci_dir": 3, "dl_ev": 1, "dl_e": 1075, "dl_wv": 1, "dl_w": 1075, "dl_vv": 1, "dl_vb": 275}
SIDE = {p: "source" if p.startswith("ci_") else "sink" for p in WIDTH}
XR = re.compile(r"(^|[._])u_xr$")


def xr_cores(t):
    return [c.get("inst") for c in t.get("hard_cores") or [] if str(c.get("module", "")).startswith("ot_s81sl_xrt")]


def stage_depths(t, name="type"):
    """(ci, dl): cycles the stage adds on the inject and on the delivery pins of one plan type, (0, 0) without rows.  ValueError for a
    partial set, and for two depths inside ci or inside dl."""
    rows = {r["port"]: r.get("D") for r in t.get("relay_depth") or [] if r.get("port") in WIDTH}
    if not rows:
        return 0, 0
    ci, dl = rows.get("ci_b"), rows.get("dl_e")
    for d in (ci, dl):
        if type(d) is not int or d < 1:
            raise ValueError(f"{name}: ring stage depth {d!r} is not a count of registers")
    bad = check_type(name, t, depth=dl, ci_depth=ci)
    if bad:
        raise ValueError("ring stage rows incomplete: " + "; ".join(bad))
    return ci, dl


def stage_depth(t, name="type"):
    """cycles the ring stage adds between router and control plane of one plan type: 0 without rows, the common D of a complete set.
    A partial or uneven set, also one with its own ci depth (stage_depths), has no single depth: ValueError.  For the slice calendar, which must be made for exactly this depth."""
    rows = [r for r in t.get("relay_depth") or [] if r.get("port") in WIDTH]
    if not rows:
        return 0
    d = rows[0].get("D")
    if type(d) is not int or d < 1:
        raise ValueError(f"{name}: ring stage depth {d!r} is not a count of registers")
    bad = check_type(name, t, depth=d)
    if bad:
        raise ValueError("ring stage rows incomplete: " + "; ".join(bad))
    return d


def check_type(name, t, depth=1, required=False, ci_depth=None):
    rows = [r for r in t.get("relay_depth") or [] if r.get("port") in WIDTH]
    out = []
    if not rows:
        return [f"{name}: no ring stage rows (required)"] if required else []
    if not xr_cores(t):
        out.append(f"{name}: ring stage rows on a type without an ot_s81sl_xrt core")
    insts = sorted({re.sub(r"[^A-Za-z0-9_]", "_", str(r.get("inst"))) for r in rows})
    if len(insts) > 1:
        out.append(f"{name}: rows on {len(insts)} instances {insts}")
    for i in insts:
        if not XR.search(i):
            out.append(f"{name}: {i} is not a u_xr instance")
    for p, w in WIDTH.items():
        mine = [r for r in rows if r["port"] == p]
        if not mine:
            out.append(f"{name}: {p} has no row")
            continue
        for r in mine:
            if r.get("side", "source") != SIDE[p]:
                out.append(f"{name}: {p} is on side {r.get('side', 'source')}, not {SIDE[p]}")
            want = ci_depth if ci_depth is not None and p.startswith("ci_") else depth
            if r.get("D") != want:
                out.append(f"{name}: {p} has D {r.get('D')}, not {want}")
        runs = [tuple(r["bits"]) if r.get("bits") else (0, w - 1) for r in mine]
        cover = [b for lo, hi in runs for b in range(lo, hi + 1)]
        if len(cover) != len(set(cover)):
            out.append(f"{name}: {p} bits listed twice")
        miss = sorted(set(range(w)) - set(cover))
        if miss:
            out.append(f"{name}: {p} misses {len(miss)} of {w} bits, first {miss[0]}")
        if SIDE[p] == "source" and len(mine) > 1:
            out.append(f"{name}: {p} source port listed {len(mine)} times (the binder refuses this)")
    return out


def check_plan(plan, depth=1, require=(), require_all=False, ci_depth=None):
    types = plan.get("partition_types") or {}
    out = [f"{t}: required type is not in the plan" for t in require if t not in types]
    done = []
    for n, t in types.items():
        out += check_type(n, t, depth, n in require or (require_all and bool(xr_cores(t))), ci_depth)
        if any(r.get("port") in WIDTH for r in t.get("relay_depth") or []):
            done.append(n)
    return out, done


INST = re.compile(r"^\s*(\w+)\s*(?:#\((?:[^()]|\([^()]*\))*\))?\s*(\w+)\s*\((.*?)\);", re.S | re.M)
CONN = re.compile(r"\.(\w+)\s*\(\s*([^()]*?)\s*\)")
NET = re.compile(r"^(\w+)(?:\[(\d+)(?::(\d+))?\])?$")


def bound_depths(text):
    """{instance: {port: registers}} read from the bound RTL of one slice type: how many ot_dp_dly registers each ring stage word really
    passes between the ot_s81sl_xrt core and the next instance that is not a register.  ValueError if a word is cut into parts, forks into
    stages of its own, or its net cannot be followed."""
    stage_d, stage_q, xr = {}, {}, {}
    for m in INST.finditer(re.sub(r"//[^\n]*", "", text)):
        mod, name, body = m.groups()
        if mod == "ot_dp_dly":
            c = dict(CONN.findall(body))
            d = re.search(r"\.D\((\d+)\)", m.group(0)[:m.group(0).index(name)])
            for key, tab in (("d", stage_d), ("q", stage_q)):
                tab.setdefault(c.get(key, "").split("[")[0], []).append((c.get("d", ""), c.get("q", ""), int(d.group(1)) if d else 0, name))
        elif mod.startswith("ot_s81sl_xrt"):
            xr[name] = dict(CONN.findall(body))
    out = {}
    for name, c in xr.items():
        o = out[name] = {}
        for p, w in WIDTH.items():
            m = NET.match(c.get(p, ""))
            if not m:
                raise ValueError(f"{name}.{p}: connection {c.get(p, 'missing')!r} is not one net")
            net, n = m.group(1), 0
            tab = stage_d if p.startswith("ci_") else stage_q
            while net in tab:
                if len(tab[net]) != 1:
                    raise ValueError(f"{name}.{p}: {len(tab[net])} registers on net {net}")
                d, q, k, inst = tab[net][0]
                b = NET.match(d)
                if k < 1 or not b:
                    raise ValueError(f"{name}.{p}: cannot follow {inst}")
                if b.group(2) and w > 1 and int(b.group(2)) - int(b.group(3) or b.group(2)) + 1 != w:
                    raise ValueError(f"{name}.{p}: {inst} holds only part of the word")
                n, net = n + k, (q if p.startswith("ci_") else d).split("[")[0]
            o[p] = n
    return out


def check_bound(name, text, depth=1, ci_depth=None, may_be_bare=True):
    """findings of one bound slice: every word must pass exactly its depth, or no word any register"""
    try:
        got = bound_depths(text)
    except ValueError as e:
        return [f"{name}: {e}"]
    out = [] if got else [f"{name}: no ot_s81sl_xrt core found"]
    for x, o in got.items():
        if may_be_bare and not any(o.values()):
            continue
        for p, n in o.items():
            want = ci_depth if ci_depth is not None and p.startswith("ci_") else depth
            if n != want:
                out.append(f"{name}: {x}.{p} passes {n} registers in the bound RTL, not {want}")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan", help="plan JSON, or with --bound the bound RTL file of one slice type")
    ap.add_argument("--bound", action="store_true", help="count the registers of each word in the bound RTL instead of reading plan rows")
    ap.add_argument("--depth", type=int, default=1)
    ap.add_argument("--ci-depth", type=int, help="depth of the ci_b / ci_dir rows (default: --depth)")
    ap.add_argument("--require", default="")
    ap.add_argument("--require-all", action="store_true", help="every type that holds an ot_s81sl_xrt core")
    a = ap.parse_args(argv)
    if a.bound:
        with open(a.plan) as f:
            text = f.read()
        bad = check_bound(a.plan, text, a.depth, a.ci_depth, not a.require_all)
        for b in bad:
            print("RING_STAGE_ROWS " + b)
        if not bad:
            print("RING_STAGE_ROWS bound", json.dumps(bound_depths(text)))
        print(f"RING_STAGE_ROWS {'FAIL' if bad else 'PASS'}: bound RTL, {len(bad)} findings")
        return 1 if bad else 0
    with open(a.plan) as f:
        plan = json.load(f)
    bad, done = check_plan(plan, a.depth, [x for x in a.require.split(",") if x], a.require_all, a.ci_depth)
    for b in bad:
        print("RING_STAGE_ROWS " + b)
    print(f"RING_STAGE_ROWS {'FAIL' if bad else 'PASS'}: {len(done)} types with rows, {len(bad)} findings")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
