#!/usr/bin/env python3
"""PRECTS-VIEWS 12-25 (COORD; found by KV-PV): the setup of a placed kit before the clock step, plain and corrected.

A hard block's clock comes from its own early core tap.  Before the clock step the clock is ideal, and then OpenSTA takes the block's internal clock tree (min/max_clock_tree_path
of its library) off the block's outputs and gives it to its inputs.  The kit's constraints have already left the same tree out of the port's latency.  So it counts twice: outputs of
hard blocks look too early, inputs too late, each by about the tree (180 to 380 ps).  After the clock step the view is right.

corrected = on every core tap port: source latency as the kit has it, plus the wait the clock step will add in front of the block (tap target - planned value, never below 0),
plus the block's own tree (early: smallest, late: largest).

  prects_views.py KIT OUT [--step place|cts] [--threads 8] [--mem GB]      runs OpenROAD in the kit's image; the kit is only read
  prects_views.py KIT OUT --write-only                                     only writes OUT/core_taps.tcl
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE = "openroad/orfs:asap7lock-ot6"


def base(kit):
    b = sorted(Path(kit).glob("run/results/asap7/*/base"))
    if len(b) != 1:
        raise SystemExit(f"prects_views: {len(b)} results folders in {kit}")
    return b[0]


def source_latency(sdc):
    """{port: [early, late]} of the source latencies in a written SDC (ps)"""
    out = {}
    for ln in re.sub(r"\\\n\s*", " ", Path(sdc).read_text(errors="replace")).splitlines():
        m = re.match(r"\s*set_clock_latency\s.*-source\b", ln)
        g = re.search(r"\[get_ports\s+\{?([^}\]]*)\}?\s*\]", ln)
        v = re.search(r"\s(-?\d+(?:\.\d+)?)(?=\s)", re.sub(r"\[[^\]]*\]", " ", ln) + " ")
        if not m or not g or not v:
            continue
        for p in g[1].split():
            e = out.setdefault(p, [0.0, 0.0])
            if "-late" not in ln.split():
                e[0] = float(v[1])
            if "-early" not in ln.split():
                e[1] = float(v[1])
    return out


def estimated(sdc):
    """ports that already carry the ideal tree latency (kits generated since PRECTS-CORE-TAPS): there plain is right"""
    out = set()
    for ln in re.sub(r"\\\n\s*", " ", Path(sdc).read_text(errors="replace")).splitlines():
        g = re.search(r"\[get_ports\s+\{?([^}\]]*)\}?\s*\]", ln)
        if g and re.match(r"\s*set_clock_latency\s", ln) and "-source" not in ln.split():
            out.update(g[1].split())
    return out


def core_pins(kit):
    """[(port, inst, pin, planned value ps)] of the early core taps"""
    val = {}
    for ln in (Path(kit) / "core_latency.txt").read_text().splitlines():
        p = ln.split()
        if len(p) >= 4 and not ln.startswith("#"):
            val.setdefault(p[3], []).append((p[0], p[1], float(p[2])))
    ports = []
    for ln in (Path(kit) / "core_taps.txt").read_text().splitlines():
        p = ln.split()
        if len(p) >= 3 and not ln.startswith("#") and p[0] not in ports:
            ports.append(p[0])
    return [(p,) + r for p in ports for r in val.get(p, [])], [p for p in ports if p not in val]


def windows(kit, sdc, tree, module):
    """-> ({port: (early, late)}, [what is missing]); tree(module) = {clock pin: (min, max)} of its tt library"""
    cfg = (Path(kit) / "config.mk").read_text(errors="replace")
    t = re.search(r"^export\s+OT_TAP_TARGET_PS\s*:?=\s*([\d.]+)", cfg, re.M)
    if not t:
        raise SystemExit("prects_views: OT_TAP_TARGET_PS is not in config.mk")
    target, src = float(t[1]), source_latency(sdc)
    rows, miss = core_pins(kit)
    out, miss = {}, [p + ": no planned value" for p in miss]
    for port, inst, pin, planned in rows:
        m = module.get(inst)
        tr = tree(m).get(pin) if m else None
        if not tr or port not in src:
            miss.append(f"{port} {inst}/{pin}: " + ("no block name" if not m else "no tree in its library" if not tr else "no source latency in the SDC"))
            continue
        wait = max(0.0, target - planned)
        lo, hi = src[port][0] + wait + tr[0], src[port][1] + wait + tr[1]
        e = out.get(port)
        out[port] = (min(lo, e[0]), max(hi, e[1])) if e else (lo, hi)
    return out, miss


def modules(kit):
    out = {}

    def walk(o):
        if isinstance(o, dict):
            if o.get("inst") and o.get("module"):
                out[o["inst"]] = o["module"]
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    for f in ("core_latency.json", "core_clock_comp.json"):
        if (Path(kit) / f).is_file():
            walk(json.loads((Path(kit) / f).read_text()))
    return out


def lib_tree(kit):
    for d in (kit, HERE, Path("/srv/opentallas-scratch2/claude/rt/current/tools/die_plan")):   # kits before 16 December lack it
        if (Path(d) / "core_clock_comp.py").is_file():
            sys.path.insert(0, str(d))
            break
    import core_clock_comp as C
    seen = {}

    def tree(m):
        if m not in seen:
            f = Path(kit) / "macros" / f"{m}_tt.lib"
            seen[m] = C.lib_insertion(f)[1] if f.is_file() else {}
        return seen[m]
    return tree


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kit"), ap.add_argument("out")
    ap.add_argument("--step", choices=("place", "cts"), default="place")
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--mem", type=int, default=0)
    ap.add_argument("--write-only", action="store_true")
    a = ap.parse_args()
    sys.dont_write_bytecode = True
    kit, out = Path(a.kit).resolve(), Path(a.out).resolve()
    if out == kit or kit in out.parents:
        raise SystemExit("prects_views: OUT must not lie in the kit")
    out.mkdir(parents=True, exist_ok=True)
    b = base(kit)
    win, miss = windows(kit, b / "3_place.sdc", lib_tree(kit), modules(kit))
    pins, have = core_pins(kit)[0], estimated(b / "3_place.sdc")
    if have & set(win):
        print(f"PRECTS_VIEWS {len(have & set(win))} core tap ports already have the ideal tree latency (new kits): not corrected again")
        win = {p: v for p, v in win.items() if p not in have}
    (out / "core_taps.tcl").write_text("".join(f"lappend pv_ports {{{p} {lo:.3f} {hi:.3f}}}\n" for p, (lo, hi) in sorted(win.items()))
                                       + "".join(f"lappend pv_pins {{{i} {c} {p}}}\n" for p, i, c, _v in pins))
    print(f"PRECTS_VIEWS core tap ports {len(win)}, not covered {len(miss)} {miss[:4]}")
    if a.write_only:
        return 0
    (out / "prects_views.tcl").write_bytes((HERE / "prects_views.tcl").read_bytes())
    (out / "work").mkdir(exist_ok=True)
    rel = b.relative_to(kit)
    logs = Path(str(rel).replace("results", "logs", 1)), Path(str(rel).replace("results", "reports", 1))
    vols = ["-v", f"{kit}:/work:ro", "-v", f"{out}:/out"]
    for x in logs:                                                    # make writes there; the kit stays as it is
        if (kit / x).is_dir():
            (out / "work" / x.parts[1]).mkdir(exist_ok=True)
            vols += ["-v", f"{out / 'work' / x.parts[1]}:/work/{x}"]
    cmd = ["docker", "run", "--rm", "-u", f"{os.getuid()}:{os.getgid()}", "-e", "HOME=/tmp", "-e", f"PV_STEP={a.step}"] + (["--memory", f"{a.mem}g"] if a.mem else []) + vols + [
        "-w", "/OpenROAD-flow-scripts/flow", IMAGE, "bash", "-lc",
        "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base "
        f"NUM_CORES={a.threads} run RUN_SCRIPT=/out/prects_views.tcl"]
    with open(out / "run.log", "w") as f:
        rc = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT).returncode
    for ln in (out / "run.log").read_text(errors="replace").splitlines():
        if ln.startswith("PRECTS_VIEWS") or "Error" in ln or "ERROR" in ln:
            print(ln[:300])
    if not (out / f"views_{a.step}.json").is_file():
        print(f"PRECTS_VIEWS FAIL rc {rc}: see {out}/run.log")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
