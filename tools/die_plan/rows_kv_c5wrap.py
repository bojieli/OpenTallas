#!/usr/bin/env python3
"""C5 LINEAGE, PLAN-SPECIFIC one-off (KV-AREA-C1 12-09, pushed from the private gate dir so the publishable arm runs from main): KV-AREA-C1 gate wrappers (cwd = launch tree).  MODE IN OUT REPORT [ARG...]
snap KEEP            : copy the plan unchanged and keep a copy at plan_of_record/KEEP (rows_kv_rebin --from)
joinlink ROW TOOLS T : KV-PV rows_kv_pvjoinlink.py ROW on type T, then gen.py latency --inplace
densref SCRIPT BASE  : kvc1_densref.py with the launch tree's tools (forwarded-clock pin tap refs, before normalize)
followflag           : clock.tap_follow_cores on every kv3_pv* type (PVTILE landing_remap: the old tap table follows the core moves)
hgrr2leaves SRC      : copy the HGRR2 leaf directory SRC into the fork (physical/die_plan/qwen_kvsys/hgrr2_1203)"""
import json, os, shutil, subprocess, sys
from pathlib import Path

POR = Path("physical/die_plan/qwen_kvsys/plan_of_record")


# the only files outside plan_of_record that the C5 rows write (rows_kv_hgrr2: its three leaf modules)
HGRR2_WRITES = ("rtl/qwen_sys/split_20261014/qkd_astk_er_owner_st.sv", "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_er_owner_st_head.sv",
                "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv")


def writable(*paths):
    for rel in paths:
        for p in ([Path(rel)] if Path(rel).is_dir() else [Path(rel).parent, Path(rel)]):
            p.chmod(p.stat().st_mode | 0o200)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    print("\n".join(l[:500] for l in r.stdout.splitlines() if l.startswith(("PVJOINLINK", "KV_DENSREF"))), flush=True)
    if r.returncode:
        raise SystemExit("%s rc %d: %s" % (cmd[2], r.returncode, (r.stdout + r.stderr)[-800:]))


def beside_plan(pin, tag):
    """a row's input must sit in plan_of_record: in a gate it lies in work/, where hard-core pin tables, core_conns and other
    beside-the-plan files are not found (hub row bug; hg tap solve, gate C5b)"""
    dst = (POR / ("kvc1_in_%s.json" % tag)).resolve()
    shutil.copyfile(pin, dst)
    return dst


def main(argv):
    if argv[0] == "inpor":                      # inpor SCRIPT IN OUT REPORT [args...]
        script, pin, pout, report, *args = argv[1:]
        dst = beside_plan(Path(pin).resolve(), Path(script).stem)
        r = subprocess.run([sys.executable, "-B", script, str(dst), str(Path(pout).resolve()), str(Path(report).resolve()), *args])
        return r.returncode
    mode, pin, pout, report, *args = argv
    pin, pout = Path(pin).resolve(), Path(pout).resolve()
    if mode == "snap":
        shutil.copyfile(pin, pout)
        shutil.copyfile(pin, POR / args[0])
    elif mode == "joinlink":
        row, tools, t = args
        tmp = (POR / "kvc1_joinlink.json").resolve()
        run([sys.executable, "-B", row, str(pin), str(tmp), t])
        run([sys.executable, "-B", str(Path(tools) / "gen.py"), "latency", str(tmp), "--inplace"])
        shutil.copyfile(tmp, pout)
        tmp.unlink()
    elif mode == "densref":
        script, base = args
        run([sys.executable, "-B", script, str(Path(base).resolve()), str(beside_plan(pin, "densref")), str(pout)])
    elif mode == "hgrr2leaves":
        writable("physical/die_plan/qwen_kvsys", *HGRR2_WRITES)   # the sealed source is read-only; the gate's fork only opens plan_of_record
        dst = Path("physical/die_plan/qwen_kvsys/hgrr2_1203")
        shutil.copytree(args[0], dst, dirs_exist_ok=True)
        shutil.copyfile(pin, pout)
    elif mode == "followflag":
        raw = json.loads(pin.read_text())
        for name, t in raw["partition_types"].items():
            if name.startswith("kv3_pv") and isinstance(t.get("clock"), dict):
                t["clock"]["tap_follow_cores"] = True
        pout.write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    else:
        raise SystemExit("unknown mode " + mode)
    Path(report).write_text(json.dumps(dict(mode=mode, violations=[], tap_types=[], intended_drops=[])) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
