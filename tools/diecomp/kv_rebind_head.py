#!/usr/bin/env python3
"""AUTOLOOP/CONS-KV: the bus_groups.json of a lagged KV plan, from the BIND HEAD only (no kit, no P&R, no netlist emit).

  kv_rebind_head.py --src TREE --tools TOOLS --base PLAN --asbuilt MANIFEST --base-bind BIND --out OUT [--lag TABLE]
                    [--pre-row 'script.py ARGS with {in} {out} {report}'] [--reuse OUT_OF_AN_EARLIER_RUN]

In a private copy-on-write view of TREE (bubblewrap overlay; TREE is never written), with TOOLS (the runtime tools a row
gate composes) over TREE/tools: pre rows, the lane row (--lag), `bind.py elab`, `bind.py r8-prepass` (writes bus_groups.json
as a bind does); while the R8 landing table is stale the derived table is installed and r8-prepass repeats (max 3).
OUT/bind = that bus_groups.json plus, from --base-bind, what the head does not produce and lane cycles do not enter:
the intra-partition `internal` edges, bind_core_input_pipe.json, param_regen.json.  Not a strict bind: no emit, no
LATCHECK.  A die that is built from this lag still needs the whole-die row gate (--types all)."""
import argparse
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "tools/die_plan"))
import bind_files as BF  # noqa: E402  (asbuilt.json / bind_sinks.json: plain, .zst or .gz)
PLAN = "plan_row_KVREBIND.json"
ENV = {"PYTHONDONTWRITEBYTECODE": "1", "OT_WIREPIPE": "0", "OT_RST_COPIES_MAX": "64"}


def overlay_argv(a, passdir):
    src = str(Path(a.src).resolve())
    out = str(Path(a.out).resolve())
    return ["bwrap", "--unshare-user", "--die-with-parent", "--ro-bind", "/", "/", "--dev-bind", "/dev", "/dev", "--tmpfs", "/tmp",
            "--bind", out, out, "--overlay-src", src, "--overlay", str(passdir / "up"), str(passdir / "wk"), src,
            "--ro-bind", str(Path(a.tools).resolve()), src + "/tools"]


def compose(head_bg, base_bg):
    """head landing/replica + the base bind's intra edges (and nothing else of it)"""
    out = dict(head_bg)
    if "internal" in base_bg:
        out["internal"] = base_bg["internal"]
        out["summary"] = dict(out["summary"], internal_changed_edges=len(base_bg["internal"]))
    return out


def reused_gate(out):
    """how the plan gate ran in an earlier OUT; until 12-25 it always ran on warn, and nothing said so"""
    try:
        return json.loads((Path(out) / "rebind.json").read_text()).get("plan_gate")
    except (OSError, ValueError, AttributeError):
        return None


def stale(r8_log):
    """members the R8 table still has to move, from r8-prepass's summary line"""
    for line in reversed(Path(r8_log).read_text().splitlines()):
        if line.startswith('{"r8_table"'):
            d = json.loads(line)
            return d["changed"] + d["added"] + d["removed"], d["r8_table"]
    raise SystemExit(f"kv_rebind_head: r8-prepass printed no summary: {r8_log}")


def inside(a):
    """runs in the overlay: one pass"""
    src, passdir = Path(a.src).resolve(), Path(a.inside)
    os.chdir(src)
    asb = a.asbuilt
    pdir = Path(a.base).parent
    pdir.chmod(pdir.stat().st_mode | 0o200)
    for i, row in enumerate(a.pre_row):
        argv = [x.format(**{"in": a.base, "out": str(passdir / f"pre{i}.json"), "report": str(passdir / f"pre{i}_report.json")})
                for x in shlex.split(row)]
        subprocess.run([sys.executable, *argv], check=True)
    plan = pdir / PLAN
    if a.lag:
        subprocess.run([sys.executable, str(REPO / "tools/die_plan/rows_autoloop_lane.py"), a.base, str(plan), str(passdir / "row_report.json"),
                        "--die", "KV", "--lag", str(Path(a.lag).resolve())], check=True)
    else:
        shutil.copyfile(a.base, plan)
    shutil.copyfile(plan, passdir / "plan.json")
    if a.table_from:
        table, derived = a.table_from
        os.chmod(table, 0o644)
        shutil.copyfile(derived, table)
    bind = passdir / "bind"
    cmds = (["elab"] if not BF.exists(bind / "asbuilt.json") else []) + ["r8-prepass"]
    for c in cmds:
        with open(passdir / f"{c}.log", "w") as f:
            rc = subprocess.run([sys.executable, "-B", "tools/die_plan/bind.py", c, str(plan), "--out", str(bind), "--asbuilt", asb,
                                 "--mem", str(a.mem)], stdout=f, stderr=subprocess.STDOUT).returncode
        if rc and not (c == "r8-prepass" and rc == 3 and (bind / "bus_groups.json").is_file()):
            if c != "r8-prepass" or not (bind / "bus_groups.json").is_file():
                print((passdir / f"{c}.log").read_text()[-8000:])          # with the whole stop message of the plan gate
                return 1
    return 0


