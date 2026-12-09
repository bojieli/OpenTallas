#!/usr/bin/env python3
"""C5 LINEAGE, PLAN-SPECIFIC one-off (KV-AREA-C1 12-09, pushed from the private gate dir so the publishable arm runs from main): rows_kv_pvc4.py PLAN_IN PLAN_OUT REPORT [--skip T1,T2] [--jobs N] [--tools DIR]   (KV-AREA-C1: gate wrapper of KV-AREA-PVTILE's chain;
cwd = launch tree)
rows_kv_pvside.py type by type with the reset contract off (--set reset_resel=0), merged on partition_types as its pertype.sh does,
then rows_kv_pvlanefix.py, then gen.py latency --inplace.  A type that does not apply stays at its input form and is listed."""
import json, os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main(argv):
    pin, pout, report = map(Path, argv[:3])
    opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
    skip = set(opt("--skip", "kv3_pv_v3").split(","))
    tools = Path(opt("--tools", str(Path.cwd() / "tools" / "die_plan")))
    repo = Path.cwd()
    os.environ["OT_REPO_ROOT"] = str(repo)        # the row's recipe: OT_REPO_ROOT = the fork it runs in
    por = repo / "physical/die_plan/qwen_kvsys/plan_of_record"
    work = pout.resolve().parent / "pvc4"
    work.mkdir(parents=True, exist_ok=True)
    base = json.loads(pin.read_text())
    types = [t for t in base["partition_types"] if t.startswith("kv3_pv") and t not in skip]
    # one input copy per type (the row writes <input>.filled.json beside it); inputs and filled files stay for later steps

    def one(t):
        out = por / ("pvc4_out_%s.json" % t)
        inp = por / ("pvc4_in_%s.json" % t)
        shutil.copyfile(pin, inp)
        out.unlink(missing_ok=True)
        ev = work / (t + ".event.json")
        cmd = [sys.executable, "-B", str(HERE / "rows_kv_pvside.py"), str(inp), str(out), str(ev), "--repo", str(repo), "--tools", str(tools),
               "--types", t, "--jobs", "1", "--bins-dir", str(work / "bins" / t), "--set", "reset_resel=0"] + (["--bind-rtl", opt("--bind-rtl", "")] if "--bind-rtl" in argv else [])
        with open(work / (t + ".out"), "w") as f:
            rc = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT, timeout=2400).returncode
        try:
            r = json.loads(ev.read_text())["rows"][0]
        except Exception as e:  # noqa: BLE001
            return t, dict(applied=False, reason="no event (rc %d): %s" % (rc, e)), None
        part = json.loads(out.read_text())["partition_types"][t] if r.get("applied") else None
        out.unlink(missing_ok=True)
        return t, dict(applied=bool(r.get("applied")), reason=r.get("reason"), rc=rc), part

    with ThreadPoolExecutor(int(opt("--jobs", "8"))) as ex:
        res = list(ex.map(one, types))
    for t, _, part in res:
        if part is not None:
            base["partition_types"][t] = part
    applied = [t for t, _, p in res if p is not None]
    failed = {t: r for t, r, p in res if p is None}
    print("KV_PVC4 applied", len(applied), "of", len(types), "skipped", sorted(skip), "not applied", json.dumps(failed)[:600], flush=True)
    merged, fixed = por / "pvc4_merged.json", por / "pvc4_fixed.json"
    merged.write_text(json.dumps(base))
    fixed.unlink(missing_ok=True)
    r = subprocess.run([sys.executable, "-B", str(HERE / "rows_kv_pvlanefix.py"), str(merged), str(fixed), "--tools", str(tools)],
                       capture_output=True, text=True)
    print("\n".join(l for l in r.stdout.splitlines() if "PVLANEFIX" in l)[:900], flush=True)
    if r.returncode or not fixed.exists():
        raise SystemExit("KV_PVC4: lanefix rc %d: %s" % (r.returncode, (r.stdout + r.stderr)[-800:]))
    r = subprocess.run([sys.executable, "-B", str(tools / "gen.py"), "latency", str(fixed), "--inplace"], capture_output=True, text=True)
    print("KV_PVC4 latency rc", r.returncode, flush=True)
    if r.returncode:
        raise SystemExit("KV_PVC4: gen.py latency: %s" % (r.stdout + r.stderr)[-800:])
    shutil.copyfile(fixed, pout)
    merged.unlink(missing_ok=True)
    fixed.unlink(missing_ok=True)
    report.write_text(json.dumps(dict(applied=applied, not_applied=failed, skipped=sorted(skip), violations=[], tap_types=applied,
                                      intended_drops=["partition_types.%s.clock.added_taps* # TAP-ADDED-RENUMBER (legaliser)" % t for t in applied]),
                                 indent=1) + "\n")
    if failed:
        raise SystemExit("KV_PVC4 not applied: %s" % json.dumps(failed)[:600])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