def parser():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for n in ("src", "tools", "base", "asbuilt", "out"):
        ap.add_argument("--" + n, required=True)
    ap.add_argument("--base-bind")
    ap.add_argument("--lag")
    ap.add_argument("--pre-row", action="append", default=[])
    ap.add_argument("--reuse", help="an earlier --out: its elab and derived table start pass 2 directly")
    ap.add_argument("--signed-view-sha", default="physical/die_plan/qwen_kvsys/plan_of_record/signed_view_sha_kv.json")
    ap.add_argument("--plan-gate", choices=("refuse", "warn"), default="refuse",
                    help="warn: go on past findings of the plan gate; OUT/bind is then marked and no kit made from it is ever counted")
    ap.add_argument("--yosys", default=os.path.expanduser("~/.local/opentallas-tools/yosys-0.68/bin/yosys"))
    ap.add_argument("--mem", type=int, default=84)
    ap.add_argument("--inside", help=argparse.SUPPRESS)
    ap.add_argument("--table-from", nargs=2, help=argparse.SUPPRESS)
    return ap


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    a = parser().parse_args(argv)
    if a.inside:
        return inside(a)
    if not a.base_bind:
        raise SystemExit("kv_rebind_head: --base-bind is required")
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, **ENV, OT_BIND_YOSYS=a.yosys, OT_SIGNED_VIEW_SHA=str(Path(a.src).resolve() / a.signed_view_sha),
               OT_PLAN_GATE_PRE=a.plan_gate)
    gate = "warn" if a.plan_gate == "warn" or (a.reuse and reused_gate(a.reuse) != "refuse") else "refuse"
    prev = Path(a.reuse).resolve() / "pass1" if a.reuse else None
    history = []
    first = 2 if a.reuse else 1
    for n in range(first, 4):
        passdir = out / f"pass{n}"
        shutil.rmtree(passdir, ignore_errors=True)
        for d in ("up", "wk", "bind"):
            (passdir / d).mkdir(parents=True)
        extra = ["--inside", str(passdir)]
        if prev is not None:
            for p in (prev / "bind").iterdir():
                if p.is_file() and p.name != "bus_groups.json":
                    shutil.copy2(p, passdir / "bind" / p.name)
            left, table = stale(next(q for q in (prev / "r8-prepass.log", prev / "r8.log") if q.is_file()))
            if left:
                extra += ["--table-from", table, str(prev / "bind/r8_derived.json")]
        rc = subprocess.run(overlay_argv(a, passdir) + [sys.executable, str(Path(__file__).resolve())] + argv + extra, env=env).returncode
        if rc:
            return rc
        left, _ = stale(passdir / "r8-prepass.log")
        history.append(dict(n=n, r8_members_to_move=left))
        shutil.rmtree(passdir / "wk", ignore_errors=True)
        prev = passdir
        if not left:
            break
        print(f"kv_rebind_head: pass {n}: R8 table moves {left} member(s); installing the derived table")
    else:
        raise SystemExit("kv_rebind_head: the R8 table did not converge in 3 passes")
    (out / "bind").mkdir(exist_ok=True)
    base = Path(a.base_bind)
    bg = compose(json.loads((prev / "bind/bus_groups.json").read_text()), json.loads((base / "bus_groups.json").read_text()))
    (out / "bind/bus_groups.json").write_text(json.dumps(bg, indent=0))
    for n in ("bind_core_input_pipe.json", "param_regen.json"):
        if (base / n).is_file():
            shutil.copyfile(base / n, out / "bind" / n)
    sys.path.insert(0, str(REPO / "tools/die_plan"))
    import svc_arrival_check as SAC
    SAC.note_gate_mode(out / "bind", prev / "plan.json", "bind", gate)
    (out / "rebind.json").write_text(json.dumps(dict(passes=history, plan_gate=gate, base_bind=str(base), lag=a.lag, from_base=[
        "internal", "bind_core_input_pipe.json", "param_regen.json"]), indent=1) + "\n")
    print("kv_rebind_head: PASS", json.dumps(history))
    return 0


if __name__ == "__main__":
    sys.exit(main())
